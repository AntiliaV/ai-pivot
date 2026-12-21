#!/usr/bin/env python3
"""Reading a pacing proposal for the site: the mechanical steps around the model's runs.

The model's prompt is in "Prompts.md". This script does what needs no judgement:

  python3 proposals.py new-run "MIRI agreement" TEXTDIR "MIRI agreement.pdf"
        make Runs/<today> — MIRI agreement (prompt version N)/ with the prompt as given, and write the source
        files as text with page markers into TEXTDIR (any folder outside the project)
  python3 proposals.py check-quotes RUN.json
        confirm every passage of one run is in its source file, word for word
  python3 proposals.py combine "Runs/<today> — MIRI agreement (prompt version N)"
        check every run's passages, put the runs side by side, and, for a proposal already on
        the site, set them against what the site says; writes combined.json and
        "Combined (to check).md" for the one human check

  python3 proposals.py record "Runs/<today> — MIRI agreement (prompt version N)"
        print the rows of the proposal's block in "Website text.md" that the runs settle

It classifies nothing and changes nothing on the site. Needs Python 3 and pdftotext.
"""
import datetime, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUTS = HERE.parent.parent / "0. Inputs"
WEBSITE_TEXT = HERE.parent / "Website text.md"
MODEL = "claude-opus-5-5"
RUNS = 3
MARKER = "===== page %d of %s ====="
CLASSES = [("physical_compute", "How it handles physical compute"),
           ("software_progress", "How it handles software progress"),
           ("who_it_binds", "Who it binds")]


def table_after(text, header_start):
    """The rows of the Markdown table whose header line starts with header_start."""
    lines = text.splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith(header_start))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows


def record_blocks(text):
    """The proposal blocks of Website text.md ("## Proposal records"): name -> the lines of its block."""
    start = text.index("## Proposal records")
    end = text.find("\n## ", start + 5)
    blocks = {}
    for part in re.split(r"(?m)^### ", text[start:end if end != -1 else len(text)])[1:]:
        name, _, body = part.partition("\n")
        blocks[name.strip()] = body
    return blocks


def site():
    """What the site already says: the pacing rules, and each proposal's record."""
    text = WEBSITE_TEXT.read_text(encoding="utf-8")
    rules = table_after(text, "| Rule | What it means |")
    filters, named, main, also = {}, {}, {}, {}
    for name, body in record_blocks(text).items():
        fields = dict((r[0], r[1]) for r in table_after(body, "| Field | Value |"))
        filters[name] = {key: fields[label] for key, label in CLASSES}
        for store, label in ((main, "Main limits"), (also, "Also contains")):
            store[name] = [x.strip() for x in fields[label].split(";") if x.strip() not in ("", "\u2014")]
        named[name] = [" \u2192 ".join(c for c in r if c) for r in table_after(body, "| Pacing rule it would impose | Verification it names |")]
    return {"rules": [{"name": r[0], "meaning": r[1], "proposals": [n for n in main if r[0] in main[n]], "also": [n for n in also if r[0] in also[n]]} for r in rules],
            "filters": filters, "named": named}


def record(folder):
    """Print, for a combined run, the rows of the proposal's block in Website text.md that the
    runs settle: the three filter values and the pacing rules. Changes nothing."""
    c = json.loads((Path(folder) / "combined.json").read_text(encoding="utf-8"))
    print("### %s\n\n(description: to write)\n\n| Field | Value |\n|----|----|" % c["proposal"])
    for key, label in CLASSES:
        values = c["classifications"][key]
        print("| %s | %s |" % (label, values[0] if len(set(values)) == 1 else "? (the runs differ: %s)" % "; ".join(values)))
    for label, key in (("Main limits", "main"), ("Also contains", "also")):
        print("| %s | %s |" % (label, "; ".join(c["proposed"][key]) or "\u2014"))
    print("\nNot settled by the runs, to fill by hand: the description, Core / Partial / Option for each\n"
          "verification mechanism, the four strategic fields, the two chart positions, and the table of\n"
          "what the proposal requires and the verification it names.")


def find_source(name):
    found = [p for p in INPUTS.rglob("*") if p.name == name]
    if not found:
        sys.exit("No file named %s under %s" % (name, INPUTS))
    return found[0]


def pages(name):
    """The text of each page of a PDF source, in order."""
    out = subprocess.run(["pdftotext", str(find_source(name)), "-"], capture_output=True, text=True).stdout
    return out.split("\f")


def squash(text):
    """Text as compared: quotes and dashes made plain, line-end hyphens joined, spaces dropped, lower case."""
    text = text.replace("\u00ad", "").replace("\ufb01", "fi").replace("\ufb02", "fl")
    text = re.sub(r"[\u2018\u2019\u201c\u201d\"'`*_]", "", text)
    text = re.sub(r"[\u2010-\u2015-]\s*\n\s*", "", text)
    text = re.sub(r"[\u2010-\u2015]", "-", text)
    return re.sub(r"\s+", "", text).lower()


def new_run(proposal, text_dir, files):
    full = (HERE / "Prompts.md").read_text(encoding="utf-8")
    version = int(re.search(r"version (\d+)", full.splitlines()[0]).group(1))
    # The folder's name: no colon, which Finder cannot show; the prompt version, so that a rerun gets its own folder.
    folder = HERE / "Runs" / ("%s \u2014 %s (prompt version %d)" % (datetime.date.today().isoformat(), proposal.replace(":", ""), version))
    if folder.exists():
        sys.exit("%s already exists; a run is never overwritten." % folder)
    (folder / "runs").mkdir(parents=True)
    text_dir = Path(text_dir).resolve()
    text_dir.mkdir(parents=True, exist_ok=True)
    listed, words = [], 0
    for name in files:
        body = "\n".join((MARKER % (i + 1, name)) + "\n" + page for i, page in enumerate(pages(name)) if page.strip())
        target = text_dir / (name + ".txt")
        target.write_text(body, encoding="utf-8")
        words += len(body.split())
        listed.append("- %s (the file is named \"%s\" in your answer)" % (target, name))
    prompt = (HERE / "Prompts.md").read_text(encoding="utf-8")
    prompt = prompt[prompt.index("You are one of several readers"):]
    rules = "\n".join("- %s: %s" % (r["name"], r["meaning"]) for r in site()["rules"])
    for key, value in [("{proposal name}", proposal), ("{the source files}", "\n".join(listed)),
                       ("{the pacing rules, each with its meaning}", rules)]:
        prompt = prompt.replace(key, value)
    (folder / "Prompt as given.md").write_text(prompt, encoding="utf-8")
    (folder / "Prompts as used.md").write_text((HERE / "Prompts.md").read_text(encoding="utf-8"), encoding="utf-8")
    (folder / "run.json").write_text(json.dumps({"proposal": proposal, "files": files, "model": MODEL, "runs": RUNS, "prompt_version": version,
                                                 "date": datetime.date.today().isoformat()}, indent=2, ensure_ascii=False), encoding="utf-8")
    print("Made %s (%s words of source).\nNext: give \"Prompt as given.md\" to %d separate runs of %s, save each answer as runs/run-N.json, then run combine." % (folder, words, RUNS, MODEL))


MODAL = re.compile(r"\b(could|might|may|possibly|perhaps|one possible|for example)\b", re.I)


def weight(o):
    """Main, secondary or option, worked out from the three answers (or read as given by an earlier prompt version)."""
    if o.get("weight"):
        return o["weight"]
    if o.get("status") == "option":
        return "option"
    return "main" if (o.get("status"), o.get("phase"), o.get("coverage")) == ("adopted", "start", "all") else "secondary"


def passages(run):
    """Every passage of a run, with a label saying where it sits."""
    for o in run.get("obligations", []):
        for q in o.get("quotes", []):
            yield o["id"], q
        for q in o.get("verification_quotes", []):
            yield o["id"] + " (verification)", q
        if (o.get("status_quote") or {}).get("quote"):
            yield o["id"] + " (status)", o["status_quote"]
    for key, c in run.get("classifications", {}).items():
        yield key, c


def check_quotes(run, quiet=False):
    """Returns (found, total, [labels of passages not found])."""
    cache, missing, total = {}, [], 0
    for label, q in passages(run):
        total += 1
        name = q.get("file", "")
        if name not in cache:
            cache[name] = [squash(p) for p in pages(name)]
        text = squash(q.get("quote", ""))
        page = q.get("page")
        on_page = isinstance(page, int) and 1 <= page <= len(cache[name]) and text in cache[name][page - 1]
        whole = "".join(cache[name])
        anywhere = text and text in whole
        if text and not anywhere:
            # A passage that runs across a page break: its two parts are both there, close together.
            for k in range(30, len(text) - 30):
                at = whole.find(text[:k])
                if at != -1 and text[k:] in whole[at + k:at + k + 4000]:
                    anywhere = True
                    q["page_note"] = "found in two parts, on either side of a page break"
                    break
        if not anywhere:
            missing.append("%s: not in %s: %s..." % (label, name, q.get("quote", "")[:70]))
        elif not on_page and "page_note" not in q:
            q["page_note"] = "found in the file, across a page break or on another page than given"
    if not quiet:
        for m in missing:
            print("NOT FOUND " + m)
        print("%d of %d passages found word for word." % (total - len(missing), total))
    return total - len(missing), total, missing


def combine(folder):
    folder = Path(folder)
    meta = json.loads((folder / "run.json").read_text(encoding="utf-8"))
    files = sorted((folder / "runs").glob("run-*.json"))
    if not files:
        sys.exit("No runs in %s" % (folder / "runs"))
    runs = [json.loads(f.read_text(encoding="utf-8")) for f in files]
    checks = [check_quotes(r, quiet=True) for r in runs]
    s = site()
    rule_names = [r["name"] for r in s["rules"]]
    n = len(runs)

    # Which pacing rules each run found, and through which obligations.
    by_rule = {name: [[] for _ in runs] for name in rule_names}
    options = {name: [[] for _ in runs] for name in rule_names}
    modal = []
    also = {name: [[] for _ in runs] for name in rule_names}
    unknown = []
    for i, r in enumerate(runs):
        for o in r["obligations"]:
            rule = o.get("site_rule", "none")
            if rule in by_rule and weight(o) == "option":
                options[rule][i].append(o)
            elif rule in by_rule:
                by_rule[rule][i].append(o)
                if o.get("status") == "adopted" and any(MODAL.search(q.get("quote", "")) for q in o.get("quotes", [])):
                    modal.append("%s, %s (%s): marked as adopted, and a passage has a word such as \"could\" or \"may\"" % (files[i].name, o["id"], rule))
            elif rule.lower() != "none":
                unknown.append("%s, %s: \"%s\" is not one of the site's pacing rules" % (files[i].name, o["id"], rule))
            if o.get("also_fits") in also:
                also[o["also_fits"]][i].append(o)
    found = {name: sum(1 for per_run in by_rule[name] if per_run) for name in rule_names}
    main = {name: sum(1 for per_run in by_rule[name] if any(weight(o) == "main" for o in per_run)) for name in rule_names}
    # The same count if the phase were not asked: adopted and applying to all, from the start or later.
    main_any_phase = {name: sum(1 for per_run in by_rule[name] if any(o.get("weight") == "main" or (o.get("status"), o.get("coverage")) == ("adopted", "all") for o in per_run)) for name in rule_names}
    option_in = {name: sum(1 for per_run in options[name] if per_run) for name in rule_names}
    # What the site would list: a pacing rule every run found; a main limit when every run marks it so.
    proposed = {"main": [x for x in rule_names if found[x] == n and main[x] == n],
                "also": [x for x in rule_names if found[x] == n and main[x] < n]}
    classes = {key: [r["classifications"][key]["value"] for r in runs] for key, _ in CLASSES}

    on_site = meta["proposal"] in s["filters"]
    site_rules = [r["name"] for r in s["rules"] if meta["proposal"] in r["proposals"]]
    site_also = [r["name"] for r in s["rules"] if meta["proposal"] in r["also"]]
    flags = []
    for i, (ok, total, missing) in enumerate(checks):
        flags += ["%s: passage not found. %s" % (files[i].name, m) for m in missing]
    flags += unknown + modal
    flags += ["%s: raised as an option in %d of %d runs, and found as a rule in %d" % (name, option_in[name], n, found[name]) for name in rule_names if option_in[name]]
    flags += ["%s: found by %d of %d runs" % (name, found[name], n) for name in rule_names if 0 < found[name] < n]
    flags += ["%s: found by every run, marked as a main limit by %d of %d" % (name, main[name], n) for name in rule_names if found[name] == n and 0 < main[name] < n]
    flags += ["%s: the runs differ (%s)" % (label, "; ".join(classes[key])) for key, label in CLASSES if len(set(classes[key])) > 1]
    if on_site:
        flags += ["%s: found by %d of %d runs, not on the site for this proposal" % (name, found[name], n) for name in rule_names if found[name] and name not in site_rules + site_also]
        flags += ["%s: on the site for this proposal, found by no run" % name for name in rule_names if not found[name] and name in site_rules + site_also]
        flags += ["%s: the site says \"%s\", %d of %d runs say otherwise" % (label, s["filters"][meta["proposal"]][key], sum(1 for v in classes[key] if v != s["filters"][meta["proposal"]][key]), n)
                  for key, label in CLASSES if any(v != s["filters"][meta["proposal"]][key] for v in classes[key])]

    out = {"proposal": meta["proposal"], "model": meta["model"], "runs": n,
           "passages": [{"run": files[i].name, "found": c[0], "total": c[1]} for i, c in enumerate(checks)],
           "rules": {name: found[name] for name in rule_names}, "main": main, "main_any_phase": main_any_phase, "option": option_in, "proposed": proposed, "text_kind": [r.get("text_kind") for r in runs], "classifications": classes,
           "on_site": on_site, "site_rules": site_rules if on_site else None, "site_also": site_also if on_site else None,
           "site_classifications": s["filters"].get(meta["proposal"]), "flags": flags}
    (folder / "combined.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")

    def line(o):
        q = o["quotes"][0] if o.get("quotes") else {}
        answers = ", ".join(x for x in (o.get("status"), o.get("phase"), o.get("coverage")) if x)
        return "%s. [%s%s] %s (p. %s)" % (o["id"], weight(o), (": " + answers) if answers else "", o["text"], q.get("page", "?"))

    md = ["# %s: the runs side by side, for the one human check" % meta["proposal"], "",
          "*Made by `proposals.py combine` from %d runs of %s. Nothing here is on the site until a person has checked it.*" % (n, meta["model"]), "",
          "## Passages", ""]
    md += ["- %s: %d of %d passages found word for word in the source." % (files[i].name, c[0], c[1]) for i, c in enumerate(checks)]
    if any(r.get("text_kind") for r in runs):
        md += ["", "Kind of text, as each run gave it: " + "; ".join(str(r.get("text_kind")) for r in runs) + "."]
    md += ["", "## To look at first", ""] + (["- " + f for f in flags] if flags else ["Nothing is flagged: every passage was found, and the runs agree on the pacing rules and the three classifications."])
    md += ["", "## The site's pacing rules", "", "| Pacing rule | Found by | Main limit in | " + ("On the site for this proposal |" if on_site else ""), "|----|----|----|" + ("----|" if on_site else "")]
    for name in rule_names:
        md.append("| %s | %d of %d runs | %d of %d runs | %s" % (name, found[name], n, main[name], n, ("main limit |" if name in site_rules else "also contains |" if name in site_also else "no |") if on_site else ""))
    for name in rule_names:
        if not found[name] and not any(also[name]) and not option_in[name]:
            continue
        md += ["", "### " + name, ""]
        for i in range(n):
            for o in by_rule[name][i]:
                md.append("- %s: %s%s" % (files[i].stem, line(o), (" Also fits: %s." % o["also_fits"]) if o.get("also_fits") else ""))
            for o in options[name][i]:
                md.append("- %s: %s Raised as an option, so not counted." % (files[i].stem, line(o)))
            for o in also[name][i]:
                md.append("- %s: %s Filed under %s, with this rule as the second fit." % (files[i].stem, line(o), o.get("site_rule")))
    md += ["", "## Obligations filed under no pacing rule", ""]
    for i, r in enumerate(runs):
        for o in r["obligations"]:
            if o.get("site_rule", "none") not in by_rule:
                md.append("- %s: %s %s%s" % (files[i].stem, line(o), o.get("why", ""), (" Suggested rule: %s." % o["suggested_rule"]) if o.get("suggested_rule") else ""))
    md += ["", "## The verification the proposal names", ""]
    for i, r in enumerate(runs):
        md += ["### " + files[i].stem, ""]
        md += ["- %s \u2192 %s" % (o["text"], "?" if o.get("verification_named", "").lower().startswith("none") else o["verification_named"]) for o in r["obligations"]]
        md.append("")
    if on_site:
        md += ["### On the site", ""] + ["- " + x for x in s["named"].get(meta["proposal"], [])] + [""]
    md += ["## The three classifications", "", "| | " + " | ".join(f.stem for f in files) + (" | On the site |" if on_site else " |"),
           "|----|" + "----|" * n + ("----|" if on_site else "")]
    for key, label in CLASSES:
        md.append("| %s | %s | %s" % (label, " | ".join(classes[key]), (s["filters"][meta["proposal"]][key] + " |") if on_site else ""))
    (folder / "Combined (to check).md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("Wrote combined.json and \"Combined (to check).md\" in %s" % folder)
    print("\n".join(md[md.index("## To look at first"):md.index("## The site's pacing rules") + 3 + len(rule_names)]))


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 4 and a[0] == "new-run":
        new_run(a[1], a[2], a[3:])
    elif len(a) == 2 and a[0] == "check-quotes":
        check_quotes(json.loads(Path(a[1]).read_text(encoding="utf-8")))
    elif len(a) == 2 and a[0] == "record":
        record(a[1])
    elif len(a) == 2 and a[0] == "combine":
        combine(a[1])
    else:
        sys.exit(__doc__)
