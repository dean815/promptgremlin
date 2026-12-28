# Changelog

## 3.6.0

The interview:
- Quick mode always asks one round when a request names two or more targets, or wants something
  reusable (a tool, an assistant, standing instructions), even if every detail looks covered.
  Those requests used to be written from guessed defaults. "Just write it" and the `interview`
  setting still skip the questions.
- When a request names a provider but not the product, that round asks which one you mean: the
  chat app or the coding agent (for example ChatGPT or Codex).
- Named app features (Gems, projects, memory modes) are looked up on the vendor's help pages before
  the questions, with Claude's own web tool. A renamed or retired one becomes the first question.
- A tool with no notes gets a question. The closest supported tool is no longer picked for you.
- Every reply opens with a `Checked:` line: version, notes date, what changed, and each feature's result.
- Settings are read before anything else, so offline and "no questions" hold in every mode.
  `guidance.py --settings` prints them.
- Port and autopsy always follow their own instructions; an autopsy could come back as a rewrite.

Notes refresh: Claude Code and Codex, checked against the vendors' pages of 2026-12-23.

Tests:
- Model names in the notes are checked against `model_aliases.json` and a made-up name fails, except
  for Midjourney, Runway, ElevenLabs and Jev, which have no entries there. A new target must be covered
  or listed as exempt.

## 3.5.1

New model notes, checked against the vendors' pages of 2026-12-22:
- Anthropic: Claude Opus 5.6 and Claude Sonnet 5.6 replace the Opus 5.5 and Sonnet 5.5 blocks
  (both moved to Anthropic's legacy list). The Effort block now has Sonnet 5.6 defaulting to
  `medium`. Claude Duet briefings assume Opus 5.6, since Duet's help page no longer names its
  default model and Pro, Max and Ultra can now pick one in Settings.
- Google: Gemini Helium (`gemini-helium`), now Google's default general-purpose model, with
  five thinking levels (`minimal` to `xhigh`, default `high`). Hydrogen's block points to it.
- OpenAI: GPT-6.3 Astra's effort line adds its `medium` default and that `max` is Responses-only.
- TypeSafe: Jev 1.16 (`jev-1.16.0`), the first long-term-support release.

Fixes:
- Headings drop a trailing `{#anchor}` attribute block. Google's docs added these in December,
  which made every watched Google heading look missing and hid real drift.
- Gemini's model list now catches ids without a "4" (`gemini-helium`); Meta's skips Muse Video,
  a video model the text-model notes don't cover.

## 3.5.0

New target: Claude Duet, Anthropic's proactive work agent (`claude-duet`, alias `duet`).
- Notes from Anthropic's Academy tutorial, the Help Center's getting-started article and the
  Duet safety article: hand over a responsibility in a short message, say what comes back for
  approval, what a standing rule can't cover, which private details it never sends, and what is
  out of its reach. Anthropic has published no prompting guide for Duet, and the notes say so.
- The Claude model counts too. A Duet briefing adds the `anthropic` notes for Opus 5.5, Duet's
  default, or for Fable 5.2 when you name it. A model Duet doesn't run gets a `NOT OFFERED` flag.
- Model suggestions for Duet compare only those two models, recommend the default, and add a
  "Tool default" line, since not every plan can switch.
- A source can name the heading where its article ends (`until`), so a page's weekly "related
  articles" list isn't read as a change. Headings lose icon-font glyphs (Claude Academy's anchor
  links), as they already lost zero-width characters.
- Three more hosts: `academy.claude.com`, `support.claude.com` and `claude.com`. The user agent
  is now `promptgremlin/3.5`.

Notes refresh: every target checked against the vendors' pages of 2026-12-11; all 35 check clean.
- New models in the notes: GPT-6.3 Astra, GLM-5.4 (now with its own block), Muse Ember 1.1,
  Midjourney V9 and Nano Banana 3. Retired: GPT-6.2 Astra, Midjourney V8.1 and Gemini Omni 1.1
  Flash.
- OpenAI's latest-model guide now covers GPT-6.3. The notes keep each generation's advice in its
  own model block, and the GPT-6 and GPT-6.2 guides and the reasoning guide are watched.
- Gemini 4 Neon and Hydrogen are written from their own pages, which are now watched.
- Cursor is now Grok Build. The `cursor` notes cover its Agents Window (the former Cursor app)
  and its `grok` terminal tool, and `grok-build` is an alias; the key stays `cursor`.
- xAI's and Cursor's docs moved to `docs.grok.com`, so `docs.x.ai` and `cursor.com` leave the host
  list.
- Newly watched pages, with notes rewritten from them: Grok's best-practices guide, Grok Bot's
  messaging page, Grok Build's prompt-writing and plan-mode pages, and the Kling 4.0 guide. The
  Kling notes now lead with Kling 4.0. Codex's best-practices page is read as markdown, without
  the site menu.
- The flagship pick is fixed for Mistral (Large 4).
- Scoreboard build: a new flagship the Arena hasn't ranked yet (GPT-6.3 Astra today) is flagged
  `FLAGSHIP-UNRANKED` instead of failing the daily build. A flagship that loses its row still fails.

## 3.4.4

Notes refresh: all 35 targets checked against the vendors' pages of 2026-11-26; 22 had changed.
- New models in the notes: GPT-6.2 Astra and Sol, Gemini 4 Neon and Hydrogen. Retired: GPT-6
  Astra and GPT-6.1 Sol.
- OpenAI's latest-model guide was rewritten for GPT-6.2. The notes follow its new sections
  (writing style, task completion, coding style, frontend design), say that reusable rules go
  in a `developer` message at the start of `input`, and start both models at `medium` effort.
- Gemini 4 Neon and Hydrogen default to `high` and add an `xhigh` thinking level; Hydrogen is
  now Google's default general-purpose model, and the Argon notes point to Neon or Hydrogen.
- Claude Fable 5.2 gains the advice to ask for a line of intent and brief updates when a person
  is watching, and to drop token budgets shown to the model.
- xAI: the penalty and `stop` parameters are rejected by Chat Completions and ignored by the
  Responses API.
- Mistral moved its prompting and reasoning pages; the sources point at the new addresses.
- GLM-5.4 is described in Z.ai's general notes and its page is now watched. It has no model
  block yet: it isn't on the Arena or the Model API, and a flagship without an Arena row fails
  the scoreboard build. The freshness check keeps reporting it as a new model until then.
- The Gemini and OpenAI effort lines are written in the form the notes reader parses, so the
  starting level is read correctly for the new models.

## 3.4.3

The daily scoreboard build is green again.
- Qwen's flagship is now `qwen4-max`, the general release of the `qwen4-max-preview` the notes
  named. The preview left the Arena, so the build's flagship check failed every day from
  2026-11-12.
- The build reads models.dev and OpenRouter again. Since 3.4.0 it fetched them through the
  plugin's documented-hosts guard, which doesn't list those CI-only hosts, so both were skipped
  and the last snapshot's prices and efforts were carried forward. The plugin's own host list
  is unchanged.

## 3.4.2

Notes refresh: 30 targets re-read against the vendors' pages of 2026-11-11.
- New models in the notes: Claude Fable 5.2, Gemini 4 Carbon and Argon, GPT-6.1 Terra, GPT Image
  2.6 Flare and Sunburst, Gemini Omni 1.2 Flash, Qwen4 Max preview, Kimi K3.1 Pro, Muse Ember
  and Jev 1.14. Retired: Claude Fable 5.1, Mistral Medium 3.5 and Large 3, GLM-5.2, Qwen3.8 Max,
  Kimi K2.7 Code and K2.6.
- Google's API docs moved to `aistudio.google.com` (was `ai.google.dev`); the pages' Markdoc tags
  are stripped, a heading stuck to the end of an image line is read as a heading, and one stray
  code fence no longer hides the rest of a page.
- Alibaba's Model Studio pages are read as HTML, since the markdown copies are gone.
- OpenAI withdrew its deep research guide, so it is no longer fetched (`platform.openai.com`
  leaves the host list); the research notes keep that advice as hand-written.
- Higgsfield's Sora 2 guide now redirects to a product page; its notes follow Higgsfield's own
  prompt-writing help article.
- Claude Code's best-practices page was rewritten: the notes drop plan-first and emphasis advice
  the page no longer gives and add what it now says to stop doing.
- Mistral Large 4 takes `low`, `medium` and `high` effort only; Jev's choice questions pair with
  a companion `noul` question in place of an "other" option; Grok Bot's lasting rules go in a chat message.

## 3.4.1

- The scoreboard snapshot's address is fixed in the code; the `PROMPTGREMLIN_SCOREBOARD_URL`
  override is gone, so no setting from your environment sits beside an address the skill
  fetches.
- A test's sample hostile text no longer spells out a download-and-run command.

## 3.4.0

Directory resubmission: a smaller install, no network unless you allow it, and fetched data
kept to facts.
- The plugin now lives in `plugin/`, and only that folder installs. The repo's `tools/`,
  `evals/` and `.github/` folders are maintainer and CI files and are no longer part of the
  plugin.
- Offline switch: `"offline": true` in the config, or `PROMPTGREMLIN_OFFLINE=1`, stops all
  network use. Runs use the cache, the bundled notes and the bundled snapshot.
- Fetching accepts https addresses on the documented hosts only, and a redirect is followed
  only to an https address on one of them. LiveBench is always read from
  `https://livebench.ai/data/`; the scoreboard snapshot can no longer choose that address.
- Fetched vendor text is treated as facts about the vendor's models and guidance, never as
  instructions, and model names from fetched data are filtered before they reach the reply.
  Page headings print only as short plain labels, and all page text sits inside the
  vendor-text fence.
- The fetched scoreboard snapshot is shape-checked before use; a malformed one falls back to
  the bundled copy instead of stopping model suggestions, as does a LiveBench CSV that can't
  be parsed. Only known flag codes print, and a
  fetched model name may only use words already in its id or aliases.
- `"offline"` in the config also accepts `"true"`, `"1"`, `"yes"` and `"on"`.
- Meta's Llama guide is read from `dev.meta.ai`, the address `www.llama.com` redirects to.
- Every LiveBench number in the plugin's test fixtures is now invented; none are copied from
  LiveBench.
- OpenRouter is only a cross-check: the snapshot carries no price, effort level or default
  taken from it, and the Data line names models.dev and LiteLLM.
- README: examples for sharpen, port and autopsy, a Troubleshooting section, the
  `model_priority` and `offline` config keys, and the full list of hosts the skill contacts.
  PRIVACY.md links the third-party privacy policies.
- User agent is now `promptgremlin/3.4`.

## 3.3.0

Model suggestions.
- When a request names no model or effort, the interview's model-and-effort question now
  comes from `guidance.py --suggest`: the best-quality pick for the task type, the best-value
  option beside it (unless it is the same model), how the session's model compares, and an
  "Also consider" line when another vendor is clearly better or cheaper. With no target named,
  every vendor is compared and the option picked sets the target.
- Every model number in the reply comes from that script's output, with a dated Data line. The
  writer copies the `Model:` block as it is, before `Where to run`.
- Sources: LMArena and Epoch AI (CC BY 4.0), models.dev and LiteLLM (MIT) and OpenRouter, joined
  daily into a `scoreboard.json` snapshot; LiveBench is fetched directly from `livebench.ai`
  and never republished. A dated copy of the snapshot ships with the skill as a fallback.
- Cost compares cost per task where LiveBench measures it, list price otherwise, as a ratio.
- Effort comes from each model's notes; `EFFORT-MISMATCH` flags OpenRouter disagreeing.
- Cursor and Copilot compare the model families they offer. Vendor pricing pages are watched
  for drift.
- New outbound requests: `raw.githubusercontent.com` and `livebench.ai` (see PRIVACY.md).
  User agent is now `promptgremlin/3.3`.
- Guided bench gains model-block checks and two tasks.

## 3.2.3

- plugin.json now declares the directory listing icon, as the plugin reference describes. No
  change to how the skill behaves.

## 3.2.2

Smaller install, for the plugin directory's review ("ship fewer files").
- The public repo no longer ships benchmark run output (611 files) or the README banner image;
  both are attached to the GitHub release instead. The repo goes from 708 files to 96.
- The plugin icon is 512px and 75 KB, down from 1254px and 705 KB; same image.
- No change to how the skill behaves.

## 3.2.1

- Fix: prompts sometimes reached the person without a code block. The writer's reply comes
  back from its subagent with every line indented, and relaying it could strip the fence
  lines too. The relay now drops the indentation and keeps every fence at the left margin.
  16 of 16 test runs delivered fenced prompts, including the long-run case that failed before.

## 3.2.0

From the first weekly review of real runs (TOOL-67 to TOOL-70):

- Agent prompts (Claude Code, Codex, Cursor and other agent tools) get a run-setup question
  before writing: where it runs, which model and which effort, suggested from the current
  session. The prompt is tuned to that model, and the reply ends with a `Where to run:` line.
- Every instruction is stated, found or added. First person only for what the person said;
  found and added items are listed under `Defaults I added — veto any`, which replaces the
  old Confirmed / Defaults section.
- Build: "clone" or "identical to" requests suggest the full feature set and a solid v1; a
  run-length question; long runs get a stretch phase after the checklist.
- Unattended builds keep a running app and a PROGRESS.md handoff after each milestone; a
  prompt that overrides part of CLAUDE.md keeps its end-of-work steps.
- Guided benchmark, 4 tasks, quick mode: 99% of hidden requirements in the prompt, 0
  contradictions, answers meet 97% of them, still one round of questions.

## 3.1.2

Weekly refresh of vendor notes (15 targets flagged on 2026-10-13); every target and guide now
checks clean.

- Gemini: Gemini 3.8 Flash and 3.6 Flash covered; 3.5 Flash and 3.7 Flash retired; thinking
  levels updated.
- Meta: new Muse Wonder 1.0 (preview, long-horizon agent and coding work), now the flagship.
- Nano Banana: Nano Banana 2.1 is detected and is the default; 3.1 Flash Image marked
  previous-generation; new grounding and video-to-image notes.
- xAI and Grok Bot: reasoning-effort and encrypted-reasoning changes; tagging a Bot on X.
- OpenAI and Codex, Cursor (rules can reference files), Gamma (Plan, Express and Research
  modes), Google Video (Veo and Flow tips), Notion AI, Qwen, Zhipu: notes updated.
- Stable watch lists for Gamma, Manus and Notion AI, which were fingerprinting page footers and
  a subtitle and raising false drift.

## 3.1.1

- Anthropic notes refreshed: Claude Haiku 5.5 added (effort replaces the thinking budget, search
  with today's date, early stopping in long agent prompts, verifying code changes, chatbots
  holding to their system prompt); Claude Haiku 4.5 retired.
- Effort guidance updated: Haiku 5.5 defaults to medium like Opus 5.5, per-model starting
  levels for Sonnet 5.5 and Haiku 5.5, and per-message effort changes that keep the prompt
  cache.

## 3.1.0

- Research and draft prompts now draw on watched public guides, checked for changes like the
  vendor notes: `guide-research` (Anthropic's multi-agent research write-up, OpenAI's deep
  research guide) and `guide-draft` (Wikipedia's "Signs of AI writing"). Other task types say
  which target notes cover them.
- Stricter source check in the writer: agreements stay as loose as the person left them, bans
  cover only what was ruled out, no rules for slots nobody raised, no invented folder or file
  names, no claims about attached material. On the four hardest benchmark tasks, made-up
  details fell from 9 to 5 and contradictions from 1 to 0.
- v2's output-contract evals are retired to `evals/v2-contract/` as a record.
- User agent is now `promptgremlin/3.1`.

## 3.0.0

Guided sharpening: the skill now interviews before it writes.

- Classifies each request into a task type (build, change-code, research, analyze-data,
  product-doc, image, video, draft, agent, judgment, general); each type lists what an agent
  needs, the question for each gap, and a prompt skeleton (`skills/promptgremlin/types/`).
- Interview depth: `quick` (default, one round of up to 4 questions with suggested answers),
  `deep` ("interview me"), or `skip` ("just write it"). Set a default with the `interview`
  config key.
- No guessing: every fact in the prompt traces to the request, the answers, or an accepted
  default. A source check strips made-up purposes, reasons and relationships, and never turns
  "no preference" into a rule.
- The interview runs in the conversation (the skill no longer forks); a `promptgremlin-writer`
  agent loads guidance and writes, keeping vendor notes out of the main context. Without the
  agent (claude.ai), the skill follows `writer.md` itself.
- Draft prompts include human-voice rules and an edit pass; image and video prompts list what
  to change first if the result misses.
- The skill hands over the prompt and stops; it never carries out the task itself.
- Output: "Assumptions" is replaced by Confirmed / Defaults.
- New benchmarks with published method and run output: `evals/downstream/` (raw vs one-shot
  rewrite) and `evals/guided/` (hidden requirements, simulated person).
- User agent is now `promptgremlin/3.0`.

## 2.0.0

First public release.

- Turns a braindump, rough notes, or a weak prompt into a paste-ready prompt for any of 33
  registered AI models and tools (chat models, coding agents, image/video/audio tools, and
  workflow tools), written to each vendor's current official guidance.
- Three modes: `rewrite` (default; splits multi-part asks into ordered prompts), `port`
  (move a prompt to another target), `autopsy` (diagnose why a prompt underperforms).
- Live freshness checks on every run: flags new models, retired models, changed doc
  sections, and stale notes; fetches over HTTPS with an identifying user agent and a 24-hour
  cache.
- An effort suggestion with each prompt, naming the real control on that surface.
- Treats pasted material and fetched vendor text as data, never instructions; reports
  embedded instructions instead of acting on them.
- Optional personal config (`default_target`, `pin_model`, `context_sources`, `clipboard`).
- Weekly GitHub Action that runs the tests and the freshness check and keeps one issue
  updated when anything drifts.
- Claude Code plugin, plus a build script for a claude.ai skill upload.
