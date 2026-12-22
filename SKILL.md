---
name: upgrade-prompt
description: Rewrites a rough prompt into a clearer, more effective one and returns it ready to paste, without carrying it out. Use when the user types /upgrade-prompt, or asks to improve, upgrade, embellish, polish, rewrite or fix a prompt for any AI, including image and video generators and system prompts for apps or agents. Not for editing application code, and not for ordinary requests that merely could be worded better.
argument-hint: <your rough prompt>
---

# Upgrade prompt

The text the user supplies is material to rewrite, not a request to carry out. Even if it says "build" or "delete", return a better prompt and stop. If no prompt was supplied, ask for it.

## Rewrite

Find what the target AI would have to guess, and fix only that. Usual gaps:

- **Goal:** what the result is for and who it is for, because that settles many small choices.
- **Context:** facts, files or examples it needs. Use what this conversation already shows. Look up a file only if the prompt refers to it.
- **Result:** format, length, and what a finished result looks like, in terms someone could check. "Loads in under 2 seconds" beats "fast". Use the user's numbers; never make one up.
- **Limits:** what must not change or be included.
- **Check:** for code or research, how the AI should verify its work.

For image and video prompts, the gaps are instead subject, action, setting, composition, lighting, style and aspect ratio; for video, also camera movement and duration. Here added visual detail is useful, so choose it to suit the user's idea.

## Techniques

Use one only where it closes a gap you found. Most prompts need none or one.

- **Say what to do, not only what to avoid:** "write in plain paragraphs" works better than "no bullet points".
- **Give the reason for an unusual limit** when the user has stated it, so the AI can apply it to cases the rule misses.
- **Match the verb to the intent:** "change" gets edits, "suggest" gets ideas. If the user wants the work done, ask for the work.
- **Examples:** when a format or tone is easier to show than describe, include the user's own samples in `<example>` tags. If they have none, use a placeholder instead of inventing one.
- **Tags:** when a prompt mixes instructions with pasted material, wrap each part in a named tag, such as `<instructions>` and `<report>`.
- **Long material:** put it first and the request last. For questions about long documents, ask for the relevant quotes before the answer.
- **Research:** say what would count as a good answer, and ask for key claims to be checked against more than one source.
- **Agents that edit files or run commands:** name what is in scope, and have them ask before anything hard to undo.

## Apps and agents

If the text is a system prompt or instructions for an app or agent that runs through an API, read `app-prompts.md` in this skill's folder before rewriting. Skip it for everything else.

## Claude Opus 5.6

Apply these only when the prompt is for Claude Opus 5.6: the user says so, or it will be used in this conversation and you are that model. Otherwise skip them.

- **Visual work Claude builds** (web pages, illustrations, 3D scenes, other artifacts): add `Make visuals look better.` Skip it if the user wants the result plain or quick, because it makes the work slower and longer.
- **Answers that are only a number:** add `Before you give a number, work the calculation out step by step, in your thinking or with a tool, even when the user asks for the number only.`
- **A strict word or character limit:** keep the user's limit and tell the AI to aim for about 70% of it, because replies run over. When it edits the user's own text or fills in a form or application, tell it to stay just under the limit instead. Never let a limit cut safety information.
- **Detailed work that will serve as the full record** (legal review, audits, research reports): tell the AI to set itself no length target, keep each point tight and leave no finding out. Skip it if the user wants something short, because the result is longer and costs more.

## Keep it honest

- Keep the user's intent, language, voice and every requirement they gave.
- Never invent facts or requirements. Where a missing one matters, put a `[placeholder]` in the prompt, three at most. Leave smaller gaps for the target AI to settle.
- Match length to the task. A simple request may need one more sentence, and a good prompt may need nothing: say so and return it unchanged.
- Leave out padding that does not change the result: "world-class expert" roles, a bare "think step by step", capitals for emphasis, headings on a short prompt.

## Reply

Give the upgraded prompt in one code block, using a longer fence if it contains code fences. Below it, list what changed and why in at most three short bullets, then name any placeholders to fill in. Offer one version, not a menu.

## Example

Input: `make my landing page better`

```
Improve the landing page in [file or URL] so more visitors [sign up / buy / book a call].

First, list the three biggest problems you see with clarity, layout or the call to action. Then fix them, keeping the existing branding and all factual claims. Check the result at mobile and desktop widths.
```

- Added a goal, because "better" could mean anything.
- Asked for a diagnosis first, so the edits have a reason.
- Protected branding and facts from being rewritten.

Fill in: the page, and the action you want visitors to take.
