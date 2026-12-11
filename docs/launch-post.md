# From a company valuation to a portfolio decision

**AI use.** I used OpenAI Codex to integrate the prior models, run reproducibility checks, and help write the project materials. I used Purdue GenAI Studio’s `gemma4:26b-a4b` to challenge the baseline recommendation and propose a reversal trigger. I used Antigravity’s Gemini 4 Hydrogen High to compare a second response to the same prompt.

**Educational use.** This project is for education and does not constitute investment advice.

A valuation can tell a committee what a company might be worth under a set of assumptions. An allocation decision needs another step. How much should a portfolio own at the price being considered, and how much of the portfolio could it lose if the operating assumptions disappoint? The GOLF Committee Workbench follows both questions for Acushnet Holdings, the company behind Titleist and FootJoy. The example begins with a hypothetical cash sleeve and asks whether a first position deserves consideration.

## How the two analyses connect

On the corporate side, the app reuses the Project 1 operating forecast and discounted cash flow model. It calculates free cash flow to the firm under downside, base, and upside scenarios. The scenarios vary assumptions such as product growth, gross margin, and inventory days. Those changes affect the business through different channels. Higher inventory, for example, ties up cash that could otherwise be available to capital providers. The valuation converts the forecast cash flows into an enterprise value and adjusts for financial claims and other balance-sheet items to reach a per-share estimate.

The portfolio screen uses two of those estimates directly. The base value sets an entry ceiling after allowing a 20% margin of safety. The downside value is used to estimate the position's loss in that scenario at the tested price. A position must fit within the 5% issuer cap and a modeled loss budget of 1% of the sleeve. The screen then checks how much of the sleeve stays in cash, using the reserve calculation from Project 2. These limits are classroom policy choices. A committee could change its policy after considering the purpose and constraints of its actual portfolio.

At the $79.82 reference price, the base estimate of $40.88 implies a $32.70 entry ceiling. The downside estimate of $25.29 implies a modeled position loss of 68.32%. Under the stress budget alone, the candidate would be capped at about 1.46% of the sleeve. The price comparison stops it before anything is allocated. The resulting action is to keep the sleeve in cash and watch GOLF. Showing both calculations helps a reviewer see which condition controls the action and which condition would still matter if the valuation gate were satisfied.

## What the committee needs to challenge

The most important limitation is the chronology. The reference close and valuation anchor are December 31, 2025. The evidence includes company information through August 6, 2026, so this pairing is useful as a retrospective classroom exercise. A decision made at year-end could not have used the later filing or guidance. The app blocks a price carrying a different date from the valuation anchor, and the evidence cutoff is displayed independently to keep the remaining limitation visible. The terminal value also represents about 77.5% of base enterprise value. Assumptions about operations beyond the explicit forecast have considerable influence on the result.

The workbench includes a separate evidence challenge. A generative model receives the screen result and a small set of dated evidence summaries. It must identify a reason to challenge the proposed allocation and propose an observable trigger for reconsideration. The software checks that the response contains the required fields and that its quote matches its cited evidence. A reviewer then checks the interpretation against the actual source. That second step matters because a model can quote a valid source and still draw a conclusion the source does not support. In the Purdue run, the quote check passed, but Gemma described the historical close as current and said that $48.56 was below $32.70. Checking both claims against the baseline showed why the quote check needs a reviewer. The $79.82 historical close exceeds the entry ceiling, so the recommendation to defer still holds.

## What a second review would require

The system decision is to revise before decision use. To reconsider a pilot allocation, the committee would need a refreshed price and contemporaneous company evidence, followed by a rerun of the valuation and portfolio stress calculations. A refreshed price at or below 80% of refreshed base value would clear the first gate. The stress budget, issuer cap, and cash floor would still apply. A committee considering real decision use would also need to confirm that the hypothetical cash sleeve and its limits reflect the actual investment mandate.

The proposed committee ask is to retain cash while refreshing the evidence and independently reviewing the inputs, limits, and AI interpretation. The app and frozen output give that reviewer something concrete to reproduce. They show which price was used, how the forecast becomes a position limit, and what would have to change before bringing GOLF back for an allocation decision.
