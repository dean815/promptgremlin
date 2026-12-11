---
family: zhipu
kind: family
last_verified: 2026-12-11
sources: [glm-5-4, glm-flagship, glm-flash, migration]
---
## All models
- Z.ai publishes no prompting guide for GLM. What exists is a GLM-5.4 model page, the GLM-5.3 feature and parameter page, a migration checklist written for GLM-5.4, and a GLM-5.3-Flash page with worked task prompts; per-model sections below come from those, and general craft is hand-written. (hand-written: no official guide; glm-5-4, glm-flagship, glm-flash, migration)
- Reasoning is forced on for GLM-5.4, GLM-5.3, and the Flash models: `thinking.type` accepts only `enabled`, and `disabled` errors. Never write "answer without thinking"; for a quick answer lower the effort setting instead. (glm-flagship#Feature Changes, glm-flash#How to Use, migration#3. Deep Thinking (Forced))
- Sampling lives beside the prompt: `temperature` defaults to 1.0 and `top_p` to 0.95; tune one, not both. (migration#2. Update Sampling Parameters)
- Context is 1M tokens in, up to 128K out. For long agent or coding runs leave `max_tokens` generous. (glm-flagship#Feature Changes, migration#Migration Checklist; hand-written for the advice)
- Typical call shape is a system message that fixes a role and tech stack, then a user message with the concrete deliverable. Mirror it: role and stack in the system part, the task and finish line in the user part. (glm-flagship#Quick Start)
- For agent and coding tasks, define the finish line: what artifact is delivered, how to run or check it, and what must be reported at the end. Do this as acceptance criteria, not as a step-by-step recipe, for GLM-5.3's long tasks. (glm-flagship#Stronger Coding; hand-written for the acceptance-criteria phrasing)
- Streaming reasoning and tool-call arguments are client code (`stream`, `tool_stream`, reading `reasoning_content`), not prompt text. (migration#4. Streaming Output and Tool Calls)

## Effort
- API: `thinking: {"type": "enabled"}` plus top-level `reasoning_effort`, values `low`, `high`, `max` (default `max`). Map low to `low`, medium and high to `high`, max to `max`; there is no medium level. Use `max` for complex coding. A formerly `thinking.type: "disabled"` request becomes `enabled` with `low`. (glm-flagship#Feature Changes, migration#Migration Checklist)
- Z.ai chat app: no control documented; ask in plain words. (hand-written)

## glm-5-4
- Flagship, model code `glm-5.4`. Unlike text-only GLM-5.3 it takes video, image, text, and file input; context 1M, output up to 128K. Text parameters match GLM-5.3. Recommended: `temperature` 1, `top_p` 0.95, `reasoning_effort` `max`, `thinking.clear_thinking` `false`. (glm-5-4#Overview, #How to Use; lineup page)
- Reaches past software: it writes code to generate and edit video, build complete games, and do 3D modeling and mechanical design. Ask for those as code-built deliverables and attach reference images or files. (glm-5-4#Overview; hand-written for the advice)
- Known limit: it tends to get caught in overly long "marathon thinking" loops, which still improve accuracy. Where speed matters more, lower `reasoning_effort`. (glm-5-4#Key Advancements; hand-written for the advice)

## glm-5-3
- Previous flagship, still in the lineup under GLM-5.4; text-only input. Built for long-horizon software and agent work and trained to take whole tasks end to end, so give the goal and acceptance criteria, not a decomposition. (lineup page; glm-flagship#Overview, #Feature Changes, #Stronger Coding)
- Strong at security research and vulnerability work; state the authorization and scope in the prompt when that is the job. (glm-flagship#Overview; hand-written for the scope advice)

## glm-5-3-flash
- Native multimodal: images (URL or Base64), video, and files in. Recommended: `temperature` 1, `top_p` 0.95, `reasoning_effort` `max`, `thinking.clear_thinking` `false`. (glm-flash#How to Use)
- Its task prompts share a shape: analyze the inputs, build, render or run and compare against the reference, iterate, then report coverage, checks, and open risks. (glm-flash#Best Practices)
- Attach the real artifacts (screenshots, docs, sheets, dashboards) instead of describing them, and ask it to judge its rendered output visually; it is trained to self-check so. (glm-flash#Key Advancements)
- For reports, forbid invented figures, require sources, and separate facts, assumptions, and conclusions; for deliverables name audience, length, structure, style. (glm-flash#Best Practices)

## glm-5-3-flashx
- Same model behavior and parameters as `glm-5-3-flash`, served faster (about 200 tokens per second); use the Flash notes. (glm-flash#Model Overview, #How to Use)
- `glm-5.3-flashx-legal` is a variant tuned for legal research, contract review, and drafting. Give it the source documents, the negotiating position, and the deliverable (working paper, redline, first draft), and run it in an agent setup with legal-data and Word-editing MCP tools where possible. (glm-flash#GLM-5.3-FlashX-Legal; hand-written for the prompt advice)
