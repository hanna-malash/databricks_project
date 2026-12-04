"""Sprawdzenie repozytorium projektu zaliczeniowego (Big Data dla ekonomistów).

Uruchom w katalogu repozytorium:  python sprawdz_repo.py
(w Codespaces, na własnym komputerze albo w Databricks: %sh cd /Workspace/.../repo && python sprawdz_repo.py)
Skrypt NIE ocenia wyników: sprawdza, czy repozytorium spełnia warunki dopuszczenia do obrony
(kompletność plików, ślad pracy w Spark, historia commitów, rejestr AI, dziennik).
Komunikaty są bez polskich znaków, żeby czytały się w każdej konsoli.
"""
import json, os, re, subprocess, sys, glob
from collections import Counter

WYMAGANE = ["PLAN.md", "DZIENNIK.md", "REJESTR_AI.md", "RAPORT.md", "OPIS_DANYCH.md",
            "wyniki/punkty_kontrolne.json", "wyniki/decyzja.csv", "wyniki/plan_zapytania.txt", "wyniki/projekt_wykonany.html"]
DECYZJA = {"T01": ["sklep", "przychod_netto_2025Q3", "przychod_netto_2026Q3", "premia"], "T02": ["kategoria", "wskaznik_zwrotow_proc"], "T03": ["segment", "wysylac"],
           "T04": ["sku_a", "sku_b"], "T05": ["id_konta"], "T06": ["parametr", "wartosc"], "T07": ["sku"], "T08": ["sku", "prognoza_dzienna_szt"],
           "T09": ["kategoria", "zostawic_podwyzke"], "T10": ["partner", "udzial_niewaznych_proc", "wyplacic"]}
SEKCJE_NB = ["1. Konfiguracja i dane", "2. Jakosc danych", "3. Analiza", "4. Decyzja", "5. Druga dostawa"]
SEKCJE_RAP = ["Odpowiedz", "Dane i ich problemy", "Metoda", "Decyzja", "Ograniczenia"]
POLA_AI = ["Cel", "Prompt", "Odpowiedź AI", "Jak sprawdziłem", "Decyzja"]
MIN = dict(commity=10, dni=4, wpisy_ai=6, ai_odrzucone=2, dziennik=5, hipotezy=3, slowa_raportu=600, plik_mb=20)


def bez_pl(s):
    return s.translate(str.maketrans("ąćęłńóśźżĄĆĘŁŃÓŚŹŻ", "acelnoszzACELNOSZZ"))


def git(*a):
    r = subprocess.run(["git", *a], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def historia():
    log = git("log", "--reverse", "--format=%H|%ad|%s", "--date=short")
    c = [l.split("|", 2) for l in log.splitlines() if l]
    out = {"commity": len(c), "dni": len({d for _, d, _ in c})}
    pierwszy = lambda path: next((i for i, (h, _, _) in enumerate(c) if path in git("show", "--name-only", "--format=", h).splitlines()), None)
    out["plan_nr"], out["decyzja_nr"] = pierwszy("PLAN.md"), pierwszy("wyniki/decyzja.csv")
    ns = git("log", "--format=@%H", "--numstat", "--", "notatniki")
    dod, h = Counter(), None
    for l in ns.splitlines():
        if l.startswith("@"):
            h = l[1:]
        elif l.strip():
            p = l.split("\t")
            if p[0].isdigit():
                dod[h] += int(p[0])
    tot = sum(dod.values())
    out["max_udzial"] = round(max(dod.values()) / tot, 2) if tot else None
    duze = []
    for l in git("ls-files", "-s").splitlines():
        f = l.split("\t", 1)[-1]
        if os.path.exists(f) and os.path.getsize(f) > MIN["plik_mb"] * 1e6:
            duze.append(f)
    out["duze"] = duze
    out["dane_w_repo"] = [f for f in git("ls-files").splitlines() if f.endswith((".parquet", ".zip")) or f.startswith("dane/")]
    return out


def rejestr_ai(path="REJESTR_AI.md"):
    if not os.path.exists(path):
        return []
    t = open(path, encoding="utf-8").read()
    res = []
    for w in re.split(r"^##\s+Wpis", t, flags=re.M)[1:]:
        pola = {}
        for p in POLA_AI:
            m = re.search(r"\*\*" + re.escape(p) + r"[^*]*\*\*:?\s*(.*?)(?=\n\*\*|\Z)", w, flags=re.S)
            pola[p] = (m.group(1).strip() if m else "")
        dec = pola["Decyzja"].lower()
        res.append({"kompletny": all(len(pola[p]) >= 10 for p in POLA_AI[:4]) and any(x in dec for x in ("przyję", "przyje", "zmien", "odrzuc")),
                    "odrzucony_lub_zmieniony": any(x in dec for x in ("zmien", "odrzuc")), "prompt": pola["Prompt"][:200]})
    return res


def notatniki():
    pl = [p for p in glob.glob("notatniki/**/*", recursive=True) if p.endswith((".ipynb", ".py", ".sql", ".scala"))]
    tekst = ""
    for p in pl:
        try:
            if p.endswith(".ipynb"):
                nb = json.load(open(p, encoding="utf-8"))
                tekst += "\n".join("".join(c.get("source", "")) for c in nb.get("cells", [])) + "\n"
            else:
                tekst += open(p, encoding="utf-8").read() + "\n"
        except Exception:                                   # noqa: BLE001
            pass
    t = bez_pl(tekst).lower()
    return {"pliki": pl, "sql": bool(re.search(r"spark\.sql\(|%sql|^\s*select\s", tekst, flags=re.I | re.M)),
            "dataframe": bool(re.search(r"\.(groupBy|withColumn|filter|agg|join)\(", tekst)),
            "wolumen": "/Volumes/" in tekst, "brak_sekcji": [s for s in SEKCJE_NB if s.lower() not in t],
            "lokalne_pandas": bool(re.search(r"pd\.read_(csv|parquet)\(", tekst))}


def main():
    W = []
    ok = lambda b, s: W.append(("OK   " if b else "BRAK ", s)) or b
    warn = lambda s: W.append(("UWAGA", s))
    dop = True
    for f in WYMAGANE:
        dop &= ok(os.path.exists(f), f"plik {f}")
    nb = notatniki()
    dop &= ok(len(nb["pliki"]) > 0, f"notatniki/: notatnik wyeksportowany z Databricks ({len(nb['pliki'])} plikow)")
    if nb["pliki"]:
        dop &= ok(nb["sql"], "notatnik: zapytania Spark SQL (spark.sql albo %sql)")
        dop &= ok(nb["dataframe"], "notatnik: operacje PySpark DataFrame (groupBy, join, withColumn...)")
        dop &= ok(nb["wolumen"], "notatnik: dane czytane z wolumenu /Volumes/...")
        dop &= ok(not nb["brak_sekcji"], "notatnik: sekcje " + (", ".join(nb["brak_sekcji"]) if nb["brak_sekcji"] else "komplet"))
        if nb["lokalne_pandas"]:
            warn("notatnik czyta pliki przez pandas: obliczenia na pelnych danych maja byc w Spark (pandas tylko na malych wynikach)")
    if os.path.exists("wyniki/plan_zapytania.txt"):
        dop &= ok("Physical Plan" in open("wyniki/plan_zapytania.txt", encoding="utf-8", errors="ignore").read(), "plan_zapytania.txt: zawiera fizyczny plan (EXPLAIN FORMATTED)")
    if os.path.exists("wyniki/projekt_wykonany.html"):
        dop &= ok(os.path.getsize("wyniki/projekt_wykonany.html") > 20_000, "projekt_wykonany.html: eksport wykonanego notatnika (z wynikami komorek)")
    if os.path.exists("PLAN.md"):
        t = open("PLAN.md", encoding="utf-8").read()
        h = re.search(r"##\s*Hipotezy(.*?)(\n##|\Z)", t, flags=re.S)
        n = len(re.findall(r"^\s*[-*\d]+[.)]?\s+\S", h.group(1), flags=re.M)) if h else 0
        dop &= ok(n >= MIN["hipotezy"], f"PLAN.md: hipotezy przed analiza ({n}, wymagane >= {MIN['hipotezy']})")
    if os.path.exists("DZIENNIK.md"):
        d = set(re.findall(r"^##\s*(\d{4}-\d{2}-\d{2})", open("DZIENNIK.md", encoding="utf-8").read(), flags=re.M))
        dop &= ok(len(d) >= MIN["dziennik"], f"DZIENNIK.md: wpisy z roznych dni ({len(d)}, wymagane >= {MIN['dziennik']})")
    if os.path.exists("RAPORT.md"):
        t = open("RAPORT.md", encoding="utf-8").read()
        tb = bez_pl(t).lower()
        brak = [s for s in SEKCJE_RAP if s.lower() not in tb]
        sl = len(re.findall(r"\w+", re.sub(r"\(.*?\)", "", t)))
        dop &= ok(not brak, "RAPORT.md: sekcje " + (", ".join(brak) if brak else "komplet"))
        dop &= ok(sl >= MIN["slowa_raportu"], f"RAPORT.md: dlugosc ({sl} slow, wymagane >= {MIN['slowa_raportu']})")
    r = rejestr_ai()
    kompl = [x for x in r if x["kompletny"]]
    dop &= ok(len(kompl) >= MIN["wpisy_ai"], f"REJESTR_AI.md: kompletne wpisy ({len(kompl)} z {len(r)}, wymagane >= {MIN['wpisy_ai']})")
    dop &= ok(sum(x["odrzucony_lub_zmieniony"] for x in kompl) >= MIN["ai_odrzucone"], f"REJESTR_AI.md: wpisy z decyzja zmienione/odrzucone (wymagane >= {MIN['ai_odrzucone']})")
    if len({x["prompt"] for x in r}) < len(r):
        warn("REJESTR_AI.md: powtarzaja sie identyczne prompty")
    pk = {}
    if os.path.exists("wyniki/punkty_kontrolne.json"):
        pk = json.load(open("wyniki/punkty_kontrolne.json", encoding="utf-8"))
        puste = [k for k, v in pk.items() if v is None]
        dop &= ok(not puste, "punkty_kontrolne.json uzupelnione" + (f" (puste: {', '.join(puste)})" if puste else ""))
    tem = str(pk.get("temat", "")).upper()
    if os.path.exists("wyniki/decyzja.csv") and tem in DECYZJA:
        h2 = [c.strip().lower() for c in open("wyniki/decyzja.csv", encoding="utf-8-sig").readline().strip().split(";")]
        dop &= ok(h2 == [c.lower() for c in DECYZJA[tem]], f"decyzja.csv: kolumny {';'.join(DECYZJA[tem])} (separator ;)")
    g = historia()
    if g["commity"] == 0:
        dop &= ok(False, "repozytorium git z historia commitow")
    else:
        dop &= ok(g["commity"] >= MIN["commity"], f"commity: {g['commity']} (wymagane >= {MIN['commity']})")
        dop &= ok(g["dni"] >= MIN["dni"], f"dni z commitami: {g['dni']} (wymagane >= {MIN['dni']})")
        if g["plan_nr"] is not None and g["decyzja_nr"] is not None:
            dop &= ok(g["plan_nr"] < g["decyzja_nr"], "PLAN.md zapisany w historii przed pierwsza decyzja")
        dop &= ok(not g["dane_w_repo"], "dane nie sa w repozytorium (sa w wolumenie Databricks)" + (f": {', '.join(g['dane_w_repo'][:3])}" if g["dane_w_repo"] else ""))
        dop &= ok(not g["duze"], f"brak plikow wiekszych niz {MIN['plik_mb']} MB")
        if g["max_udzial"] and g["max_udzial"] > 0.6:
            warn(f"jeden commit wnosi {int(100 * g['max_udzial'])}% tresci notatnikow: na obronie trzeba bedzie omowic, jak powstala")
    print("\n".join(f"[{s}] {bez_pl(o)}" for s, o in W))
    print("\nWARUNKI DOPUSZCZENIA DO OBRONY:", "SPELNIONE" if dop else "NIESPELNIONE")
    return dop


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
