# GOLF Committee Workbench

**AI use.** I used OpenAI Codex to integrate the prior models, run reproducibility checks, and help write the project materials. I used Purdue GenAI Studio’s `gemma4:26b-a4b` to challenge the baseline recommendation and propose a reversal trigger. I used Antigravity’s Gemini 4 Hydrogen High to compare a second response to the same prompt.

**Educational use.** This classroom analysis is for education and does not constitute investment advice.

The workbench combines the Project 1 Acushnet Holdings (GOLF) cash-flow model with the Project 2 reserve-eligibility calculation. It evaluates a hypothetical cash sleeve considering a first GOLF allocation. The Project 2 SMH analysis remains a separate assignment.

## Run

Use Python 3.10 or later. From this repository root:

```sh
python3 app.py
```

Open http://127.0.0.1:8766. If needed, choose another local port with `python3 app.py --port 8767`. The screen runs offline. Reproduce the baseline with `python3 decision.py` and compare with [visible-output.json](visible-output.json). A price entered in the form is a scenario input tied to the historical valuation anchor.

Run the published training-case reconciliation and regression checks with `python3 -m unittest -v test_validation`.

## Evidence challenge

For Purdue GenAI Studio, obtain an API key and a model ID available to your account. In zsh or bash, enter the key privately and start the app from the same shell:

```sh
read -rs GENAI_API_KEY
export GENAI_API_KEY
export GENAI_MODEL="your-available-model-id"
python3 app.py
```

Click **Request Purdue review**. If the API is unavailable, open **Exact prompt and manual fallback**, use that prompt in the approved interface, then paste the raw JSON and click **Validate pasted review**. Record the exact prompt, raw reply, model, date, and your disposition. The app checks structure and the quoted source. Independently check the challenge and reversal trigger against the source and screen. An accepted response supplies the committee challenge and monitoring trigger, which the numeric screen does not generate. Keep your API key local. [Purdue API guide](https://docs.rcac.purdue.edu/services/genai/api/)

## Scope and reuse

The December 31, 2025 price and valuation anchor are paired with company evidence through August 6, 2026. This is a retrospective scenario with later information. It cannot establish what was knowable at the price date. The intended user is a classroom buy-side committee screening a first GOLF position over three to five years, with quarterly review. Eligible holdings are cash and long-only GOLF common equity. The initial 100% cash sleeve, 20% margin of safety, 5% issuer cap, 1% portfolio stress-loss limit, and 3% cash floor are classroom policy assumptions.

- Project 1 forecast and DCF live in `financial_projection.py` and `integrated_golf.py`. The capstone restores the earlier workbench’s bounded base gross-margin control (44%–50%) and displays its effect on forecast cash flow and valuation.
- Project 2’s rule-by-rule mandate review is adapted in `decision.mandate_checks`. It carries forward long-only and fully invested checks, the exposure cap and reserve floor, and adds a DCF-based stress-loss check for GOLF. Its `portfolio.reserve_eligible_weight` calculates the cash reserve. The SMH-specific return, volatility, and concentration assumptions belong to the separate Project 2 decision.
- `decision.evaluate` links the base valuation to the entry ceiling and the downside valuation to size. It blocks mismatched price dates.

See the [decision memo](docs/decision-memo.md), [validation record](docs/validation-and-ai-use.md), and [manifest](MANIFEST.md).
