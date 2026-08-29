#!/usr/bin/env python3
"""Query scholarly indexes that need no API key. Search, resolve, and emit BibTeX.

    scholar.py search "self-improving agents trajectory" --limit 20
    scholar.py search "..." --source arxiv --from-year 2024
    scholar.py resolve "Attention Is All You Need"
    scholar.py resolve 10.48550/arXiv.1706.03762
    scholar.py bibtex 10.48550/arXiv.1706.03762

Sources: openalex (default), crossref, arxiv, s2. Set SCHOLAR_MAILTO for the
OpenAlex and Crossref polite pools, which are markedly faster.
"""

import argparse, json, os, sys, urllib.parse, urllib.request, xml.etree.ElementTree as ET

MAILTO = os.environ.get("SCHOLAR_MAILTO", "")
UA = f"rstack-scholar/0.1 (mailto:{MAILTO})" if MAILTO else "rstack-scholar/0.1"


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def rec(ident, title, year, venue, authors, url, abstract=""):
    return {"id": ident, "title": title, "year": year, "venue": venue,
            "authors": authors, "url": url, "abstract": abstract[:600]}


def openalex(query, limit, from_year):
    p = {"search": query, "per-page": str(limit)}
    if from_year:
        p["filter"] = f"from_publication_date:{from_year}-01-01"
    if MAILTO:
        p["mailto"] = MAILTO
    data = json.loads(get("https://api.openalex.org/works?" + urllib.parse.urlencode(p)))
    out = []
    for w in data.get("results", []):
        inv = w.get("abstract_inverted_index") or {}
        words = sorted(((i, t) for t, ii in inv.items() for i in ii))
        loc = (w.get("primary_location") or {}).get("source") or {}
        out.append(rec(
            w.get("doi") or w.get("id", ""),
            w.get("display_name", ""),
            w.get("publication_year"),
            loc.get("display_name", ""),
            [a["author"]["display_name"] for a in w.get("authorships", [])[:8]],
            w.get("doi") or w.get("id", ""),
            " ".join(t for _, t in words),
        ))
    return out


def crossref(query, limit, from_year):
    p = {"query.bibliographic": query, "rows": str(limit)}
    if from_year:
        p["filter"] = f"from-pub-date:{from_year}-01-01"
    if MAILTO:
        p["mailto"] = MAILTO
    data = json.loads(get("https://api.crossref.org/works?" + urllib.parse.urlencode(p)))
    out = []
    for w in data["message"].get("items", []):
        parts = w.get("published", {}).get("date-parts", [[None]])
        out.append(rec(
            w.get("DOI", ""), " ".join(w.get("title") or []), parts[0][0],
            " ".join(w.get("container-title") or []),
            [f"{a.get('given','')} {a.get('family','')}".strip() for a in w.get("author", [])[:8]],
            w.get("URL", ""), w.get("abstract", ""),
        ))
    return out


def arxiv(query, limit, from_year):
    p = {"search_query": f"all:{query}", "max_results": str(limit),
         "sortBy": "relevance", "sortOrder": "descending"}
    xml = get("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(p))
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    for e in ET.fromstring(xml).findall("a:entry", ns):
        published = (e.findtext("a:published", "", ns) or "")[:4]
        year = int(published) if published.isdigit() else None
        if from_year and year and year < int(from_year):
            continue
        out.append(rec(
            (e.findtext("a:id", "", ns) or "").rsplit("/", 1)[-1],
            " ".join((e.findtext("a:title", "", ns) or "").split()),
            year, "arXiv preprint",
            [a.findtext("a:name", "", ns) for a in e.findall("a:author", ns)[:8]],
            e.findtext("a:id", "", ns),
            " ".join((e.findtext("a:summary", "", ns) or "").split()),
        ))
    return out


def s2(query, limit, from_year):
    p = {"query": query, "limit": str(limit),
         "fields": "title,year,venue,authors,abstract,externalIds,url"}
    if from_year:
        p["year"] = f"{from_year}-"
    data = json.loads(get("https://api.semanticscholar.org/graph/v1/paper/search?"
                          + urllib.parse.urlencode(p)))
    out = []
    for w in data.get("data", []):
        ext = w.get("externalIds") or {}
        out.append(rec(
            ext.get("DOI") or ext.get("ArXiv") or w.get("paperId", ""),
            w.get("title", ""), w.get("year"), w.get("venue", ""),
            [a["name"] for a in w.get("authors", [])[:8]],
            w.get("url", ""), w.get("abstract") or "",
        ))
    return out


SOURCES = {"openalex": openalex, "crossref": crossref, "arxiv": arxiv, "s2": s2}


def resolve(ident):
    """Look an identifier or exact title up across every source. Empty means unresolved."""
    hits = []
    for name, fn in SOURCES.items():
        try:
            for r in fn(ident, 3, None):
                r["source"] = name
                hits.append(r)
        except Exception as e:
            hits.append({"source": name, "error": str(e)})
    return hits


def bibtex(doi):
    d = doi.replace("https://doi.org/", "").strip()
    req = urllib.request.Request("https://doi.org/" + urllib.parse.quote(d),
                                 headers={"User-Agent": UA, "Accept": "application/x-bibtex"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("query")
    s.add_argument("--source", default="openalex", choices=list(SOURCES))
    s.add_argument("--limit", type=int, default=20)
    s.add_argument("--from-year", default=None)
    r = sub.add_parser("resolve"); r.add_argument("ident")
    b = sub.add_parser("bibtex"); b.add_argument("doi")
    a = ap.parse_args()

    if a.cmd == "search":
        print(json.dumps(SOURCES[a.source](a.query, a.limit, a.from_year), indent=2))
    elif a.cmd == "resolve":
        print(json.dumps(resolve(a.ident), indent=2))
    else:
        print(bibtex(a.doi))


if __name__ == "__main__":
    sys.exit(main())
