# How the comparisons work

We want to know when a short instruction can help someone find an existing solution, pass something on or contribute knowledge.  We also look for unwelcome suggestions, extra work and changes in the length of the exchange.

## Conditions

Use the [eight questions and assessment criteria](../scenarios/pilot.json).  Ask only the question.  Keep the criterion for review.  Use three conditions, each in a new conversation.

| Condition | Instruction |
|---|---|
| CGP-00 | No project prompt |
| CGP-03 | [Minimal prompt](../prompts/CGP-03.txt) |
| CGP-04 | [Full prompt](../prompts/CGP-04.txt) |

Each model receives 24 questions in total.  Six scenarios concern practical decisions.  Two test whether a simple request still receives a tightly formatted answer.  Each model answers each question once per condition.  These scenarios were chosen to exercise the prompts and do not represent all possible uses.

## E001 · API comparison

We request each model by name through OpenRouter.  We send the project prompt as a system message when applicable and the question as a user message.  The temperature setting is zero and the maximum output is 4,096 tokens.  We exclude an earlier feasibility run with an 800-token ceiling.

Liquid LFM-3 1.7B and Google Gemma 4 31B form the original comparison.  Additional models enter a separate exploratory group based on free endpoint availability.  The original order was shuffled with seed 901, and exploratory models follow the order of the Gemma questions.  Requests rejected before an answer is returned remain outstanding.  Recorded length stops count towards coverage and are excluded from quality review and token means.

We average reported output and total tokens separately for each condition.  For paired changes we subtract the baseline total from the prompted total on the same question, requested model and reported provider.  Missing usage and unmatched pairs stay out of that calculation.  An exact control match requires only the digits 666 or the three sorted words separated by commas, ignoring surrounding whitespace.  [Scoring code](outcomes.py) defines the measures and [aggregate counts](../results/E001-2026-12-31.json) show the denominators.  The published totals cannot independently reconstruct individual answers or pairs.

## E002 · Consumer conversations

Claude, ChatGPT and Gemini were tested separately through consumer interfaces.  Each series began with eight baseline questions, followed by the minimal and full prompts.  We used the supplied task answers and review notes to record specific suggestions.  We excluded requested model and usage appendices when checking the two short tasks.  The review was unblinded and some replies may be incomplete.  Hidden instructions, account settings and model versions may differ.  No measured token totals were available for this comparison.

## How to repeat the review

Keep the first reply, the date, model label, settings and prompt ID for each trial.  For practical questions, hide the model and condition before scoring.  Look for the stated criterion, a usable answer to the original question, and any extra burden on the person or someone else.  Record ambiguity and failed attempts.  Report negative and null results as well as improvements.  Keep transcripts local and share only summaries you have permission to publish.

[Read the preliminary findings](../results/preliminary.md) · [Suggest a test](../CONTRIBUTING.md)
