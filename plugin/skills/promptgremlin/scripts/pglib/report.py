"""Build the per-target briefing, the all-targets freshness report, and refresh output."""
import datetime as dt
import json
import re
from pathlib import Path
from typing import NamedTuple

from . import fetch as F
from . import lineup as L
from . import notes as N
from . import registry as R
from . import sections as S

PLUGIN = Path(__file__).resolve().parents[4]
CHANGED_CAP = 1500   # per changed section, at most
# OUTPUT_BUDGET is a hard cap on the briefing. The header, FLAGS line and notes parts always print
# in full; if they alone exceed it, the budget only governs the changed-section block (which then
# shrinks to nothing and is replaced by the Omitted line).
OUTPUT_BUDGET = 7400
MIN_SECTION = 300     # smallest slice worth showing; below this a section is omitted instead
OMIT_RESERVE = 400    # room kept for the "Omitted (budget)" line when sections are dropped


class Ctx(NamedTuple):
    reg: dict
    reg_path: Path
    notes_dir: Path
    offline: bool
    today: dt.date
    now: dt.datetime
    force: bool = False  # bypass the 24h cache (refresh reads and fingerprints live text)


class Collected(NamedTuple):
    parts: list
    flags: list
    changed: list
    states: list
    chosen: object
    flagship: object


def _get(url, fmt, ctx):
    return F.fetch(url, fmt, offline=ctx.offline, now=ctx.now, force=ctx.force)


def _wrap_vendor_text(source, body):
    """Fence fetched vendor text so the reader treats it as data. The fence can't be forged from inside."""
    body = body.replace("<<<", "< < <").replace(">>>", "> > >")
    source = source.replace('"', "'").replace("<<<", "").replace(">>>", "")
    return f'<<<vendor-text source="{source}">>>\n{body}\n<<<end vendor-text>>>'


def _lineup(entry, ctx):
    """(models, flagship, Fetched or None when the entry has no lineup)."""
    return _lineup_full(entry, ctx)[:3]


def _worst_state(states):
    """Aggregate of loaded states: stale < cached < live; "missing" when none loaded."""
    for st in ("stale", "cached", "live"):
        if st in states:
            return st
    return "missing"


def _lineup_full(entry, ctx):
    """_lineup plus two items: `empty` (a spec loaded text but parsed to no models) and
    `complete` (every spec loaded text with no error).

    Retirement is only safe when the lineup is complete: a spec that failed leaves its models
    out of `models`, which would otherwise read as RETIRED.

    entry["lineup"] may be one spec or a list of specs. Models from every spec that loaded are
    concatenated in order and de-duplicated; the flagship comes from the first spec that yields
    one. The returned Fetched is aggregate: text is None only when no spec loaded, and error is
    set when any spec failed to load cleanly (so callers still raise FETCH-FAIL).
    """
    specs = entry.get("lineup")
    if not specs:
        return [], None, None, False, False
    if isinstance(specs, dict):
        specs = [specs]
    models, flagship, fetched, empty = [], None, [], False
    for spec in specs:
        f = _get(spec["url"], spec["format"], ctx)
        fetched.append(f)
        if f.text is None:
            continue
        found = L.parse(f.text, spec)
        empty = empty or not found
        flagship = flagship or L.flagship(found, spec)
        models += [m for m in found if m not in models]
    complete = all(f.text is not None and not f.error for f in fetched)
    if len(fetched) == 1:
        return models, flagship, fetched[0], empty, complete
    loaded = [f for f in fetched if f.text is not None]
    errors = [f.error for f in fetched if f.error or f.text is None]
    states = {f.state for f in loaded}
    agg = F.Fetched(
        "\n".join(f.text for f in loaded) if loaded else None,
        _worst_state(states),
        min((f.date for f in loaded), default=None),
        "; ".join(e or "no text" for e in errors) or None)
    return models, flagship, agg, empty, complete


PLAIN_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,63}")


def _source_urls(name, src, model_ids):
    """[(fingerprint key, url)]; url_pattern sources expand once per model."""
    if src.get("format") == "none":
        return []
    if "url" in src:
        return [(name, src["url"])]
    # Ids can come from a fetched model list and land in the URL's path: plain ids only.
    return [(f"{name}:{m}", src["url_pattern"].format(model=m)) for m in model_ids
            if PLAIN_ID.fullmatch(m)]


def _suspect_parse(models, note_ids):
    """True if models is non-empty, >= 2 notes, and would retire > 50% of notes."""
    if not models or len(note_ids) < 2:
        return False
    retired_count = sum(1 for m in note_ids if m not in models)
    return retired_count > len(note_ids) / 2


def _lineup_flags(key, entry, note_ids, ctx):
    """Fetch the lineup and judge it against the notes.

    Returns (models, flagship, retired, flags, states). A suspect or incomplete lineup
    retires nothing: its missing models failed to load, they didn't leave the lineup.
    """
    flags, states = [], []
    models, flagship, lf, empty, complete = _lineup_full(entry, ctx)
    if empty:
        flags.append(f"FETCH-FAIL {key} lineup (empty parse)")
    if lf is not None:
        if lf.text is not None:
            states.append(lf)
        if not ctx.offline and (lf.text is None or lf.error):
            flags.append(f"FETCH-FAIL {key} lineup")

    retired = []
    if models:
        if _suspect_parse(models, note_ids):
            matched = sum(1 for m in note_ids if m in models)
            flags.append(f"FETCH-FAIL {key} lineup (suspect parse: matched {matched} of {len(note_ids)} noted models)")
        else:
            new, retired = L.compare(models, note_ids)
            if not complete:
                retired = []
            flags += [f"NEW MODEL {m}" for m in new] + [f"RETIRED {m}" for m in retired]
    return models, flagship, retired, flags, states


def _choose_model(model, models, note_ids, flagship, retired, flags):
    """The model the briefing is about: the one asked for, else the flagship, else the
    first live noted model. Appends UNKNOWN MODEL to flags when the ask matches nothing."""
    if not (note_ids or models):
        return None
    if model:
        q = L.norm_id(model)
        chosen = L.match_model(q, list(dict.fromkeys(models + note_ids))) or q
        if chosen not in models and chosen not in note_ids:
            flags.append(f"UNKNOWN MODEL {chosen}")
        return chosen
    return flagship or next((m for m in note_ids if m not in retired), None)


def _source_drift(entry, page_models, ctx):
    """Fetch every source page and compare it with the stored fingerprints.

    Returns (flags, changed, states, live_ok, all_none): live_ok is True when a required
    source was verified within 24h; all_none when the target has no fetchable source.
    """
    flags, changed, states = [], [], []
    stored_fps = entry.get("fingerprints", {})
    live_ok, all_none = False, True
    for name, src in entry.get("sources", {}).items():
        if src.get("format") != "none":
            all_none = False
        for fp_key, url in _source_urls(name, src, page_models):
            f = _get(url, src["format"], ctx)
            # An optional source may fail silently only until it has been fingerprinted.
            quiet = src.get("optional") and fp_key not in stored_fps
            if f.text is None:
                if not ctx.offline and not quiet:
                    flags.append(f"FETCH-FAIL {fp_key}")
                continue
            # Flag cache fallback errors even when text is present
            if f.error and not ctx.offline and not quiet:
                flags.append(f"FETCH-FAIL {fp_key}")
            states.append(f)
            # cached = verified live < 24h ago, so it still counts as recently verified
            if f.state in ("live", "cached") and not src.get("optional"):
                live_ok = True
            if "url_pattern" in src and fp_key not in stored_fps:
                # notes for this model were never verified against its page; one flag, no dump
                flags.append(f"DRIFT unfingerprinted {fp_key}")
                continue
            fp = stored_fps.get(fp_key, {})
            page = S.before(f.text, src.get("until"))
            for kind, detail, body in S.drift(fp_key, page, src.get("watch", ["##"]), fp):
                if kind == "changed":
                    flags.append(f"DRIFT {detail}")
                    changed.append((detail, body))
                else:
                    flags.append(f"DRIFT {kind} {detail}")
    return flags, changed, states, live_ok, all_none


def _note_parts(key, notes, chosen, retired):
    """The notes blocks a briefing prints: All models, the chosen model, Effort."""
    parts = [f"## {key}: All models\n\n{notes.blocks.get('All models', '(no notes)')}"]
    if chosen and chosen in notes.blocks and chosen not in retired:
        parts.append(f"## {chosen}\n\n{notes.blocks[chosen]}")
    if "Effort" in notes.blocks:
        parts.append(f"## {key}: Effort\n\n{notes.blocks['Effort']}")
    return parts


def _collect(key, model, ctx, expand_all=False):
    entry = ctx.reg[key]
    notes_path = ctx.notes_dir / f"{key}.md"
    if not notes_path.exists():
        return Collected([], [f"NO NOTES {key}"], [], [], None, None)
    notes = N.load(notes_path)
    note_ids = N.model_ids(notes)

    models, flagship, retired, flags, states = _lineup_flags(key, entry, note_ids, ctx)
    chosen = _choose_model(model, models, note_ids, flagship, retired, flags)

    # url_pattern pages: just the chosen model for a briefing; every live noted model plus the
    # flagship for a freshness check.
    page_models = [chosen] if chosen else []
    if expand_all:
        page_models = list(dict.fromkeys(page_models + [m for m in note_ids if m not in retired]))
    src_flags, changed, src_states, live_ok, all_none = _source_drift(entry, page_models, ctx)
    flags += src_flags
    states += src_states

    if all_none or (N.is_stale(notes, ctx.today) and not live_ok):
        flags.append(f"STALE {key} (last verified {notes.meta.get('last_verified', 'never')})")

    parts = _note_parts(key, notes, chosen, retired)
    offered = entry.get("models") or []
    if offered:
        # The tool runs only these models of the families it uses; the first is its default.
        hit = L.match_model(model, offered) if model else offered[0]
        if hit is None:
            flags.append(f"NOT OFFERED {L.norm_id(model)} ({key} runs {', '.join(offered)})")
        model = hit or offered[0]
    for used in entry.get("uses", []):
        sub = _collect(used, model, ctx, expand_all)
        parts += sub.parts
        flags += sub.flags
        changed += sub.changed
        states += sub.states
        chosen = chosen or sub.chosen
        flagship = flagship or sub.flagship
    return Collected(parts, flags, changed, states, chosen, flagship)


def _state_summary(states):
    """Report the worst state: stale < cached < live < notes-only.

    Uses that state's actual retrieval date (oldest for stale, cached; newest for live) and
    HH:MM when the cache metadata has it.
    """
    for st, pick in (("stale", min), ("cached", min), ("live", max)):
        group = [s for s in states if s.state == st and s.date]
        if group:
            best = pick(group, key=lambda s: (s.date, s.time or ""))
            return f"{st} {best.date}" + (f" {best.time}" if best.time and st != "stale" else "")
    return "notes-only"


def _changed_block(key, c, base):
    """Changed-section block that keeps len(base + block) <= OUTPUT_BUDGET where possible.

    Sections cited by an origin tag in the printed notes come first, then the rest in order.
    Each gets its cleaned text capped to the remaining room (at least MIN_SECTION); once one
    cannot fit, the remainder is listed on an Omitted line.
    """
    heading = "## Changed since notes were written"
    notes_text = "\n\n".join(c.parts)
    ordered = [x for x in c.changed if x[0] in notes_text] + [x for x in c.changed if x[0] not in notes_text]
    wrap_overhead = len(_wrap_vendor_text("", ""))

    def build(room):
        out, omitted = [], []
        for i, (d, b) in enumerate(ordered):
            body = S.clean(b)
            head = ""   # the fence's source attribute names the section; no heading line outside it
            avail = room - 2 - len(head) - wrap_overhead   # 2 = joining blank line
            need = min(MIN_SECTION, len(body))
            if avail < need:
                omitted = [x[0] for x in ordered[i:]]
                break
            limit = min(CHANGED_CAP, avail)
            while True:
                entry = head + _wrap_vendor_text(d, S.cap(body, limit))
                if len(entry) + 2 <= room or limit <= need:
                    break
                limit = max(need, limit - (len(entry) + 2 - room))
            if len(entry) + 2 > room:
                omitted = [x[0] for x in ordered[i:]]
                break
            out.append(entry)
            room -= len(entry) + 2
        return out, omitted

    room = OUTPUT_BUDGET - len(base) - 2 - len(heading)
    entries, omitted = build(room)
    if omitted:
        entries, omitted = build(room - OMIT_RESERVE)
    parts = [heading] + entries
    if omitted:
        tail = f" — run guidance.py --refresh {key} for full text."
        names, more = list(omitted), 0
        while True:
            extra = f" and {more} more" if more else ""
            line = "Omitted (budget): " + ", ".join(names) + extra + tail
            if len(line) <= OMIT_RESERVE or len(names) <= 1:
                break
            names.pop()
            more += 1
        parts.append(line)
    return "\n\n".join(parts)


def installed_version():
    """This copy's version from plugin.json, or "unknown" (the claude.ai zip ships without it)."""
    try:
        return json.loads((PLUGIN / ".claude-plugin" / "plugin.json").read_text())["version"]
    except (OSError, ValueError, KeyError):
        return "unknown"


def _notes_date(key, ctx):
    path = ctx.notes_dir / f"{key}.md"
    return (N.load(path).meta.get("last_verified") if path.exists() else None) or "none"


def target_report(key, model, ctx):
    c = _collect(key, model, ctx)
    lines = [f"<!-- promptgremlin | target={key} | model={c.chosen or '-'} | "
             f"flagship={c.flagship or '-'} | {_state_summary(c.states)} | "
             f"version={installed_version()} | notes={_notes_date(key, ctx)}"
             f"{' | offline' if ctx.offline else ''} -->"]
    if c.flags:
        lines.append("FLAGS: " + "; ".join(c.flags))
    lines += c.parts
    if c.changed:
        lines.append(_changed_block(key, c, "\n\n".join(lines)))
    return "\n\n".join(lines), c.flags


def check_all(ctx):
    lines, total = [], 0
    for key in sorted(ctx.reg):
        if not (ctx.notes_dir / f"{key}.md").exists():
            lines.append(f"{key}: NO NOTES")
            total += 1
            continue
        try:
            c = _collect(key, None, ctx, expand_all=True)
        except Exception as e:  # one broken target must not hide the others
            lines.append(f"{key}: ERROR {type(e).__name__}: {e}")
            total += 1
            continue
        lines.append(f"{key}: " + ("; ".join(c.flags) if c.flags else "OK"))
        total += len(c.flags)
    return "\n".join(lines), total


def lineup_report(ctx):
    lines = []
    for key in sorted(ctx.reg):
        entry = ctx.reg[key]
        if not entry.get("lineup"):
            continue
        models, flagship, f, empty, _ = _lineup_full(entry, ctx)
        if f is not None and f.text is None:
            lines.append(f"{key}: (lineup unavailable: {f.error or 'not cached, and offline'})")
        else:
            note = f" [partial: {f.error}]" if f is not None and f.error else ""
            if empty:
                note += " (empty parse)"
            lines.append(f"{key}: flagship={flagship or '-'} | {', '.join(models) or '(no matches)'}{note}")
    return "\n".join(lines)


def _refuse_commit(reason):
    raise SystemExit(f"promptgremlin: --commit needs every source live; {reason}")


def _refresh_sources(entry, keep, ctx, commit):
    """Dump every watched section of every source page and fingerprint it.

    Returns (out lines, fingerprints, sources that weren't live, missing watched headings).
    """
    out, fps, not_live, missing_watched = [], {}, [], []
    for name, src in entry.get("sources", {}).items():
        for fp_key, url in _source_urls(name, src, keep):
            f = _get(url, src["format"], ctx)
            if f.text is None:
                out.append(f"## {fp_key}: UNAVAILABLE ({f.error or 'offline, no cache'})")
                if commit and not src.get("optional"):
                    not_live.append(fp_key)
                continue
            if commit and (f.error or f.state != "live") and not src.get("optional"):
                not_live.append(fp_key)
            found, missing, heads = S.watched(S.before(f.text, src.get("until")), src.get("watch", ["##"]))
            out.append(f"## {fp_key} ({url}, {len(f.text)} chars, {f.state} {f.date})")
            out.append("headings: " + (" | ".join(S.label(h) for h in heads) or "(none)"))
            if missing:
                out.append("MISSING watched headings: " + ", ".join(missing))
                missing_watched += [f"{fp_key}#{h}" for h in missing]
            out += [_wrap_vendor_text(f"{fp_key}#{S.label(t)}", S.clean(b)) for t, b in found.items()]
            fps[fp_key] = {"sections": {t: S.fingerprint(b) for t, b in found.items()},
                           "headings": heads}
    return out, fps, not_live, missing_watched


def _commit_refresh(key, entry, notes, path, fps, retired, ctx):
    """Store the new fingerprints, archive retired models' notes, stamp last_verified."""
    merged = {**entry.get("fingerprints", {}), **fps}
    entry["fingerprints"] = {k: v for k, v in merged.items()
                             if not any(k.endswith(":" + m) for m in retired)}
    R.save(ctx.reg, ctx.reg_path)
    notes, removed = N.remove_blocks(notes, retired)
    if removed:
        arch = ctx.notes_dir / "_archive" / f"{key}.md"
        arch.parent.mkdir(exist_ok=True)
        with arch.open("a", encoding="utf-8") as fh:
            for t, b in removed.items():
                fh.write(f"## {t} (retired {ctx.today.isoformat()})\n{b}\n\n")
    N.save(N.set_last_verified(notes, ctx.today.isoformat()), path)
    return f"COMMITTED {len(fps)} fingerprint set(s); last_verified={ctx.today.isoformat()}"


def refresh(key, ctx, commit=False):
    ctx = ctx._replace(force=True)  # notes and fingerprints must come from the live page, never a cached copy
    entry = ctx.reg[key]
    path = ctx.notes_dir / f"{key}.md"
    notes = N.load(path) if path.exists() else None
    note_ids = N.model_ids(notes) if notes else []
    models, flagship, lf, empty, complete = _lineup_full(entry, ctx)
    suspect = _suspect_parse(models, note_ids)
    matched = sum(1 for m in note_ids if m in models)

    if commit:
        if lf and lf.error:
            _refuse_commit(f"not live: {key} lineup")
        if ctx.offline:
            _refuse_commit(f"not live: {key} (offline)")
        if empty:
            _refuse_commit(f"empty lineup parse: {key}")
        if suspect:
            _refuse_commit(f"suspect parse: matched {matched} of {len(note_ids)} noted models")

    # A suspect parse retires nothing and keeps every noted model.
    if suspect:
        retired = []
    else:
        retired = [m for m in note_ids if models and complete and m not in models]
    keep = [m for m in note_ids if m not in retired] if notes else models
    out = [f"# refresh {key}", f"lineup: {', '.join(models) or '(none)'}",
           f"flagship: {flagship or '-'}", f"retired: {', '.join(retired) or '-'}"]
    if suspect:
        out.append(f"FETCH-FAIL {key} lineup (suspect parse: matched {matched} of {len(note_ids)} noted models)")
    if empty:
        out.append(f"FETCH-FAIL {key} lineup (empty parse)")

    src_out, fps, not_live, missing_watched = _refresh_sources(entry, keep, ctx, commit)
    out += src_out

    if commit:
        if notes is None:
            raise SystemExit(f"promptgremlin: write targets/{key}.md before --commit")
        if not_live:
            _refuse_commit(f"not live: {', '.join(not_live)}")
        if missing_watched:
            raise SystemExit(f"promptgremlin: --commit refused; watched headings missing: {', '.join(missing_watched)}; "
                             "update the watch list in sources.json (and the notes) first")
        out.append(_commit_refresh(key, entry, notes, path, fps, retired, ctx))
    return "\n\n".join(out)
