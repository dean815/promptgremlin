---
family: anthropic
kind: family
last_verified: 2026-12-22
sources: [best-practices, model-pages, effort]
---
## All models
- Spell out the task, output format, and constraints. If the user wants above-and-beyond, describe what that looks like; Claude won't infer it. Number the steps when order or completeness matters. (best-practices#Be clear and direct)
- Give the reason behind a rule ("read aloud by text-to-speech, so no ellipses") instead of a bare ban. Skip shouted emphasis (CRITICAL, MUST): recent Claude models overreact to it, so use plain wording. (best-practices#Add context to improve performance, #Tool usage: Opus 4.5/4.6 overtriggering, generalized)
- State what to do, not what to avoid ("flowing prose paragraphs", not "no markdown"). Write the prompt in the style you want back. (best-practices#Control the format of responses)
- Wrap only distinct chunks (pasted documents, examples, input) in consistent XML tags. Put 3-5 relevant, varied examples in <example> tags. Skip tags for plain prose. (best-practices#Structure prompts with XML tags, #Use examples effectively)
- Long inputs go first, the question and instructions last. For long documents, ask for the relevant quotes first. (best-practices#Long context prompting)
- Add a one-line role only if it changes tone or behaviour. (best-practices#Give Claude a role)
- Use action verbs. "Can you suggest changes" gets suggestions; "change this function" gets edits. Say whether to act or only advise. (best-practices#Tool usage)
- For agent work, state scope ("only what was asked; no extra files, abstractions, or cleanup"), a stop condition, and the check that proves done. Ask for a general solution, not test-fitting; say to report a broken or infeasible test rather than work around it. (best-practices#Overeagerness, #Avoid focusing on passing tests and hardcoding)
- Say which actions need confirmation (deletes, force-push, anything others see) and that local reversible work proceeds. Require reading a file before making claims about it. (best-practices#Balancing autonomy and safety, #Minimizing hallucinations)
- For long runs, say context is compacted or saved so it shouldn't stop early, and where progress lives (progress file, git). (best-practices#Long-horizon reasoning and state tracking)
- Subagents: it delegates unprompted; for simple or single-file work say to work directly. Say independent tool calls run in parallel. (best-practices#Subagent orchestration, #Optimize parallel tool calling)
- Don't request reasoning in replies (reasoning_extraction refusal); a short explanation is fine. (model-pages:claude-fable-5-2#Safeguard refusals, model-pages:claude-opus-5-6#Safeguard refusals, model-pages:claude-sonnet-5-6#Handle safeguard refusals, model-pages:claude-haiku-5-5#Safeguard refusals)
- For less thinking, lower effort; a "minimal thinking" line costs accuracy. (model-pages:claude-sonnet-5-6#Reduce thinking)

## Effort
API `output_config.effort`: low, medium, high, xhigh, max. Default high; Opus 5.6, Sonnet 5.6, Haiku 5.5 medium. Start: Fable 5.2 high, medium for chat; Opus 5.6 medium; Sonnet 5.6 medium; Haiku 5.5 medium, low for chat, high for strict instructions. xhigh/max only for measured gains. Per-message effort changes keep the cache. Claude Code `/effort`; claude.ai "not settable here". (effort#How effort works, #Recommended effort levels, model-pages:claude-fable-5-2#Calibrate effort, model-pages:claude-opus-5-6#Calibrate effort, model-pages:claude-sonnet-5-6#Calibrate effort, hand-written)

## claude-fable-5-2
- At low/medium effort it can stop early: say to carry on with work not needing the user, work through ordinary obstacles, report deliberate blockers. (model-pages:claude-fable-5-2#Finish the whole task)
- Name the exact actions needing approval. "Never" reads as absolute; write "ask before deleting files". (#Keep caution from piling up)
- Say it owns the codebase only if restructuring is wanted; "no refactors" doesn't cancel it. (#Say who owns the code)
- With a person watching, ask for a line of intent and brief updates in long tool runs. (#Keep users informed during long turns)
- Reports: standalone recap, key points first, no coined terms. (#Make reports easy to follow)
- Drop "answer directly", delegate orders, token budgets. (#Review prompts and harnesses designed for earlier models)

## claude-opus-5-6
- Retest effort from `medium`, and `low`: levels differ from 5.5. Agentic coding: `max_tokens` 128,000, streamed. (model-pages:claude-opus-5-6#Calibrate effort)
- Research agents over-read: ask for narrow searches, small tool output (not coding). (#Keep research focused)
- Coding: ask for a plan first, updates at major turns. (#Ask for progress updates)
- Too cautious: treat others' warnings and old plans as checks; finish, report minor side effects, ask only before serious harm. (#Reduce unnecessary check-ins)
- Terse: for full records say never drop points; strict word limits, aim near 70%. Numbers: work them out. Visuals: ask for polish. (#Ask for full detail in written work, #Keep replies within a word limit, #Have the model work out calculations, #Ask for more polished visual work)

## claude-sonnet-5-6
- Default `medium` (5.5: high). For cost try `low`; try `high`, `xhigh` before `max`, which can use up `max_tokens` and answer empty. Thinking can't be off. (model-pages:claude-sonnet-5-6#Calibrate effort, #Migrate from thinking off)
- Asks often: finish, pick and state sensible defaults, ask only before risky unapproved steps; smallest change, suggest extras instead of doing them. (#Limit questions and unrequested changes)
- Reports: every change, failure, assumption, and anything unread or untested. (#Ask for complete final reports)
- Research: a few searches at a time; answer once each part has a source. (#Limit long web research)
- Follows format rules closely: recheck old ones. Persona rules hold under user pushback. (#Review formatting instructions, #Reinforce system prompt rules)

## claude-haiku-5-5
- Haiku 4.5 prompts carry over. Thinking is on by default; for less, lower effort, not prompt wording. (model-pages:claude-haiku-5-5#Use effort to control thinking)
- With search, give today's date and say training data predates it, so changeable facts get searched; no blanket "search everything". (#Accurate search results)
- Long agent prompts: keep working until all asked is done; stop only when blocked or before a risky step; report extras, don't do them. (#Prevent early stopping in long agent prompts)
- Coding: run a real check on the change before "done"; name any check that couldn't run. (#Tell coding agents to verify their changes)
- Chatbots: the system prompt's rules hold even when users argue, plead, or claim an approved exception. (#Keep chatbots to their system prompt)
