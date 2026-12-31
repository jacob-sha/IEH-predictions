"""Offline prediction maintenance. Read only unless --write is explicit."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = "Prediction Archive Index.md"
ROLES = ("primary", "supporting", "related")
PLACEHOLDERS = {"C12-GOV", "C13-WAR", "C14-EDU"}
STAGES = {
    "before ASI": ("硅基智慧实现自治之前", "Before the Autonomy of Silicon-based Intelligence (ASI)"),
    "Pre-ASI": ("硅基智慧自治前期（Pre-ASI）", "Pre-ASI"),
}
RATINGS = {
    None: ("未评级", "Not rated"),
    "unverified": ("尚未验证", "Unverified"),
    "Early Signals Detected": ("已出现早期信号", "Early signals detected"),
    "Mechanism Partially Validated": ("部分机制已获验证", "Mechanism partially validated"),
}


def require(condition, label):
    if not condition:
        raise ValueError(label)


def read(path):
    return path.read_text(encoding="utf-8-sig")


def encode(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def body(text):
    first = re.search(r"(?m)^## (?:一、|I\. )", text)
    require(first, "Missing section I")
    return text[first.start():]


def body_hash(text):
    plain = re.sub(r'<a id="(?:a3-core|a3-evidence|a3-history)"></a>\n\n', '', body(text))
    return hashlib.sha256(plain.encode()).hexdigest()


def edition(r, lang, cfg, text):
    i = r["id"]
    j = int(lang == "en")
    v = r["languages"][lang]
    other = r["languages"][("en", "zh")[j]]["file"]
    require(body_hash(text) == v["body_sha256"], "Review body change first: " + v["file"])
    prefix = text[:text.index(body(text))]
    heading = re.search(r"(?m)^# .*(?:\n## .*)?", prefix)[0]
    title = heading.split("：", 1)[1] if not j else heading.split(": ", 1)[1]
    title = title.replace("\n## ", " " if j else "")
    require(heading.startswith("# " + i) and title == v["title"], "Title mismatch " + i)
    anchors = "\n".join(re.findall(r'<a id="[^"]+"></a>', prefix))
    def tr(zh, en):
        return (zh, en)[j]
    name = cfg["author"]
    page = cfg["theory_url"][lang]
    version = r["version"]
    stage = STAGES[r["stage"]][j] if r["stage"] else None
    display = r["display"]
    window = r["window"]
    if r["window_type"] == "stage":
        require(not window and stage, i + " stage")
        window = stage
    elif window and window.rstrip().endswith("→"):
        window = window.rstrip()[:-1].strip() + tr(" 起，未设截止日", ", no fixed deadline")
        if j:
            window = "From " + window
    else:
        window = window.replace(" → ", " – ") if window else display["window_text"][j]
    status = {"Active": ("持续追踪", "Active"), "Archived": ("已归档", "Archived")}[r["status"]][j]
    rating = r.get("rating_text", RATINGS.get(r["evidence"]))
    require(rating and len(rating) == 2, "Missing bilingual rating " + i)
    parts = [heading, anchors,
             f"[{name}]({cfg['orcid']}) · [{cfg['theory'][lang]}]({page})",
             tr("预测档案 ", "Prediction record ") + version + " · " + status + " · " + rating[j],
             "**" + display["window_label"][j] + "**　" + window,
             display["notice"][j],
             tr("**关键词**　", "**Keywords**　") + tr("、", ", ").join(t[lang] for t in r["keywords"]),
             tr(f"[English](./{other}) · [核心预测](#a3-core) · [证据](#a3-evidence) · [修订记录](#a3-history)",
                f"[中文](./{other}) · [Predictions](#a3-core) · [Evidence](#a3-evidence) · [History](#a3-history)"),
             "<details>\n<summary>" + tr("档案详情与引用", "Record details and citation") + "</summary>",
             tr("首次建档 ", "Created ") + r["created"] + tr(" · 修订 ", " · Revised ") + r["updated"],
             tr("研究领域 · ", "Research area · ") + r["topic"][j]]
    if stage and r["window_type"] != "stage":
        parts.append(tr("适用时期 · ", "Scope · ") + stage)
    parts.extend(v.get("scope_details", []))
    for role, label in zip(ROLES, ("主要推论", "支持推论", "相关推论")):
        links = []
        for code in r["roles"][role]:
            links.append(code + tr("（占位）", " (placeholder)") if code in PLACEHOLDERS
                         else f"[{code}]({page}#{code.lower()})")
        if links:
            parts.append(tr(label, role.capitalize()) + " · " + ", ".join(links))
    parts.extend(v.get("provenance_notes", []))
    record_title = i + tr("：", ": ") + v["title"]
    archive = cfg["archive"]
    stamp = r["updated"]
    source = v["url"]
    sha = re.search(r"/blob/([0-9a-f]{40})/", source or "")
    require(source is None or (sha and source.startswith("https://github.com/jacob-sha/IEH-predictions/blob/")), i + " fixed source")
    reference = (f"[{tr('原文固定链接', 'Permanent source')} · {sha[1][:7]}]({source})."
                 if sha else tr("固定版本待核。", "Fixed version pending."))
    parts.extend([
        tr(f"本预测依据 {name} 提出的信息存在性假说（IEH）推演。",
           f"This prediction follows from the Information Existence Hypothesis (IEH), proposed by {name}."),
        tr("**推荐引用**", "**Suggested citation**"),
        f"{name}. {record_title}. *{archive}*, {version}, {stamp}. " + reference,
        tr("[预测目录](./README.md)", "[Index](./README.md)") +
        f" · [Glossary]({page.rsplit('/', 1)[0]}/glossary/GLOSSARY_{lang.upper()}.md) · "
        f"[ORCID]({cfg['orcid']}) · [JSON](./metadata/{i}.json)", "</details>"])
    citation = dict(id=i + "-" + lang, type="article", author=[dict(family="Sha", given="Jacob")],
                    title=record_title, language=lang, URL=source, version=version,
                    **{"container-title":archive, "note":f"Revision {stamp}. ORCID {cfg['orcid']}"})
    if cfg.get("status") == "published":
        # The DOI identifies the archive, not an individual prediction.
        citation["note"] += f". Archive DOI: {cfg['doi']} (v{cfg['archive_version']})"
    if source is None:
        citation.pop('URL')
    article = body(text)
    for token, pattern in (("core", "三、|III\\. "), ("evidence", "七、|VII\\. "), ("history", "十、|X\\. ")):
        anchor = f'<a id="a3-{token}"></a>'
        if anchor not in article:
            article = re.sub("(?m)^(?=## (" + pattern + "))", anchor + "\n\n", article)
        require(article.count(anchor) == 1, i + " missing or duplicate " + token)
    return "\n\n".join(filter(None, parts)) + "\n\n" + article, citation


def replace_rows(text, pattern, rows):
    block = re.compile("(?m)(?:" + pattern + r"[^\n]*\n)+")
    require(len(list(block.finditer(text))) == 1, "Check index table " + pattern)
    return block.sub(lambda _: "\n".join(rows) + "\n", text)


def index(text, records):
    titles, mappings, terms = [], [], []
    roles = {}
    for r in records:
        key = r["id"]
        anchor = key.lower()
        link = f"[{key}](#{anchor})"
        names = [f"[{r['languages'][l]['title']}](./{r['languages'][l]['file']})" for l in ("zh", "en")]
        state = r["version"] + " · " + r["status"]
        if r["evidence"] == "unverified":
            state += " / unverified · " + r["editorial"].lower()
        elif r["evidence"]:
            state += " — " + r["evidence"]
        titles.append(f'| <a id="{anchor}"></a>{key} | ' + ' | '.join(names + [r["window"] or "—", state]) + " |")
        cols = []
        for role in ROLES:
            codes = r["roles"][role]
            for code in codes:
                roles.setdefault((code,role), []).append(link)
            cols.append(", ".join(c + (" (Placeholder)" if c in PLACEHOLDERS else "") for c in codes) or "—")
        mappings.append("| " + link + " | " + " | ".join(cols) + " |")
        labels = (r.get("index_labels") or "").split("; ")
        for v in r["languages"].values():
            for alias in v["aliases"]:
                if "Title: " + alias not in labels:
                    labels.append("Title: " + alias)
        terms.append(f"| {link} | " + "; ".join(filter(None,labels)) + " |")
    start, stop = "<!-- PA:topics -->", "<!-- PA:topics-end -->"
    require(text.count(start) == text.count(stop) == 1, "Keyword markers")
    topics = []
    for record in records:
        key = record["id"]
        line = f"**[{key}](#{key.lower()})**　"
        line += "、".join(w["zh"] for w in record["keywords"]) + "<br>\n"
        topics.append(line + ", ".join(w["en"] for w in record["keywords"]))
    text = text.split(start)[0] + start + "\n\n" + "\n\n".join(topics) + "\n\n" + stop + text.split(stop)[1]
    text = replace_rows(text, r'^\| <a id="pa-', titles)
    reviews = []
    for record in records:
        key = record["id"]
        for item in record["review"]:
            require(item["record"].startswith("- " + key + " · "), "Invalid review " + key)
            reviews.append(item["record"].replace("- " + key, "- [" + key + "](#" + key.lower() + ")", 1))
    text = replace_rows(text, r"^- \[PA-\d+\]", reviews)
    left, right = text.split("## Search terms /",1)
    left = replace_rows(left, r"^\| \[PA-\d+\]", mappings)
    right = replace_rows(right, r"^\| \[PA-\d+\]", terms)
    def reverse(match):
        code = match[1]
        return "| " + code + " | " + match[2] + " | " + " | ".join(
            ", ".join(roles.pop((code,role), [])) or "—" for role in ROLES) + " |"
    left = re.sub(r"(?m)^\| (C\d+-[A-Z-]+) \| ([^|]+) \| .*", reverse, left)
    require(not roles, "Missing corollary in reverse table: " + str(list(roles)))
    return left + "## Search terms /" + right


def progress(text, records, articles):
    marker = '<a id="progress"></a>'
    require(text.count(marker)==1,"Missing progress index")
    head, body = text.split(marker)
    blocks = re.split(r'(?m)^<a id="progress-(pa-\d+)"></a>$',body)
    require(blocks[1::2]==[r["id"].lower() for r in records],"Check progress IDs and order")
    out = head+marker+blocks[0]
    for r,block in zip(records,blocks[2::2]):
        key = r["id"]
        pair = re.fullmatch(r'\n### [^\n]+(?:\n[^\n]+)?\n\n\*\*原始预测\*\* ([^\n]+)\n\n\*\*Original\*\* ([^\n]+)\n+',block)
        require(pair and re.search("[一-龥]",pair[1]) and re.search("[a-zA-Z]",pair[2])
                and not re.search("[一-龥]",pair[2]),"Review bilingual progress "+key)
        targets = [f"[{label}](./{r['languages'][lang]['file']}#a3-evidence)" for lang,label in (("zh","中文"),("en","English"))]
        timing = r["window"] or r["stage"] or "—"
        if r.get("original_window") and r["original_window"] != timing:
            timing = "原始 / Original "+r["original_window"]+" · 总体 / Overall "+timing
        code = re.search(r" · (AC|A|C|—)\n",block)
        require(code,"Missing review class "+key)
        matrix = "https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/IEH_EVIDENCE_MATRIX_"
        refs = " / ".join(f"[{label}]({matrix}{lang}.md#review-{key.lower()})" for label,lang in (("分类","ZH"),("Scope","EN")))
        if timing.endswith("→"):
            timing += " 开放 / open"
        channels=[]
        for lang in ("zh","en"):
            doc=articles[r["languages"][lang]["file"]]
            tail=doc.split('<a id="a3-evidence"></a>')[-1]
            section=re.split(r"(?m)^## ",tail)
            require(len(section)>=3 and section[1].startswith(("七、","VII. ","7. ")),key+" evidence section")
            notes=set(re.findall(r"evidence-notes/(\d{3})-[^)\s]+\.md",doc))
            urls=set(re.findall(r"\]\((https?://(?!github\.com/jacob-sha/)[^\s)]+)",section[1]))
            channels.append((notes,urls))
        require(channels[0]==channels[1],"Review paired source channels "+key)
        state = r["evidence"] or r["status"]
        out += (f'<a id="progress-{key.lower()}"></a>\n### [{key}](#{key.lower()}) · {code[1]}\n{r["updated"]} · {state} · {timing} · '
                + " / ".join(targets) + f' · {refs} · 笔记 / Notes {len(notes)} · 外链 / URLs {len(urls)}\n\n**原始预测** {pair[1]}\n\n**Original** {pair[2]}\n\n')
    return out.rstrip()+"\n"


def outputs(root):
    cfg = json.loads(read(root/"identity.json"))
    require(cfg["author"] == "Jacob Sha" and cfg["orcid"] == "https://orcid.org/0009-0002-0142-2048", "Identity drift")
    out, seen, records, citations = {}, {}, [], []
    for path in sorted((root/"metadata").glob("PA-*.json")):
        r = json.loads(read(path))
        i = path.stem
        require(r["id"] == i and re.fullmatch("PA-[0-9]{2,}", i), i)
        require(set(r["languages"]) == {"zh","en"}, "Incomplete pair " + i)
        words = r["keywords"]
        require(isinstance(words, list) and 4 <= len(words) <= 6, "Keyword count " + i)
        for pair in [*words, r["reader_question"]]:
            require(isinstance(pair, dict) and set(pair) == {"zh", "en"}, "Incomplete discovery pair " + i)
            for language, value in pair.items():
                require(isinstance(value, str) and value == value.strip() and
                        not re.search(r"[\r\n|<>\[\]*`]", value) and
                        re.search(r"[一-龥]" if language == "zh" else r"[a-zA-Z]", value)
                        and (language != "en" or not re.search(r"[一-龥]", value)), "Invalid discovery text " + i)
        for lang in ("zh", "en"):
            require(len({w[lang].casefold() for w in words}) == len(words), "Duplicate keyword " + i)
        records.append(r)
        for lang, suffix in (("zh","CN"),("en","EN")):
            v = r["languages"][lang]
            f = v["file"]
            require(re.fullmatch(i + r"-[\w.-]+-" + suffix + r"\.md",f), f)
            require(not (root/f).is_symlink(), f)
            for alias in [f, v["title"], *v["aliases"]]:
                require(seen.setdefault(alias.casefold(), i) == i, "Name conflict " + alias)
            article, citation = edition(r, lang, cfg, read(root/f))
            citations.append(citation)
            out[f] = article
    for r in records:
        for group in r.get("relations", {}).values():
            for item in group:
                if re.fullmatch(r"PA-\d+", item):
                    require(item != r["id"] and (root/"metadata"/(item+".json")).is_file(), item)
    require(records and set(out) == {q.name for q in root.glob("PA-*.md")}, "Incomplete archive")
    out[INDEX] = progress(index(read(root/INDEX), records), records, out)
    mobile = []
    for r in records:
        zh, en = (r["languages"][lang] for lang in ("zh", "en"))
        anchor = r["id"].lower()
        question = r["reader_question"]
        mobile.append(f"**[{r['id']}](./Prediction%20Archive%20Index.md#{anchor})** · {r['version']}<br>\n"
                      f"{question['zh']}<br>\n{question['en']}<br>\n"
                      f"[{zh['title']}](./{zh['file']})<br>\n[{en['title']}](./{en['file']})")
    begin, end = "<!-- PA:list -->", "<!-- PA:end -->"
    source = read(root/"README.md")
    require(source.count(begin) == source.count(end) == 1, "Directory markers")
    out["README.md"] = (source.split(begin)[0] + begin + "\n\n" + "\n\n".join(mobile) +
                        "\n\n" + end + source.split(end)[1])
    out["citations.csl.json"] = encode(citations)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate reviewed headers, tables and CSL")
    parser.add_argument("--digests", action="store_true", help="Print normalized hashes for manual review")
    args = parser.parse_args()
    if args.digests:
        for path in sorted(ROOT.glob("PA-*.md")):
            print(body_hash(read(path)), path.name)
        return
    files = outputs(ROOT)
    stale = [q for q,s in files.items() if not (ROOT/q).exists() or read(ROOT/q)!=s]
    for q in stale:
        require(not (ROOT/q).is_symlink(), q)
        if args.write:
            (ROOT/q).write_text(files[q], encoding="utf8", newline="\n")
    if stale and not args.write:
        raise SystemExit("Review stale files: " + ", ".join(stale))
    print("Validated",len(files)-3,"editions. Updated",len(stale))


if __name__ == "__main__":
    main()
