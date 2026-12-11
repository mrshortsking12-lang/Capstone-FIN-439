# Validation and AI use

## Evidence basis

The frozen reference is the unadjusted close of $79.82 per share on December 31, 2025. Company evidence ends August 6, 2026. The forecast discounts 2026–2030 FCFF to December 31, 2025 using 8.46625% WACC, 2.5% terminal growth, and 12% terminal ROIC in the baseline. See the [inherited evidence ledger](SOURCE_LEDGER.md) and [model methodology](MODEL_METHODOLOGY.md). The later evidence makes this retrospective. The project carries forward the documented Project 1 source checks and does not certify a fresh independent source audit.

## Executed checks

- The public Week 3 training case exercises the same explicit and terminal cash-flow discounting function used by the GOLF app. Its five supplied growth rates compound the opening FCFF of 100. At 10% WACC and 3% terminal growth, the test returns $448.44 million explicit PV, $1,176.43 million terminal PV, $27.4974 per share after the training-case bridge, and 72.4% terminal share. At 11% WACC it returns $23.4140 per share. Both match the published values to the displayed cent. The training case starts with FCFF and therefore checks the shared valuation calculation. The GOLF frozen-snapshot test covers its separate operating forecast and bridge. [Week 3 worked example](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/lessons/week-03/teach-dcf-worked-example.md)
- With the baseline price set to the exact entry ceiling, the portfolio passes the price gate and the modeled loss equals the 1% portfolio limit. One cent above the ceiling the allocation is zero. The unchanged baseline and locked changed-case JSON both match the engine output.
- A separate dated risk-free benchmark preserves the original locked exercise. The U.S. Treasury 10-year observation is 4.18%, compared with the inherited 4.00% input. The substitution lowers the entry ceiling to $31.59 and keeps the action at watch/defer. See the [source ledger](SOURCE_LEDGER.md) for the other WACC inputs and remaining provenance limits.

- Recomputed baseline downside, base, and upside values and compared to the Project 1 baseline. They agree to the displayed cent at $25.29, $40.88, and $48.56.
- Recomputed the $32.70 entry ceiling as 80% of base value. The $79.82 comparison gives 0% GOLF and 100% cash reserve.
- Cross-component failure. A price dated August 6, 2026 conflicts with the corporate valuation anchor of December 31, 2025. The workbench blocks the screen and produces no allocation on that request.
- Local HTTP and guard checks are recorded in [verification.txt](verification.txt). The fixture exercises the quote guard and does not represent a model response.

## Development checkpoints

The class discussion asks for at least two checkpoints that show how your thinking changed. Record real decisions in your own words. These prompts are separate from the locked prediction and its pre-run GitHub commit.

| Checkpoint | Evidence to add |
|---|---|
| Integrating the projects | Your original approach, what you chose to reuse from each project, and why you chose the valuation and downside limits as inputs to the allocation screen. |
| Reviewing the first working version | What a test or evidence review exposed, what you changed or decided to retain, and what difference that made to the project or decision. |

## Locked Changed-Input Record

### Before the run · complete with AI off

- Input and old value: WACC, **8.46625%**.
- New WACC I chose: **5.00%**.
- Inputs held fixed: price, price date, company evidence, operating drivers, terminal growth, terminal ROIC, and allocation policy.

> If the WACC changes to 5% the DCF value will increase as it becomes cheaper to raise money for the business. The company can therefore keep more of its money. The entry ceeling should increase too as it would make it a safer investment. I think that the 0% allocation may increase because it is a safer investment. I think that if the valuation comes out high enough than the watch/defer decision will change to a potential buy.

Commit this section and the runnable capstone source to GitHub before running the changed case. Copy the link to that specific commit. The repository root should contain `app.py`, `decision.py`, `README.md`, and `docs/`.

### After the pre-run GitHub commit

I wrote the prediction above. Codex pushed it to GitHub, verified the commit there, and then ran the changed case. The only input changed was WACC, from 8.46625% to 5.00%. The historical reference price remained $79.82 per share. [Pre-run prediction and code snapshot](https://github.com/mrshortsking12-lang/Capstone-FIN-439/commit/72ce1869c47606b4adf7eff5b66ad248b3a042e1)

```sh
python3 decision.py --wacc 0.05 > docs/changed-input-output.json
```

| Metric | Baseline | At 5.00% WACC | Observed change |
|---|---:|---:|---|
| Base DCF value (USD/share) | $40.88 | $122.80 | Increased $81.92 |
| Entry ceiling (USD/share) | $32.70 | $98.24 | Increased $65.54 |
| Downside DCF value (USD/share) | $25.29 | $85.44 | Increased $60.16 |
| Screened GOLF weight | 0% | 5% | Increased 5 percentage points |
| Cash reserve | 100% | 95% | Decreased 5 percentage points |
| Screen action | Watch / defer GOLF | Review a pilot allocation | Price cleared the entry ceiling |
| System disposition | Revise before decision use | Revise before decision use | Unchanged |

The higher DCF and entry ceiling and the shift to reviewing an allocation match the prediction. In this test WACC changes the discount rate applied to the same forecast cash flows and narrows the spread between WACC and terminal growth. The operating forecast and financing assumptions were held fixed, so the explanation that the company keeps more cash does not describe what the test changed. At 5.00%, the modeled downside value also exceeds the reference price, so the scenario assigns zero loss and the 5% issuer cap limits the screened position. This result is sensitive to the scenario values and is a request to review a pilot under the classroom policy.

[Baseline output](../visible-output.json) · [Changed case output](changed-input-output.json)

## AI-use record

| Tool and interaction date | Material use | Disposition |
|---|---|---|
| OpenAI Codex, December 9, 2026 | Integrated prior code, implemented the workbench, ran local checks, drafted submission materials | Baseline reproduced and guard verified locally. |
| Purdue GenAI Studio · `gemma4:26b-a4b` · December 10, 2026 | I used it to challenge the baseline recommendation and propose a reversal trigger through the manual workflow | The quote and structure passed. The interpretation required two corrections, documented with the [prompt and raw reply](purdue-ai-review.md). |
| Antigravity · Gemini 4 Hydrogen High · December 10, 2026 | I used the same baseline prompt for a second-system review | The quote and structure passed. The model matched the baseline numbers and identified the timing problem. Its claim that a price update would clear system revision required correction. |

The Purdue response showed why a source quote check is only one part of validation. The exact quote passed and the model identified the price-to-value gap, but its narrative reversed one comparison and mislabeled the price date. The baseline calculations resolved both claims.

## Independent AI comparison and cold run

I submitted the same prompt and baseline to Purdue GenAI Studio and Antigravity. Both models correctly quoted the historical close and identified the price-to-value gap. Gemini correctly compared $79.82 with both the $32.70 entry ceiling and the $48.56 upside valuation. It also identified the look-ahead problem if the comparison were treated as a December 2025 decision. Purdue reversed the upside-to-ceiling comparison and described the historical price as current.

I would use Gemini’s numerical comparison and timing diagnosis. A price update alone would not clear the system’s revise recommendation, as Gemini suggested. I would align the price, valuation anchor, and available evidence, rerun the DCF and risk limits, and review the mandate before asking for approval. The $32.70 ceiling applies to the historical baseline. A prospective decision needs a recalculated ceiling. The original case remains useful as a retrospective illustration. [Exact prompt and both raw replies](purdue-ai-review.md) · [Frozen baseline](../visible-output.json)

After publishing the repository, have a reviewer start from a fresh GitHub checkout and follow only the root README. Record the commit permalink, commands, date, first failure and resolution or limitation, and the observed output. Compare the output to the frozen baseline.


## Week 15 evidence graph

| Claim | Decision use | Component and source | Convention | Executed check | Owner and reversal trigger |
|---|---|---|---|---|---|
| The baseline entry ceiling is $32.70 per share. | Compare with $79.82 and defer an initial GOLF position. | Project 1 FCFF and the allocation screen. December 31, 2025 anchor, company evidence through August 6, 2026. | Base DCF of $40.88 per share, reduced by a 20% classroom margin of safety. | Recomputed the frozen output. The price exceeds the ceiling and the allocation is 0%. | Lead analyst. Reopen if a date-aligned price is at or below 80% of refreshed base value. |
| The downside case constrains candidate size. | Size a position only after the price clears the entry gate. | Project 1 downside DCF passed to the investment screen. Same anchor and cutoff. | At $79.82, the $25.29 downside estimate implies a 68.32% position loss. A 1% sleeve loss budget limits the candidate to 1.46%. | The baseline still screens at 0%. At 5.00% WACC the modeled downside value clears the historical price, so the 5% issuer cap binds. | Lead analyst. Re-estimate downside and verify limits against the actual mandate before considering a pilot. |
| Revise the system before decision use. | Keep the tool in the classroom and refresh the evidence before taking a decision to committee. | Valuation anchor, price date, and evidence cutoff in the source ledger and baseline output. | Historical unadjusted close in USD per share. Later evidence makes the comparison retrospective. | An August 6, 2026 price date produces a blocked screen. A matching date still does not resolve the later evidence cutoff. | Lead analyst and independent reviewer. Reconsider after a date-aligned rerun and review of the assumptions and evidence. |

### Interface finding

The allocation screen consumes the base and downside DCF values in USD per GOLF share and compares them with an unadjusted reference close on the valuation anchor. A different price date causes the screen to withhold an allocation. A matching date verifies the price-to-valuation interface, while evidence through August 6, 2026 limits the exercise to retrospective use. The 5.00% WACC test traces a single changed input through both components, from DCF values to the entry ceiling, position size, and action.

### Three highest-priority failure modes

| Priority | Failure mode | Decision impact | Decisive test and response |
|---|---|---|---|
| 1 | Later company evidence is paired with the historical reference price. | A result that looks like a decision as of December 31, 2025 can incorporate information unavailable then. | Lead analyst aligns the price, valuation anchor, and information cutoff before using the system for a decision. |
| 2 | WACC or terminal assumptions are too optimistic. | The WACC test changes the screened position from 0% to 5%. Terminal value is 77.5% of baseline enterprise value. | Lead analyst independently checks the capital-cost inputs and tests the assumptions against dated evidence. |
| 3 | A classroom loss budget or issuer cap is applied as though it were an approved mandate. | The screened position can look implementable under limits the committee has never adopted. | Committee confirms the horizon, eligible holdings, and loss and size limits before asking the analyst to rerun the screen. |

### Local clean-checkout reproduction

On December 10, 2026, I used Codex to check reproducibility. Codex cloned local snapshot `cba2a29` into a fresh directory and followed the root README on macOS with Python 3.14.10. The existing preview occupied port 8766, so the run used the README's alternate command, `python3 app.py --port 8767`. The page returned HTTP 200 and displayed Watch / defer GOLF, the $32.70 entry ceiling, and 0.00% screened weight. The companion `python3 decision.py` command took 0.06 seconds and its output matched [visible-output.json](../visible-output.json) byte for byte. This records the local rehearsal. The public prediction-only checkout contains a single Markdown file, so it cannot reproduce the app.
