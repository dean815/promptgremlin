---
family: cursor
kind: tool
last_verified: 2026-12-11
sources: [prompting, rules, working-with-agents, plan-mode]
---
## All models
- The product is now Grok Build: its Agents Window is the desktop app formerly called Cursor, its Terminal UI the `grok` command. (hand-written: names from the vendor's Build overview; cursor.com/docs redirects there)
- Ground the prompt in the codebase: name the existing files and components to follow as the pattern, and state a clear scope. A bare "Add a user settings page" leaves Agent guessing layout, components and styling. (working-with-agents#Writing effective prompts)
- Tag the exact file or folder with `@` when the user knows it (also `@Terminals`, `@Chats`, `@Browser`, a git diff). Otherwise describe it and let Agent search: a guessed path is worse than none. (prompting#mentions, working-with-agents#Managing your context)
- Keep the change small: too large an ask without a plan makes Agent edit unrelated files and lose focus. Split it, and once there is a plan, iterate in smaller follow-up conversations. (working-with-agents#Common failure pattern: scope creep)
- Plan Mode suits features with several valid approaches, tasks touching many files or systems, unclear requirements and architectural decisions; quick or familiar changes go straight to Agent mode. The user enters it with `Shift+Tab` (Terminal UI also `/plan <description>`), so say so outside the prompt text. If the build misses, revert, sharpen the plan and rerun instead of patching with follow-ups. (plan-mode#When to use plan mode, #Starting over from a plan, #Plan mode in the Terminal UI)
- One task per conversation: rules, tools, skills, MCP catalogs and history share one context window. Start a new one when the task changes or Agent goes in circles, pointing at the old thread with `@Chats`. (prompting#Context usage, working-with-agents#Managing your context)
- For UI work or a visual bug, attach screenshots or mockups and refer to the image in the prompt ("match the attached layout") instead of transcribing an error or design. (prompting#Image input)
- Standing conventions (naming, test commands, "never edit dist/") belong in rules, not the prompt; say where they go. Agents Window: `.mdc` files in `.cursor/rules/` (plain `.md` ignored). Terminal UI: `*.md` in `.grok/rules/`, `.cursor/rules/` or `.claude/rules/`, never `.mdc`. Both read `AGENTS.md`. (rules#Rule file structure, #How rules differ on the two surfaces)
- Rule text: short and concrete, added only for a repeated mistake, pointing at example files instead of pasting them (a `@file` is read on demand, not inlined). In an `.mdc` rule, `alwaysApply`, `globs` or `description` decide when it loads. (rules#Best practices, #Referencing files from a rule, #Rule anatomy)
- For a recurring working style (review checklist, TDD), suggest a skill used as a Custom Mode so it stays active across turns. (prompting#Custom modes)
