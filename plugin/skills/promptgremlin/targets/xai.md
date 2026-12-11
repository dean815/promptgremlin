---
family: xai
kind: family
last_verified: 2026-12-11
sources: [model-pages, reasoning, best-practices]
---
## All models
- SpaceXSI (xAI) publishes a best-practices guide for Grok text and reasoning models: mostly request setup, with one line on prompt wording. (best-practices)
- Reasoning is always on and cannot be disabled; the model reasons before it answers, so state the task, constraints, and output format directly. Skip "think step by step" scaffolding and visible-plan requests. Give a prompt tuned for another model a comparable tuning pass for Grok. (reasoning#Key features, #The reasoning_effort parameter; best-practices#Design the eval; hand-written for the scaffolding advice)
- Put static content first (system prompt, few-shot examples, reference documents), the changing question last, and only append to a conversation, so the cached prefix stays identical. In code, give each conversation one `prompt_cache_key` and reuse it every turn. (best-practices#Use prompt caching to lower cost; model-pages#Important details)
- Set `temperature` to 0.7 and `top_p` to 0.95 explicitly on every request and stay close to them; quality usually drops otherwise, and a `temperature` above 1 is sampled as 1. (best-practices#Sampling parameters)
- Never emit `presence_penalty`, `frequency_penalty`, or `stop` for these reasoning models: Chat Completions returns a `400` error, and the Responses API accepts but ignores them. (reasoning#The reasoning_effort parameter)
- `max_output_tokens` caps only the visible answer, not reasoning or function call tokens, and defaults to 128,000 tokens; set it above the longest answer expected. (best-practices#Output length)
- Input is text and images, output is text only, so a prompt can attach images but must not ask for image, audio, or file generation. (model-pages#At a glance)
- Tools are function calling, web search, X search, and code execution. In agent prompts, say which tool answers which kind of question and when memory alone is not acceptable. (model-pages#At a glance; hand-written for the routing advice)
- Use the Responses API (`POST /v1/responses`); Chat Completions is deprecated and discards the model's earlier thinking across turns and tool calls. In code, send every output item back exactly as received (reasoning items, `function_call` items, then your `function_call_output`), never `output_text` alone, and list `reasoning.encrypted_content` in `include`. Keep a conversation on one team's API keys, or its reasoning may be ignored with no error. Never restate earlier reasoning in the prompt. (best-practices#Use the Responses API, #Keep reasoning in agent loops; model-pages#Important details; reasoning#When encrypted reasoning is dropped)
- For long agent loops, name what must survive context compaction (open tasks, decisions, file paths). (best-practices#Keep reasoning in agent loops; hand-written for the keep-list)

## Effort
- API: `reasoning.effort` (Responses API) or `reasoning_effort` (xAI SDK): `"low"`, `"medium"`, `"high"` (default), `"xhigh"`; `"none"` returns a `400`. Set it explicitly on every request. Map max to `"xhigh"` (grok-4.6 and later; `"high"` on grok-4.5). Low suits fast agent loops and simple tool calls, medium data analysis and long context, xhigh the hardest problems when latency does not matter. (reasoning#The reasoning_effort parameter, #Effort levels; best-practices#Reasoning effort)
- Grok apps and Grok Bot: no effort control is documented; use a plain "take your time" line. (hand-written)

## grok-4-7
- Current recommended model, API name `grok-4.7`: 500,000-token context, May 2026 cutoff, no text output limit, reasoning always on at any effort. The model page lists only the Responses API for it. (model-pages#At a glance, #Using the API)
- A "Fast" variant is the same model on faster infrastructure, available only inside Grok Build, not the public API. Prompts do not change. (model-pages#Fast variant)
- Encrypted reasoning returns on every Responses API reply without being requested, but only a summary of the reasoning can be streamed, so do not write prompts that depend on quoting its own reasoning. (model-pages#Important details; reasoning#Summarized reasoning content; hand-written for the consequence)
