"""Shared operating forecast and FCFF engine. Standard library; historical classroom basis."""
import copy, json, math
from pathlib import Path
from financial_projection import golf_inputs, project_golf as _project_golf, balance_gap
OUT = Path('outputs/golf_integrated_20261019')
CASES = {
 'downside': dict(clubs=-.02, balls=.01, other=0., margin=.445, days=185., capex=.04, erp=1.5),
 'base': dict(clubs=.06, balls=.045, other=.025, margin=.477, days=166., capex=.035, erp=1.),
 'upside': dict(clubs=.09, balls=.06, other=.04, margin=.495, days=160., capex=.035, erp=1.),
}
WACC_COMPONENTS = dict(risk_free=.04,beta=1.1,equity_risk_premium=.05,debt_cost=.05625,debt_weight=.20,tax=.23)
def wacc():
 a=WACC_COMPONENTS
 return (a['risk_free']+a['beta']*a['equity_risk_premium'])*(1-a['debt_weight'])+a['debt_cost']*(1-a['tax'])*a['debt_weight']

def assumptions(case='base', overrides=None):
 p=dict(CASES[case]); p.update(overrides or {})
 for k,v in p.items():
  if not math.isfinite(v): raise ValueError('Nonfinite driver: '+k)
 d=copy.deepcopy(golf_inputs()); rev=d['prior_revenue']
 categories={'clubs':775.2,'balls':821.,'other':rev-775.2-821.}
 for i,y in enumerate(range(2026,2031)):
  a=d['annual'][str(y)]
  a['sga_ratio']=(833.419-13.687)/1221.254
  a['other_working_capital_ratio']=(217.480-156.984)/2558.730
  if i==0:
   factor=2662.5/rev
   categories={k:v*factor for k,v in categories.items()}
  else:
   categories={k:v*(1+p[k]) for k,v in categories.items()}
  new=sum(categories.values()); a['growth']=new/rev-1
  a['gross_margin']=p['margin']; a['inventory_days']=170 if i==0 and case=='base' and p['days']==CASES['base']['days'] else p['days']
  a['capex']=95. if i==0 else p['capex']*new
  a['erp_investment']*=p['erp']; rev=new
  a['category_clubs']=categories['clubs'];a['category_balls']=categories['balls'];a['category_other']=categories['other']
 d['share_count']=58.371822+.171866+.097041
 d['case']=case;d['drivers']=p
 return d


def project_golf(d):
 """Same accounting engine, with explicit cash-flow statement classifications."""
 records=_project_golf(d)
 for r in records:
  c=r['cf']
  c['operating_cash_flow']=sum(c[k] for k in ['net_income','depreciation','intangible_amortization','cloud_amortization','debt_cost_amortization','impairment','inventory_change','other_working_capital_change','erp_investment'])
  c['investing_cash_flow']=c['capex']
  c['financing_cash_flow']=sum(c[k] for k in ['debt_repayment','buyback','dividends','revolver_draw','revolver_repayment'])
 return records

def bridge(d):
 s=d['opening_schedules']
 debt=sum(s[k] for k in ['notes_principal','local_facility_principal','other_term_principal','finance_lease_principal'])+d['opening']['revolver']
 return dict(debt_principal=debt,cash=d['opening']['cash'],pension_net=62.858+11.512,minority=1.770,other_claims=9.855,nonoperating_investment=13.,shares=d['share_count'])

def discount_cash_flows(cash_flows, terminal_fcff, rate, growth):
 """Return the present values of end-year explicit and growing terminal FCFF."""
 explicit_pv = sum(flow / (1 + rate) ** year for year, flow in enumerate(cash_flows, 1))
 terminal_value = terminal_fcff / (rate - growth)
 return explicit_pv, terminal_value / (1 + rate) ** len(cash_flows)


def value(d, records=None, rate=None, growth=.025, roic=.12):
 rate=wacc() if rate is None else rate
 if not all(math.isfinite(x) for x in [rate,growth,roic]) or not rate>growth>=0 or roic<=growth:
  raise ValueError('Require finite WACC > g >= 0 and terminal ROIC > g')
 if not math.isfinite(d['share_count']) or d['share_count']<=0: raise ValueError('Positive finite shares required')
 rs=project_golf(d) if records is None else records; flows=[]
 if tuple(r['year'] for r in rs)!=tuple(range(2026,2031)): raise ValueError('Exactly five forecast years required')
 for r in rs:
  if abs(balance_gap(r['bs']))>1e-6: raise ValueError('Unbalanced forecast supplied')
 for r in rs:
  a=d['annual'][str(r['year'])]; c=r['cf']; e=r['income']['operating_income']; nopat=e*(1-a['tax_rate'])
  noncash=sum(c[k] for k in ['depreciation','intangible_amortization','cloud_amortization','impairment'])
  investment=-c['capex']-c['erp_investment']; nwc=-c['inventory_change']-c['other_working_capital_change']
  fcff=nopat+noncash-investment-nwc
  flows.append(dict(year=r['year'],ebit=e,nopat=nopat,noncash=noncash,physical_capex=-c['capex'],erp=-c['erp_investment'],delta_operating_wc=nwc,fcff=fcff))
 terminal_nopat=flows[-1]['nopat']*(1+growth); reinvestment=terminal_nopat*growth/roic
 terminal_fcff=terminal_nopat-reinvestment
 pv,pvt=discount_cash_flows([f['fcff'] for f in flows], terminal_fcff, rate, growth)
 b=bridge(d); ev=pv+pvt; eq=ev-b['debt_principal']+b['cash']-b['pension_net']-b['minority']-b['other_claims']+b['nonoperating_investment']
 return dict(wacc=rate,terminal_growth=growth,terminal_roic=roic,flows=flows,terminal_nopat=terminal_nopat,terminal_reinvestment=reinvestment,terminal_fcff=terminal_fcff,pv_explicit=pv,pv_terminal=pvt,terminal_share=pvt/ev,enterprise_value=ev,bridge=b,equity_value=eq,per_share=eq/b['shares'])

def reverse(target=79.82):
 lo,hi=-.02,.35
 def calc(x): return value(assumptions('base',dict(clubs=x,balls=x,other=x)))['per_share']
 if not calc(lo)<=target<=calc(hi): return dict(status='outside bracket',target=target,low_value=calc(lo),high_value=calc(hi))
 for _ in range(90):
  mid=(lo+hi)/2
  if calc(mid)<target: lo=mid
  else: hi=mid
 x=(lo+hi)/2
 return dict(status='solved',target=target,uniform_2027_2030_growth=x,implied_value=calc(x),held_fixed='2026 guidance sales, margins, inventory days, tax, capex ratio (dollars scale with sales), ERP, financing policy, opening bridge, shares, WACC, terminal g and ROIC')

def table(rows):
 keys=list(rows[0]); return '| '+' | '.join(keys)+' |\n| '+' | '.join(['---']*len(keys))+' |\n'+'\n'.join('| '+' | '.join(f'{r[k]:,.3f}' if isinstance(r[k],float) else str(r[k]) for k in keys)+' |' for r in rows)+'\n'

def run():
 OUT.mkdir(exist_ok=True,parents=True); results={}; summary=[]; report=['# Integrated GOLF visible output\n\nCreated 2026-10-19. Draft historical classroom analysis; not submission-ready. USD millions; shares millions; per-share USD. Discount base 2025-12-31; evidence cutoff 2026-08-06, later evidence deliberately used with opening balances. End-year 2026–2030 cash flows. No current market claim.\n']
 for name in CASES:
  d=assumptions(name); rs=project_golf(d); v=value(d,rs); results[name]=dict(inputs=d,statements=rs,valuation=v)
  summary.append(dict(case=name,per_share=v['per_share'],enterprise_value=v['enterprise_value'],terminal_share=v['terminal_share'],ebit_2030=rs[-1]['income']['operating_income'],fcff_2030=v['flows'][-1]['fcff']))
  report+=['## '+name,table(v['flows'])]
  (OUT/(name+'_inputs.json')).write_text(json.dumps(d,indent=2)+'\n')
  for section in ['income','bs','cf','schedules']:
   report+=['### '+section,table([dict(year=r['year'],**r[section]) for r in rs])]
 report.insert(1,'Provisional classroom committee action: WATCH/DEFER; fund has no position. Horizon 3-5 years. Causal scenario span $25.29-$48.56, not a probability interval. Opening-date market Close $79.82 (sources in SOURCE_LEDGER.md). WACC components, source limitations and terminal/bridge convention: MODEL_METHODOLOGY.md. Human review and required evidence remain pending.\n\n'+table(summary))
 grid=[dict(wacc=w,**{str(g):value(assumptions(),rate=w,growth=g)['per_share'] for g in [.015,.025,.035]}) for w in [.075,.085,wacc(),.095,.105]]
 r=reverse();results['sensitivity']=grid;results['reverse']=r
 report+=['## WACC / terminal g (per share)',table(grid),'## Reverse DCF',json.dumps(r,indent=2),'## Bridge',table([results['base']['valuation']['bridge']])]
 # One-at-a-time tests use the identical statement engine, not the historical condensed DCF.
 oat=[]; b=results['base']
 for k,low,high in [('clubs',.04,.08),('balls',.025,.065),('margin',.467,.487),('days',156.,176.),('capex',.03,.04),('erp',.5,1.5)]:
  for level,x in [('low',low),('high',high)]:
   d=assumptions('base',{k:x});rs=project_golf(d);v=value(d,rs)
   oat.append(dict(driver=k,level=level,input=x,ebit_2030=rs[-1]['income']['operating_income'],fcff_2030=v['flows'][-1]['fcff'],per_share=v['per_share'],delta_value=v['per_share']-b['valuation']['per_share']))
 results['one_at_a_time']=oat
 ranking=[]
 for driver,low,high in [('clubs',.02,.10),('balls',.005,.085),('margin',.472,.482)]:
  a=value(assumptions('base',{driver:low}))['per_share'];z=value(assumptions('base',{driver:high}))['per_share']
  ranking.append(dict(driver=driver,low=low,high=high,value_span=z-a))
 results['alternative_ranges']=ranking
 report+=['## Alternative ranges (ranking dependence)',table(ranking)]
 report+=['## One-at-a-time operating sensitivities',table(oat)]
 (OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n');(OUT/'VISIBLE_OUTPUT.md').write_text('\n\n'.join(report))
 print(table(summary));print(json.dumps(r,indent=2))
if __name__=='__main__': run()
