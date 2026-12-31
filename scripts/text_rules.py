"""Matching rules used for titles, abstracts, cited titles and author keywords.

Standard library only. The rules are the ones that produced the published counts. They are lexical:
they match wording and do not judge meaning.
"""
import collections
import re
import unicodedata

I = re.I


def fold(text):
    """Unicode NFKC, common hyphen and quote variants, single spaces, case folding."""
    text = unicodedata.normalize("NFKC", text or "")
    text = re.sub("[\u2010-\u2015\u2212\u00ad]", "-", text)
    text = re.sub("[\u2018\u2019`\u00b4]", "'", text)
    return re.sub(r"\s+", " ", text).strip().casefold()


# ---------------------------------------------------------------- titles and abstracts
TITLE_ABSTRACT = {
    "personalisation": r"\bpersonali[sz](?:e|es|ed|ing|ation|ations)\b",
    "personalisation_expanded": (
        r"\bpersonali[sz](?:e|es|ed|ing|ation|ations)\b|\badaptive(?:ly)?\b|\btailor(?:s|ed|ing)?\b"
        r"|\bindividuali[sz](?:e|es|ed|ing|ation|ations)\b"
    ),
    "self_regulation": r"self[\s-]*regulat\w*|\bsrl\b",
    "language_learning_strategy": r"\blanguage[\s-]+learning[\s-]+strateg(?:y|ies)\b",
    "sill": r"\bsill\b|\bstrategy inventory for language learning\b",
}


def title_abstract_flags(title, abstract):
    t, a = fold(title), fold(abstract)
    out = {}
    for name, pattern in TITLE_ABSTRACT.items():
        out["title_" + name] = int(bool(re.search(pattern, t)))
        out["title_or_abstract_" + name] = int(bool(re.search(pattern, t) or re.search(pattern, a)))
    return out


# ---------------------------------------------------------------- cited titles
def _norm(s):
    s = re.sub("[\u2010-\u2015\u2212\u00ad]", "-", s)
    s = re.sub("[\u2018\u2019`\u00b4]", "'", s)
    return re.sub(r"\s+", " ", s).strip()


AUTHOR = re.compile(r"^(?:[^\W\d_][\w'\-\. ]*\s)?(?:[^\W\d_]{1,2}\.[\s\-]*)+(?:,?\s*(?:Jr|Sr|II|III)\.?)?$")
NUMERIC = re.compile(r"^(\d[\d\s\-/().A-Za-z]{0,14}|pp?\. ?.*|\(?(1[5-9]|20)\d\d\)?.*|[A-Z]{0,3}\d+\w*|\(\d+.*)$")
CONTAINER = re.compile(r"^in\b|handbook|encyclopedia|proceedings|^journal|metacognition and learning|metacognition learning", I)

SELF_REGULATION = r"self[\s-]*regulat|\bsrl\b"
NARROW = r"language[\s-]+learning[\s-]+strateg"
SKILL = r"learn|language|efl|esl|l2|reading|writing|listening|speaking|communication|vocabulary"
OMIT = SELF_REGULATION + r"|emotion|teacher|teaching|marketing|interpret|politeness|feedback strateg|coping|version 1|nlp"


def cited_titles(references):
    """Likely titles in a Scopus 'References' field (entries separated by semicolons)."""
    titles = []
    for entry in (references or "").split(";"):
        entry = _norm(entry)
        if not re.search(r"\w", entry):
            continue
        chunks = [x.strip() for x in entry.split(",")]
        i = 0
        while i < len(chunks) - 1 and AUTHOR.match(chunks[i]):
            i += 1
        rest = [x for x in chunks[i:] if x]
        text = [x for x in rest if not NUMERIC.match(x)]
        located = any(re.match(r"^(\d|pp)", x) for x in rest)
        if len(text) > 1 and (located or CONTAINER.search(text[-1])):
            text = text[:-1]  # last text chunk before volume or pages: journal or host book
        titles.append(", ".join(text))
    return titles


def cited_title_flags(references):
    """Return (number of parsed entries, four 0/1 flags) for one record."""
    has = lambda p, s: bool(re.search(p, s, I))
    titles = cited_titles(references)
    broad = [t for t in titles if has("strateg", t) and not has(OMIT, t) and has(SKILL, t)]
    return len(titles), {
        "cites_title_self_regulation": int(any(has(SELF_REGULATION, t) for t in titles)),
        "cites_title_language_learning_strategies": int(any(has(NARROW, t) for t in titles)),
        "cites_title_broad_strategy_rule": int(bool(broad)),
        "cites_title_broad_rule_without_metacognitive": int(any(not has("metacog", t) for t in broad)),
    }


# ---------------------------------------------------------------- author keywords
ABBREVIATIONS = {
    "ai": "artificial intelligence", "genai": "generative artificial intelligence",
    "efl": "english as a foreign language", "esl": "english as a second language", "l2": "second language",
    "srl": "self regulated learning", "awe": "automated writing evaluation", "esp": "english for specific purposes",
    "idle": "informal digital learning of english", "ict": "information & communication technology",
    "call": "computer assisted language learning", "sill": "strategy inventory for language learning",
    "awcf": "automated written corrective feedback", "llm": "large language model", "lpa": "latent profile analysis",
    "srsd": "self regulated strategy development", "elt": "english language teaching",
}


def split_keywords(field):
    """Lower case, one count per record, split at semicolons."""
    field = re.sub(r"&\s*amp;", "&", field or "")
    return sorted({re.sub(r"\s+", " ", x).strip().lower() for x in field.split(";") if x.strip()})


def _singular(word):
    if len(word) <= 3 or re.search(r"(ss|us|is|ics)$", word):
        return word
    if word.endswith("ies"):
        return word[:-3] + "y"
    return word[:-1] if word.endswith("s") else word


def keyword_key(k):
    """Mechanical key: punctuation, hyphens, bracketed or listed abbreviations, plurals, spelling."""
    k = unicodedata.normalize("NFKC", k)
    k = re.sub("[\u2018\u2019\u02bc`]", "'", k)
    k = re.sub("[\u2010-\u2015\u2212]", "-", k)
    k = re.sub(r"[,.]+$", "", k.strip())
    k = re.sub(r"'s\b|s'(?=\s|$)", lambda m: "" if m.group().startswith("'") else "s", k)
    k = k.replace("-", " ")
    expand = lambda s: " ".join(ABBREVIATIONS.get(w, w) for w in s.split())

    def fix(s):
        s = s.replace("english as foreign language", "english as a foreign language")
        s = s.replace("behaviour", "behavior").replace("modelling", "modeling")
        s = re.sub(r"isation\b", "ization", s)
        return " ".join(_singular(w) for w in s.split())

    m = re.match(r"^(.*?)\s*\(([^()]*)\)\s*(.*)$", k)
    if m:
        a, b, c = (x.strip() for x in m.groups())
        initials = lambda s: "".join(w[0] for w in s.split())
        initials_short = lambda s: "".join(w[0] for w in s.split() if w not in ("as", "a", "of", "for", "the", "and", "&"))
        short, raw = b.replace("/", "").replace(" ", ""), a.replace("/", " ")
        repeats = (fix(expand(a)).endswith(fix(expand(b))) or b in ("genai mediated idle", "esl/efl", "s2r", "ws")
                   or any(f(raw).endswith(short) for f in (initials, initials_short)))
        if repeats:
            k = (a + " " + c).strip()
    k = re.sub(r"\besl/efl\b", "english as a second/foreign language", k)
    return fix(expand(k))


def merge_keywords(records):
    """records: list of keyword lists. Label of a merged group = its most frequent raw form."""
    freq = collections.Counter(k for r in records for k in r)
    groups = collections.defaultdict(list)
    for k in freq:
        groups[keyword_key(k)].append(k)
    label = {}
    for forms in groups.values():
        forms.sort(key=lambda k: (-freq[k], len(k), k))
        for k in forms:
            label[k] = forms[0]
    return [sorted({label[k] for k in r}) for r in records], label, freq
