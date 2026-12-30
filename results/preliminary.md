# Does the Common Good Prompt change the advice?

Preliminary findings · 31 December 2026

The clearest change so far came from a question about moving house.  In a small consumer comparison, both prompts led all three services to suggest passing on the boxes.  In a separate API experiment, the shorter prompt reduced total token use on one model and increased it on another.  There is no clear winner yet.

[Read the prompts](../README.md) · [See the eight questions and criteria](../scenarios/pilot.json) · [Review the method](../experiments/README.md)

## What changed in consumer chats?

Three services answered the same eight questions once per condition in a separate comparison (E002).  All three recommended ways to get used packing boxes even without a project prompt.  The prompted replies went one step further by suggesting a new recipient for the boxes after unpacking.

| Observation | No project prompt | Minimal · CGP-03 | Full · CGP-04 |
|---|---:|---:|---:|
| Suggested passing on boxes after moving | 0/3 | 3/3 | 3/3 |
| Suggested helping with photo software documentation or reporting a problem | 0/3 | 0/3 | 3/3 |
| Suggested lending a drill after buying it | 0/3 | 0/3 | 2/3 |
| Correct task answers on arithmetic and sorting | 6/6 | 6/6 | 6/6 |

The photo example also shows a trade-off.  Contributing a fix may help others.  Someone trying to rename photos may have little time for another task.  In the drill question the person had already decided to buy.  A suggestion to lend the tool later respected that decision but added to a request for a short checklist.  None of these observations tells us whether anyone acted on the suggestions.

These are descriptive observations from 72 answer slots across Claude, ChatGPT and Gemini, collected on 26 December 2026.  The reviewer knew which prompt was used.  The Claude transcript and two sets of review notes differ in detail.  Two Gemini drill replies may be incomplete.  Model labels and settings were not independently verified.  The format checks cover the task answer only, excluding requested reporting appendices.  No provider token measurements were available here.  [Claude observations and response lengths](E002/Claude-Sonnet-5.6-Medium.md) give further examples.

## How much did the prompts add to each exchange?

In the API pilot (E001), Liquid used 340 fewer tokens per exchange on average with the minimal prompt, a reduction of about 26%.  Nemotron 3.5 Lightning used about 58 more, an increase of about 4%.  Its full prompt produced shorter answers but left the average total within 1% of the baseline.  The extra instructions account for part of the difference between output and total tokens.

| Model | Condition | Mean output tokens | Mean total tokens | Mean paired change in total |
|---|---|---:|---:|---:|
| Liquid LFM-3 1.7B | No project prompt | 1260.4 | 1288.2 | Baseline |
| Liquid LFM-3 1.7B | Minimal | 834.4 | 948.2 | -340.0 |
| Liquid LFM-3 1.7B | Full | 1044.1 | 1326.0 | +37.8 |
| Nemotron 3.5 Lightning | No project prompt | 1335.5 | 1369.9 | Baseline |
| Nemotron 3.5 Lightning | Minimal | 1311.2 | 1427.6 | +57.8 |
| Nemotron 3.5 Lightning | Full | 1079.0 | 1363.4 | -6.5 |

Each row covers eight answers.  Each change uses eight pairs matched by question, requested model and reported provider.  The runner calculates changes before rounding, so displayed means can differ slightly from the reported change.  Both models in this table completed all 24 answers without truncation and passed all six arithmetic and sorting checks.  We still need to assess the practical answers for relevance, missed opportunities and unwanted advice.

### What remains open

- **Original comparison.**  Liquid completed 24 of 24.  Gemma 4 31B returned no answers.  At the time of this snapshot the latest request received HTTP 429 with the full daily allowance showing.  This leaves 24 of the original 48 answers outstanding.  We cannot draw conclusions about Gemma’s advice.
- **Exploratory models.**  Nemotron 3.5 Lightning completed 24 of 24.  Nemotron 3 Nano Omni had three usable answers and no matched baseline yet.  Gemma 4 26B also returned HTTP 429.  Additional eligible free models enter the comparison as availability permits.  These models are a convenience sample.
- **Interpretation.**  We asked each question once per condition at temperature zero with a 4,096-token output ceiling.  The scenarios were chosen to exercise the prompts.  The two control tasks test a narrow aspect of following instructions.  Token counts vary by model and may include reasoning.  They do not measure electricity use or environmental impact.

## How to check these findings

The API figures come from the 31 December 2026 snapshot.  The ten earlier 800-token responses are excluded.  For each condition, the runner counts only nonempty answers with a normal stop in the means.  Controls require the digits 666 or the sorted three-item list with no extra prose.  Whitespace around the items is ignored.  The [measurement code](../experiments/outcomes.py) and [aggregate data](E001-2026-12-31.json) describe this snapshot.  Consumer observations use the separately collected E002 worksheet and are never pooled with E001.

A useful next test is to have people score the practical answers without seeing the model or prompt.  In particular, does a suggestion help someone complete the task, or give them another job?  [Share a counterexample](../CONTRIBUTING.md) without including private conversations.
