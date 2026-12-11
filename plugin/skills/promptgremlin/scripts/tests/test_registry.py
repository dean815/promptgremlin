from pglib import registry

REG = {"anthropic": {"kind": "family", "aliases": ["claude"]},
       "openai": {"kind": "family", "aliases": ["gpt", "chatgpt"]},
       "claude-code": {"kind": "tool", "uses": ["anthropic"]}}
IDS = {"anthropic": ["claude-opus-5-5"], "openai": ["gpt-6-astra"], "claude-code": []}


def test_resolve_key_and_alias():
    assert registry.resolve("Claude Code", REG, IDS) == ("claude-code", None)
    assert registry.resolve("ChatGPT", REG, IDS) == ("openai", None)


def test_resolve_model_name():
    assert registry.resolve("opus 5.5", REG, IDS) == ("anthropic", "claude-opus-5-5")


def test_resolve_unreleased_model_by_alias_prefix():
    assert registry.resolve("gpt-6.2", REG, IDS) == ("openai", "gpt-6-2")


def test_resolve_unknown_raises():
    try:
        registry.resolve("dall-e", REG, IDS)
    except KeyError:
        return
    raise AssertionError("expected KeyError")


def test_validate_reports_problems():
    errs = registry.validate({
        "x": {"kind": "family", "uses": ["nope"],
              "lineup": {"url": "u", "format": "md", "model_regex": "("},
              "sources": {"a": {"format": "pdf"}, "b": {"format": "md"}}},
        "y": {"kind": "gadget"}})
    text = "\n".join(errs)
    for needle in ("x: uses unknown target nope", "x: lineup regex", "x.a: bad format pdf",
                   "x.b: needs url or url_pattern", "y: kind", "y: no sources"):
        assert needle in text, needle


def test_validate_accepts_good_entry():
    assert registry.validate({"z": {"kind": "tool", "sources": {
        "a": {"url": "https://x/a.md", "format": "md"}}}}) == []


def test_validate_accepts_lineup_list_and_flags_bad_spec():
    good = {"url": "u", "format": "md", "model_regex": "x"}
    base = {"kind": "tool", "sources": {"a": {"url": "https://x/a.md", "format": "md"}}}
    assert registry.validate({"z": {**base, "lineup": [good, good]}}) == []
    errs = registry.validate({"z": {**base, "lineup": [good, {"url": "u", "format": "md",
                                                              "model_regex": "("}]}})
    assert any(e.startswith("z: lineup[1] regex") for e in errs)
    errs = registry.validate({"z": {**base, "lineup": [good, {"url": "u"}]}})
    assert "z: lineup[1] missing format" in errs


def test_validate_accepts_json_and_csv_formats():
    assert registry.validate({"z": {"kind": "tool", "sources": {
        "a": {"url": "https://x/models.json", "format": "json"},
        "b": {"url": "https://x/table.csv", "format": "csv"}}}}) == []


def test_validate_checks_offers_are_families():
    reg = {**REG, "cursor": {"kind": "tool", "offers": ["anthropic", "nope", "claude-code"],
                             "sources": {"a": {"url": "https://x/a.md", "format": "md"}}}}
    errs = registry.validate(reg)
    assert "cursor: offers unknown family nope" in errs
    assert "cursor: offers claude-code, which is not a family" in errs
    reg["cursor"]["offers"] = ["anthropic", "openai"]
    assert not [e for e in registry.validate(reg) if "offers" in e]


def test_validate_checks_a_tools_model_list_and_a_sources_cut_off():
    """A tool that runs only some of its family's models lists them, default first; a source
    may name the heading where the article ends."""
    src = {"a": {"url": "https://x/a", "format": "html", "until": "Related articles"}}
    reg = {"fam": {"kind": "family", "sources": {"a": {"url": "https://x/a.md", "format": "md"}}},
           "tool": {"kind": "tool", "uses": ["fam"], "models": ["m-1", "m-2"], "sources": src}}
    assert registry.validate(reg) == []
    reg["tool"]["models"] = []
    assert "tool: models must be a list of model ids" in registry.validate(reg)
    reg["tool"]["models"] = "m-1"
    assert "tool: models must be a list of model ids" in registry.validate(reg)
    reg["tool"] = {"kind": "tool", "models": ["m-1"], "sources": src}
    assert "tool: models needs uses (the family whose models it names)" in registry.validate(reg)
    reg["tool"] = {"kind": "tool", "sources": {"a": {**src["a"], "until": ""}}}
    assert "tool.a: until must be a heading title" in registry.validate(reg)
