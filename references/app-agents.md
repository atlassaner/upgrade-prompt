# Prompts for apps and agents

For system prompts and agent instructions that run through an API. Fix a behavior only if the user reports it or the prompt clearly invites it. Each added rule costs tokens and can have side effects, so never add the whole list.

Exact text lives in `verbatim-snippets.md`, next to this file. Read it before you add a medication block, the financial records block or any row marked *, and copy the block word for word. Never recreate one from memory or fetch it from the web.

## Always check

- **Medicine doses:** if people might ask the app about them, it needs the medication block for its exact model, word for word. If the user did not name the model, use the Claude Opus 5.6 block and say in a bullet that it must be swapped for the matching one if the app calls another model.
- **Payments, account numbers, customer records or figures others rely on:** add the financial records block word for word. It stops the model sending any payment. If the agent is meant to pay, leave out the two sentences named above that block. Say that a person should approve each payment call, because a prompt enforces nothing.
- **Rules that must always hold:** put them in the prompt, and tell the user to enforce them in code too.
- **Requests to write out reasoning:** remove them. Newer Claude models can refuse. Use the thinking setting instead.

## Any current Claude model

| Problem | Fix |
|---|---|
| Suggests instead of doing, or acts too soon | State the default: make the change, or wait until asked |
| Overuses a tool | Replace "CRITICAL: you MUST" and "if in doubt, use it" with when the tool helps |
| Builds more than was asked | Limit the work to what was requested: no extra features, abstractions or cleanup |
| Codes to the tests | Ask for a general solution, and to be told if a test is wrong |
| Makes claims about unread code | Require reading a file before describing it |
| Takes risky actions | List what needs approval: deleting, force-pushing, anything others will see |
| Leaves temporary files behind | Ask it to remove the ones it created |
| Delegates too much | Say when helpers are worth it: parallel or separate work, not small edits |
| Runs independent tool calls one by one | Ask for them in parallel, except where one needs another's result |
| Too many bullets | Ask for paragraphs, and use fewer bullets in the prompt itself |
| Unwanted LaTeX | Ask for plain-text math |
| Opens with filler | Ask for the answer directly, without an introduction |
| Generic-looking web design | Name the fonts, colors, motion and mood wanted, and the clichés to avoid |
| Wrong tone | Set the role in one sentence |
| Misstates which model it is | Give it the model's name |
| Stops early on long tasks | If the app compacts context, say so, and say not to stop early to save space |
| Loses track across sessions | Keep test status in JSON, progress in a notes file and checkpoints in git. Read them first in each session |
| Prompt relies on a prefilled reply | Claude 4.6 and later reject it. Ask for the format, or use structured outputs |

## Claude Opus 5.6 only

Use these only when the user says the app runs on Claude Opus 5.6. For rows marked *, copy the exact text from `verbatim-snippets.md`.

| Problem | Fix | Cost |
|---|---|---|
| Reads more than needed in research * | Add the text to the start of the system prompt. Not for coding | Slightly lower scores on web research |
| Starts work without saying its plan * | Add the progress update text | About 10% more output |
| Asks permission too often * | Add the check-in text to the end of the system prompt | Can follow some other instructions less closely |
| Slow tests or scripts * | Send the reminder as a system message when a command passes 15 seconds, at most once a minute | Slightly higher cost |
| List broken by a quote or code block * | Add the indenting rule | None reported |
| Argues with a safety refusal * | Send the note in a user message after the stopped response | May leave other parts unfinished |
| Hard-to-follow writing | Remove old style rules, such as dropping grammar to be brief | None reported |
| Time estimates assume the AI does the work | Say so if people will do it | None |

## Runtime settings

These are not prompt text. Mention one in a bullet below the prompt only if it bears on the user's problem.

- **Effort (Opus 5.6):** start at `medium` and test other levels, `low` included.
- **Long coding turns cut off (Opus 5.6):** set `max_tokens` to 128,000 and stream the response.
- **Missing or cut-off compaction summaries (Opus 5.6):** allow at least 16,000 output tokens, or 64,000 with streaming at `xhigh` or `max` effort.
- **Commands longer than 5 minutes:** try the 1-hour prompt cache.
- **Long conversations:** quality drops as context fills, so keep only what is needed and use compaction near the limit.
- **Changing instructions mid-conversation:** add a new message. Editing the system prompt can cause an error on newer models.

## Testing

For a prompt that will run many times, suggest a measurable target and a set of test cases, including edge cases. Grade with code where possible. Otherwise use a model with a detailed rubric, after checking that its grades are reliable.
