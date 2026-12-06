#!/usr/bin/env python3
"""Fetch public Jackson County (MO) iasWorld assessment records for BOT LLC / Board of Trade.

Public portal: https://publicaccess.jacksongov.org/
Usage: python3 fetch_jackson_portal.py
Outputs HTML exports into the same directory.
"""
import re
import requests

BASE = "https://publicaccess.jacksongov.org"


def form_fields(html):
    out = {}
    for m in re.finditer(r"<input[^>]*>", html):
        tag = m.group(0)
        n = re.search(r"name=[\"']([^\"']+)", tag)
        v = re.search(r"value=[\"']([^\"']*)", tag)
        if n:
            out[n.group(1)] = v.group(1) if v else ""
    for m in re.finditer(r"<select[^>]*name=[\"']([^\"']+)", html):
        out.setdefault(m.group(1), "")
    return out


def text_of(html):
    t = re.sub(r"<script[\s\S]*?</script>", " ", html, flags=re.I)
    t = re.sub(r"<style[\s\S]*?</style>", " ", t, flags=re.I)
    t = re.sub(r"<[^>]+>", "\n", t)
    t = t.replace("&nbsp;", " ").replace("&amp;", "&")
    return re.sub(r"\n\s*\n+", "\n", t)


def main():
    s = requests.Session()
    r = s.get(BASE + "/search/commonsearch.aspx?mode=realprop", timeout=40)
    d = form_fields(r.text)
    d.update({"btAgree": "Agree", "hdURL": "../search/commonsearch.aspx?mode=realprop"})
    s.post(
        BASE + "/search/Disclaimer.aspx?FromUrl=..%2fsearch%2fcommonsearch.aspx%3fmode%3drealprop",
        data=d, timeout=40,
    )
    for label, owner in [("bot", "BOT LLC"), ("libraryloftswest", "LIBRARY LOFTS WEST LLC"),
                         ("kcboca", "KCBOCA303 LLC")]:
        r = s.get(BASE + "/search/commonsearch.aspx?mode=realprop", timeout=40)
        d0 = form_fields(r.text)
        d0.update({"btAgree": "Agree", "hdURL": "../search/commonsearch.aspx?mode=realprop"})
        s.post(
            BASE + "/search/Disclaimer.aspx?FromUrl=..%2fsearch%2fcommonsearch.aspx%3fmode%3drealprop",
            data=d0, timeout=40,
        )
        r = s.get(BASE + "/search/commonsearch.aspx?mode=realprop", timeout=40)
        d = form_fields(r.text)
        for k in list(d):
            if k.startswith("inp"):
                d[k] = ""
        d.update({"inpOwner1": owner, "btSearch": "Search", "hdAction": "Search",
                  "mode": "REALPROP", "selPageSize": "100"})
        res = s.post(BASE + "/search/commonsearch.aspx?mode=realprop", data=d, timeout=90)
        if "Datalet.aspx" not in res.text:
            print(label, "NO RESULTS PAGE", text_of(res.text)[-800:])
            continue
        fn = f"joco_search_{label}.html"
        open(fn, "w").write(res.text)
        txt = text_of(res.text).replace("&nbsp;", " ")
        m = re.search(r"Displaying\s*1\s*-\s*\d+ of\s*(\d+)", txt)
        print(label, "results:", m.group(1) if m else "?", "saved", fn)
        idxs = re.findall(r"Datalet\.aspx\?sIndex=0&idx=(\d+)", res.text)
        print(label, "first idx:", idxs[:3])
        for n, idx in enumerate(idxs[:2]):
            for mode in ["", "valuesall", "exadmn_jac", "tifpar_jac", "fulllegal_jac"]:
                url = BASE + "/Datalets/Datalet.aspx?" + ("mode=" + mode + "&" if mode else "") + f"sIndex=0&idx={idx}&LMparent=20"
                page = s.get(url, timeout=60)
                name = f"joco_{label}_{idx}_{mode or 'profile'}.html"
                open(name, "w").write(page.text)
                print("  saved", name, len(page.text))
                open(name.replace(".html", ".txt"), "w").write(text_of(page.text))


if __name__ == "__main__":
    main()
