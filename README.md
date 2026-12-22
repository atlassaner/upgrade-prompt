<div align="center">

<img src="assets/cat.png" alt="A blocky black cat with a curled tail, cut out of a pale ASCII-style texture" width="300">

# upgrade-prompt

### Rough prompt in. Clear prompt out.

A Claude Code skill that rewrites your prompt so it's ready to paste into any AI.<br>
It fills in what the AI would have to guess, and never runs the prompt itself.

[![License: MIT](https://img.shields.io/badge/license-MIT-14131A?style=flat-square)](LICENSE)
[![Claude Code skill](https://img.shields.io/badge/Claude_Code-skill-5A50C8?style=flat-square)](https://code.claude.com/docs/en/skills)
[![Modeled after Anthropic's prompting guides](https://img.shields.io/badge/modeled_after-Anthropic's_prompting_guides-7C73DB?style=flat-square)](#08--sources)
[![Works with any AI](https://img.shields.io/badge/works_with-any_AI-14131A?style=flat-square)](#03--how-it-works)

[**Install**](#02--install) · [See it work](#01--see-it-work) · [How it works](#03--how-it-works) · [Sources](#08--sources)

</div>

![Sketch: a sticky note reading "make my landing page better" goes through /upgrade-prompt and becomes a page with a goal, steps, limits and a check](assets/hero.svg)

> **Where the rules come from:** this skill is based on and modeled after Anthropic's official prompting guides for Claude, listed under [Sources](#08--sources). It is an independent project, not affiliated with or endorsed by Anthropic.

## 01 // see it work

You type:

```text
/upgrade-prompt for Claude Opus 5.6: what's the monthly payment on a 240000 loan at 6.1% over 25 years, just give me the number
```

You get back:

```text
What is the monthly payment on a 240,000 loan at 6.1% annual interest over 25 years? Assume a fixed rate, compounded monthly, fully repaid through equal monthly payments.

Before you give a number, work the calculation out step by step, in your thinking or with a tool, even when the user asks for the number only.

Reply with just the monthly payment, rounded to two decimal places.
```

Below the prompt, the skill explains what it changed. Here, it stated the loan assumptions so you can correct them, asked for the working first because number-only answers can be wrong, and kept your "just the number" request.

This is real output from a test run. Your wording will vary.

## 02 // install

You need [Claude Code](https://code.claude.com/docs/en/overview) and Git. This command works in PowerShell, macOS and Linux terminals:

```sh
git clone https://github.com/atlassaner/upgrade-prompt "$HOME/.claude/skills/upgrade-prompt"
```

Start a new Claude Code session and type `/upgrade-prompt` followed by your prompt. To update later:

```sh
git -C "$HOME/.claude/skills/upgrade-prompt" pull
```

If you already have a skill in that folder, move it somewhere else first.

## 03 // how it works

The skill looks for what the AI would otherwise have to guess, and fixes only that. A prompt with no gaps comes back unchanged.

![Sketch: five cards. Goal: what is it for? Context: what must it know? Result: what does done mean? Limits: what must not change? Check: how is it verified?](assets/gaps.svg)

| Gap | Rough | Clearer |
|---|---|---|
| Goal | "make it better" | "so more visitors book a call" |
| Context | "my bakery" | "my bakery, `[name and town]`" |
| Result | "fast" | "loads in under 2 seconds" |
| Limits | nothing said | "keep the existing branding" |
| Check | nothing said | "check it at phone and desktop widths" |

When an important fact is missing, you get a `[placeholder]` to fill in. The skill is told never to make one up.

### Different prompts get different rules

![Sketch: your prompt branches four ways. Any AI gets the core rules. Image or video adds subject, setting, light, style and camera. App or agent opens app-prompts.md. Claude Opus 5.6 can get up to four fixes for that model.](assets/routing.svg)

- **Any AI:** the core rules work for prompts to Claude, ChatGPT, Gemini and others.
- **Image or video:** it fills in visual details, such as composition and lighting.
- **App or agent:** it opens [`app-prompts.md`](app-prompts.md), which matches common problems to fixes. Everyday prompts never load that file.
- **Claude Opus 5.6:** it can add fixes for polished visuals, number-only answers, strict word limits and full-detail work. They apply only when the prompt is for that model.

## 04 // more ways to use it

```text
/upgrade-prompt make a poster for my school's science fair

/upgrade-prompt for ChatGPT: summarize this report and tell me if we should renew the contract

/upgrade-prompt system prompt for my support agent: You are helpful. ALWAYS use the search tool.
```

Name the AI you're writing for if you can, because some fixes depend on it.

## 05 // what it won't do

- Run your prompt, even if the prompt says "build" or "delete".
- Edit your application's code. It rewrites prompt text that you give it.
- Guarantee a better answer. It removes guesswork, but the result still depends on the AI and the details you fill in.

## 06 // how it was tested

By hand, on a small set of sample prompts run with Claude Opus 5.6. They checked that model-specific fixes appear only for the right model, that a plain-page request doesn't get the visuals fix, and that required safety text is copied word for word. The tests compared rewritten prompts, not the answers those prompts produce. There is no automated test suite.

## 07 // what's in here

| File | Purpose |
|---|---|
| [`SKILL.md`](SKILL.md) | The skill: core rules, model fixes and reply format |
| [`app-prompts.md`](app-prompts.md) | Extra guidance for app and agent prompts |
| [`LICENSE`](LICENSE) | MIT |
| [`assets/draw.py`](assets/draw.py) | Draws the sketches on this page, using only Python's standard library |

To change a sketch, edit `draw.py` and run `python assets/draw.py`.

## 08 // sources

The rules are based on these pages of Anthropic's documentation, read on 21 December 2026:

- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
- [Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
- [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

The rules are written in this project's own words, except for short quoted instructions from the Opus 5.6 guide. Anthropic's pages are linked, not copied here. They may change after that date, so trust them over this skill where the two differ.

Claude is a trademark of Anthropic.

## 09 // license

[MIT](LICENSE). It covers this project's own work, not the header image or the lines quoted from Anthropic's guide.
