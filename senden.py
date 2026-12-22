"""Schickt einen ukrainischen Lernsatz per Telegram. Nur Standardbibliothek."""
import csv, datetime as dt, html, json, os, random, re, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

ORDNER = Path(__file__).parent
START = dt.date(2026, 12, 23)
PRO_TAG = 3
FRUEHESTENS, SPAETESTENS = 10, 21  # Berliner Uhrzeit
MARKE = re.compile(r"\{([^{}|]+)(?:\|([^{}]+))?\}")


def lade():
    with open(ORDNER / "vokabeln.csv", encoding="utf-8-sig", newline="") as f:
        vok = {z["Ukrainisch"]: z["Deutsch"] for z in csv.DictReader(f, delimiter=";")}
    saetze = []
    for nr, zeile in enumerate((ORDNER / "saetze.txt").read_text("utf-8").splitlines(), 1):
        if not zeile.strip():
            continue
        try:
            uk, de = zeile.split(" || ")
            lemmata = list(dict.fromkeys(b or a for a, b in MARKE.findall(uk)))
            saetze.append((uk.strip(), de.strip(), [(l, vok[l]) for l in lemmata]))
        except (ValueError, KeyError) as e:
            sys.exit(f"saetze.txt, Zeile {nr}: Format oder Vokabel unbekannt ({e})")
    return saetze


def reihenfolge(saetze, runde):
    """Pro Runde neu gemischt; benachbarte Sätze teilen möglichst keine Vokabel."""
    rest = saetze[:]
    random.Random(runde).shuffle(rest)
    aus, zuletzt = [], []
    while rest:
        tabu = {l for s in zuletzt for l, _ in s[2]}
        i = next((i for i, s in enumerate(rest) if not tabu & {l for l, _ in s[2]}), 0)
        aus.append(rest.pop(i))
        zuletzt = aus[-6:]
    return aus


def nachricht(satz):
    uk, de, vok = satz
    e = lambda s: html.escape(s, quote=False)
    fett = MARKE.sub(lambda m: f"<b>{m[1]}</b>", e(uk))
    zeilen = [f"🇺🇦 {fett}", "", f"🇩🇪 <tg-spoiler>{e(de)}</tg-spoiler>", ""]
    zeilen += [f"• {e(l)} = <tg-spoiler>{e(d)}</tg-spoiler>" for l, d in vok]
    return "\n".join(zeilen)


def telegram(methode, **daten):
    basis = os.environ.get("TELEGRAM_API", "https://api.telegram.org")
    url = f"{basis}/bot{os.environ['TELEGRAM_TOKEN'].strip()}/{methode}"
    try:
        with urllib.request.urlopen(url, urllib.parse.urlencode(daten).encode(), timeout=30) as r:
            return json.load(r)["result"]
    except urllib.error.HTTPError as e:
        sys.exit(f"Telegram meldet {e.code}: {e.read().decode()}")


def main():
    saetze = lade()
    if "--vorschau" in sys.argv:
        print(nachricht(random.choice(saetze)))
        return
    if not os.environ.get("TELEGRAM_TOKEN"):
        sys.exit("Das Secret TELEGRAM_TOKEN fehlt.")
    chat = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if not chat:
        ids = {u["message"]["chat"]["id"] for u in telegram("getUpdates") if "message" in u}
        print("Deine TELEGRAM_CHAT_ID:", *ids) if ids else print(
            "Noch keine Nachricht gefunden. Schreib deinem Bot zuerst etwas und starte erneut.")
        sys.exit("TELEGRAM_CHAT_ID als Secret eintragen, dann erneut starten.")
    slot = os.environ.get("SLOT", "")
    if slot:
        jetzt = dt.datetime.now(ZoneInfo("Europe/Berlin"))
        if not FRUEHESTENS <= jetzt.hour < SPAETESTENS:
            print("Außerhalb des Zeitfensters, nichts gesendet.")
            return
        n = max(0, (jetzt.date() - START).days) * PRO_TAG + int(slot)
        satz = reihenfolge(saetze, n // len(saetze))[n % len(saetze)]
    else:
        satz = random.choice(saetze)  # Teststart von Hand
    telegram("sendMessage", chat_id=chat, text=nachricht(satz), parse_mode="HTML")
    print("Gesendet.")


if __name__ == "__main__":
    main()
