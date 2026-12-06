# Closing questions block

Use this file when the user wants Claude to end answers with follow-up questions, review prompts, or a "worth a second look" list. Adapt the wording to the project. Keep the skip rules: they are what stop the questions from turning into noise.

Adapted from Anthropic's discernment-nudge skill (github.com/anthropics/skills, Apache 2.0, read 2026-12-06). If the user can install that skill, recommend it instead of pasting this block, and do not use both.

## Ready-to-paste block

```
## Closing questions
After an answer I may act on (advice, a plan, a draft, estimates, data analysis, or claims I will repeat), end with two or three questions I could send back to you as written. Each names one specific figure, reasoning step, or assumption you made about my situation, so I can check it before acting. Ask at most once per conversation, because repeating it turns into nagging.

Leave them out when I asked you to verify or cite inline, asked for the quick version, asked you to review my own work, gave you the material to summarize or reformat, asked for your opinion, or the answer is creative work, casual chat, a simple lookup, an explanation, or code I will run. In those cases the checking is already done or is mine to do.
```

## Why each skip rule exists

| Skip when | Reason |
|---|---|
| User asked to verify, cite, or flag uncertainty | The checking belongs inline. A closing list repeats what they already asked for |
| User asked for the quick version | They opted out of scaffolding. Adding it reads as not listening |
| User asked Claude to review their work | The review is the checking step. Asking them to re-check it is circular. Put open questions inside the review |
| User gave the material | They hold the source and judge the match. Flag doubt about faithfulness inline |
| User asked for an opinion | Opinions are weighed, not fact-checked. Hedge a shaky fact inline instead |
| Creative work, casual chat, lookups, explanations, code they will run | Nothing to verify, or running it is the verification |

## Conflicts to check before adding it

- If the user's preferences already end answers with questions Claude asks them, do not add this as well. Two question blocks at the end of each reply compete. Merge them into one rule.
- If the project requires a fixed report ending, place the questions before that ending, not after it.
