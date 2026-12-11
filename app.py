"""Run the GOLF committee workbench on localhost."""
import argparse
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

from decision import BASE_MARGIN_BOUNDS, PRICE, PRICE_DATE, evaluate, mandate_checks
from evidence import make_prompt, request_review, validate_review
from integrated_golf import CASES, assumptions, value, wacc


def render(form):
    rate = form.get("wacc", str(wacc() * 100))
    price = form.get("price", str(PRICE))
    price_date = form.get("date", PRICE_DATE)
    margin = form.get("margin", str(CASES["base"]["margin"] * 100))
    raw = form.get("reply", "")
    content = ""
    try:
        result = evaluate(float(rate) / 100, float(price), price_date, float(margin) / 100)
    except (ValueError, OverflowError) as error:
        content = f'<p role="alert">Screen blocked. {escape(str(error))}</p>'
    else:
        prompt = make_prompt(result)
        review_content = "<p>Committee evidence review pending.</p>"
        action = form.get("action")
        model = "Manual submission"
        if action in {"purdue", "manual"}:
            try:
                if action == "purdue":
                    raw, model = request_review(prompt)
                review = validate_review(raw)
                review_content = f"""<h3>Evidence review · {escape(model)}</h3>
                    <p><b>Source {escape(review['source_id'])}</b> {escape(review['quote'])}</p>
                    <p><b>Challenge</b> {escape(review['challenge'])}</p>
                    <p><b>Reversal trigger</b> {escape(review['trigger'])}</p>
                    <p>Source check passed. Verify the interpretation and record your disposition
                    before committee handoff.</p>"""
            except ValueError as error:
                review_content = f'<p role="alert">Review blocked. {escape(str(error))}</p>'
        rows = "".join(f"<tr><td>{name.title()}</td><td>${amount:.2f}</td></tr>"
                       for name, amount in result["value_usd_per_share"].items())
        base_valuation = value(assumptions("base", result["drivers_by_scenario"]["base"]), rate=result["wacc"])
        cash_flows = "".join(
            f"<tr><th scope='row'>{flow['year']}</th><td>{flow['ebit']:,.1f}</td>"
            f"<td>{flow['nopat']:,.1f}</td><td>{flow['fcff']:,.1f}</td></tr>"
            for flow in base_valuation["flows"]
        )
        base_value = base_valuation["per_share"]
        reference = result["price_usd_per_share"]
        entry = result["entry_ceiling_usd_per_share"]
        reserve = result["reserve_weight"]
        policy = result["policy"]
        price_check = "Pass" if reference <= entry else "Blocked"
        checks = mandate_checks(result["screened_weight"], reserve, result["downside_loss_fraction"])
        verdicts = "".join(f"<li>{label}: <b>{'Pass' if passed else 'Fail'}</b></li>"
                           for label, passed in checks.items())
        content = f"""
            <section><h2>{result['screen_action']}</h2>
            <p>Screened GOLF weight <b>{result['screened_weight']:.2%}</b> ·
            Cash reserve <b>{result['reserve_weight']:.2%}</b></p>
            <p>Entry ceiling ${result['entry_ceiling_usd_per_share']:.2f} per share ·
            Candidate weight after risk caps {result['risk_capped_candidate_weight']:.2%} ·
            Portfolio loss under stress {result['portfolio_stress_loss_fraction']:.2%}</p>
            <table><caption>DCF scenarios</caption><thead><tr><th>Scenario</th>
            <th>USD per share</th></tr></thead><tbody>{rows}</tbody></table>
            <p>Base terminal value represents {result['base_terminal_value_share_of_ev']:.1%}
            of enterprise value.</p>
            <p><b>System disposition</b> {result['system_status']}</p></section>
            <nav aria-label="Workspaces">
            <a href="#valuation">Valuation</a>
            <a href="#allocation">Allocation</a>
            <a href="#evidence">Evidence review</a>
            <a href="/">Reset to baseline</a></nav>
            <section id="valuation"><h2>Project 1 operating workbench</h2>
            <p>Base gross margin <b>{result['drivers_by_scenario']['base']['margin']:.2%}</b> ·
            WACC <b>{result['wacc']:.5%}</b> · Terminal growth
            <b>{result['terminal_growth']:.1%}</b> · Terminal ROIC
            <b>{result['terminal_roic']:.1%}</b></p>
            <table><caption>Base operating forecast · USD millions</caption>
            <thead><tr><th scope="col">Year</th><th scope="col">EBIT</th>
            <th scope="col">After-tax operating profit</th><th scope="col">FCFF</th></tr></thead>
            <tbody>{cash_flows}</tbody></table>
            <dl class="metrics">
            <div><dt>PV of explicit cash flows</dt><dd>${base_valuation['pv_explicit']:,.1f}m</dd></div>
            <div><dt>PV of terminal cash flows</dt><dd>${base_valuation['pv_terminal']:,.1f}m</dd></div>
            <div><dt>Enterprise value</dt><dd>${base_valuation['enterprise_value']:,.1f}m</dd></div>
            <div><dt>Equity value</dt><dd>${base_valuation['equity_value']:,.1f}m</dd></div>
            <div><dt>Base value per share</dt><dd>${base_value:.2f}</dd></div>
            </dl></section>
            <section id="allocation"><h2>Project 2 mandate and allocation review</h2>
            <table><thead><tr><th scope="col">Decision rule</th>
            <th scope="col">Result</th></tr></thead><tbody>
            <tr><th scope="row">Entry ceiling</th>
            <td>${base_value:.2f} × {1-policy['margin_of_safety']:.0%} = ${entry:.2f} per share</td></tr>
            <tr><th scope="row">Price check</th><td>{price_check} · ${reference:.2f} price
            versus ${entry:.2f} ceiling</td></tr>
            <tr><th scope="row">Downside loss at entered price</th>
            <td>{result['downside_loss_fraction']:.2%} modeled position loss</td></tr>
            <tr><th scope="row">Position limits</th><td>{policy['max_portfolio_stress_loss']:.0%}
            sleeve stress-loss budget · {policy['issuer_cap']:.0%} issuer cap ·
            {policy['min_reserve']:.0%} cash floor</td></tr>
            <tr><th scope="row">Final screened mix</th>
            <td>{result['screened_weight']:.2%} GOLF · {reserve:.2%} cash</td></tr>
            </tbody></table>
            <h3>Portfolio checks on the resulting mix</h3><ul>{verdicts}</ul>
            <p>Reconsider when a date-aligned price clears the refreshed entry ceiling and a
            position fits the downside budget, issuer cap, and cash floor.</p></section>
            <section id="evidence"><h2>Committee evidence review</h2>
            <p>Company evidence extends beyond the price date. This exercise supports a
            retrospective comparison. A price-date match alone does not resolve the later evidence.</p>
            {review_content}
            <button name="action" value="purdue">Request Purdue review</button>
            <details><summary>Exact prompt and manual fallback</summary>
            <pre>{escape(prompt)}</pre>
            <label>Raw JSON reply<textarea name="reply" rows="6">{escape(raw)}</textarea></label>
            <button name="action" value="manual">Validate pasted review</button></details></section>"""
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
    <meta name="viewport" content="width=device-width,initial-scale=1">
    <title>GOLF Committee Workbench</title>
    <style>
      * {{box-sizing:border-box}} body {{font:16px/1.55 system-ui,sans-serif;color:#16332c;
      background:#f3f6f2;margin:0}} main {{max-width:900px;margin:auto;padding:36px 20px}}
      h1 {{font-size:clamp(2rem,6vw,3.5rem);line-height:1.1;margin:0}}
      section,fieldset {{background:white;border:1px solid #cedbd2;border-radius:12px;
      margin:18px 0;padding:18px}} fieldset {{display:flex;gap:14px;align-items:end;flex-wrap:wrap}}
      label {{display:block}} input,textarea,button {{font:inherit;padding:7px 10px}}
      textarea {{display:block;width:100%}} button {{background:#195545;color:white;
      border:none;border-radius:6px;cursor:pointer}} table {{border-collapse:collapse;width:100%;
      text-align:left}} caption {{text-align:left;font-weight:bold}} td,th {{
      border-bottom:1px solid #dbe4dc;padding:6px}} pre {{white-space:pre-wrap;overflow-wrap:anywhere}}
      nav {{display:flex;gap:18px;flex-wrap:wrap}} a {{color:#195545}}
      .metrics {{display:flex;flex-wrap:wrap;gap:14px 22px}}
      .metrics dt {{font-size:.85rem}} .metrics dd {{margin:0;font-weight:bold}}
      summary {{cursor:pointer;margin-top:12px}} [role=alert] {{color:#8b2222}}
    </style></head><body><main><h1>GOLF Committee Workbench</h1>
    <p>Historical classroom scenario. Valuation anchor and price date December 31, 2025.
    Company evidence through August 6, 2026. Educational use only.</p>
    <form method="post"><fieldset><legend>Screen inputs</legend>
    <label>WACC (%)<br><input name="wacc" type="number" step="any" min="4" max="15"
    value="{escape(rate)}" required></label>
    <label>Base gross margin (%)<br><input name="margin" type="number" step="any"
    min="{BASE_MARGIN_BOUNDS[0]*100:.0f}" max="{BASE_MARGIN_BOUNDS[1]*100:.0f}"
    value="{escape(margin)}" required></label>
    <label>Price (USD per share)<br><input name="price" type="number" step="any" min="0.01"
    value="{escape(price)}" required></label>
    <label>Price date<br><input name="date" type="date" value="{escape(price_date)}" required></label>
    <button name="action" value="screen">Run screen</button></fieldset>
    {content}</form></main></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def send_page(self, form):
        body = render(form).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if urlsplit(self.path).path == "/":
            self.send_page({})
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path != "/":
            self.send_error(404)
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 30_000:
                raise ValueError
            fields = parse_qs(self.rfile.read(size).decode(), max_num_fields=8)
        except ValueError:
            self.send_error(400, "Invalid form submission")
            return
        self.send_page({key: values[0] for key, values in fields.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8766)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        print(f"Open http://127.0.0.1:{args.port}", flush=True)
        server.serve_forever()
