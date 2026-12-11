---
family: openai
kind: family
last_verified: 2026-12-11
sources: [prompt-engineering, latest-model, gpt-6-guide, gpt-6-2-guide, effort, chatgpt]
---
## All models
- Describe the result needed, how to verify it, and which decisions the model may make on its own. (prompt-engineering#Prompting current models)
- Lay the prompt out as identity, instructions, examples, then context, with Markdown headers for sections and XML tags around pasted documents. Reference data goes near the end. (prompt-engineering#Message formatting with Markdown and XML)
- For few-shot, give diverse inputs paired with the exact desired outputs. (prompt-engineering#Few-shot learning)
- In API use, rules that hold across turns go in the first `developer` message in `input`; top-level `instructions` is for a single turn. Both outrank `user` messages. (prompt-engineering#Message roles and instruction following, #Version prompts in code)
- Coding agents: define the agent's role, show how to call its tools with concrete examples, name the tests to run, and state any Markdown formatting rules. Have it validate patches; a patch tool can report success on failure. (prompt-engineering#Prompting current models, #Prompting best practices for GPT-6.3)
- Long agentic tasks: ask it to plan the work start to finish, keep going until the request is fully resolved, say why before a notable tool call, and track progress with a task list tool or rubric. (prompt-engineering#Prompting current models)
- Frontend: name the libraries the project requires. In a large codebase, also give visual principles, UI/UX specifics (typography, colors, spacing, interaction states, accessibility), file structure, and component examples. (prompt-engineering#Prompting current models)
- API requests: with effort above `none`, leave out `temperature`, `top_p`, `top_logprobs` (and `logprobs` in Chat Completions). To change effort mid-conversation, add a `configuration_update` input item rather than editing the prompt, so the cached prefix holds. (gpt-6-guide#Update API and model parameters, gpt-6-2-guide#Update API and model parameters, effort#Change reasoning mid-conversation)
- GPT-6.3 Astra: for a message to others, give the audience and purpose and say what stays out. For code-driven animation, describe the motion, say named tools (WebGL, Blender) are examples, and if it can inspect the render, have it check motion between frames. (latest-model#Writing for others, #Code-driven animation)
- ChatGPT app prompts: headings for context, instructions, constraints. One deliverable per prompt. For facts, ask for sources, labelled uncertainty, and a list of assumptions. (chatgpt#Scope the problem, #Write the prompt clearly, #Improve accuracy)
- Behavior advice is per generation: GPT-6.3, GPT-6.2, and GPT-6 each have their own guide. Use the target model's block, and test any advice borrowed from another generation. (hand-written: pointer)

## Effort
API: `reasoning.effort` (Responses) or `reasoning_effort` (Chat Completions). 6.3 Astra takes `low`, `medium`, `high`, `xhigh`, `max`; 6.2 Sol rejects `none`; 6.1 Terra, Luna accept it. Start: GPT-6.2 Sol `medium`. Codex: Low, Medium, High, Extra High. ChatGPT app: write `Effort: <low|medium|high> (ChatGPT app: the model picker's thinking/effort option, pick the nearest; not API reasoning.effort)`, or "not settable here" if the plan has no such option. Don't invent app option names, but still give the line. (effort#Reasoning effort, gpt-6-2-guide#Update API and model parameters, hand-written)

## gpt-6-3-astra
- Flagship. Start from the existing prompt and cut broad formatting, coding-style, and frontend-design instructions one at a time, keeping the conventions and output formats the app relies on. (latest-model#Prompting best practices)
- Unattended work: say how to verify the result, let it try other approaches, have it ask before substituting a different result, and if one part is blocked, finish the rest and report the gap. (latest-model#Task completion)
- Tell it to weigh pushback on its merits. If the app shows progress updates, say how often and what to report. (latest-model#Independent judgment, #Progress updates)
- No Pro or Ultrafast mode. In Codex, pick it for a change that spans packages. (latest-model#Migrating from GPT-6.2 Astra, codex:best-practices#Strong first use)

## gpt-6-2-sol
- Follows the GPT-6.2 guide. Concise and direct by default: revisit "be concise" lines, and ask for a self-contained final answer. (gpt-6-2-guide#Writing style)
- With unclear intent it may propose a next step and wait: state the outcome to complete and which decisions need the user, and let it make reasonable, reversible assumptions and state them. (gpt-6-2-guide#Task completion)
- Coding: describe the codebase's conventions and what callers rely on. Frontend: specify imagery and typography. (gpt-6-2-guide#Coding style, #Frontend design)
- No `none` effort (use `low`, also for `minimal`); start new work at `medium`. Tool calling needs Responses. Codex's docs say to start here for most tasks. (gpt-6-2-guide#Update API and model parameters, codex:best-practices#Strong first use)

## gpt-6-1-terra
- Covered by the GPT-6 guide, whose advice was observed on another model: test it here. (gpt-6-guide#Prompting best practices)
- It may ask or stop at a plan: say to infer intent, treat request phrasing as an instruction, and finish; approval comes last, on a reviewable result. (gpt-6-guide#Initiative and follow-through)
- Say user instructions outrank skill files; specify prose or structure and phrases to avoid. (gpt-6-guide#Instruction following, #Personality and writing style)
- Accepts `none` effort; tool calling needs Responses (Chat Completions supports the model, not tools). Coming from GPT-5.6 Terra, compare on representative images and workflows at the same effort. Codex's docs give it no starting effort. (gpt-6-guide#Limitations, #Update API and model parameters, hand-written)

## gpt-6-luna
- Covered by the GPT-6 guide, whose advice was observed on another model: test it here. (gpt-6-guide#Prompting best practices)
- It may ask or stop at a plan: say to infer intent, treat request phrasing as an instruction, and finish; approval comes last, on a reviewable result. (gpt-6-guide#Initiative and follow-through)
- Say user instructions outrank skill files; specify prose or structure and phrases to avoid. (gpt-6-guide#Instruction following, #Personality and writing style)
- Accepts `none`, but Chat Completions function calling works only at `none`; reasoning with tools needs Responses. In Codex, start at High. (gpt-6-guide#Update API and model parameters, codex:best-practices#Strong first use)
