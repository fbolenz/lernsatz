# Ukrainische Lernsätze per Telegram

Dreimal täglich ein Satz. Übersetzungen sind verdeckt, bis du darauf tippst.

## Einrichten (etwa 10 Minuten)

1. **Bot anlegen:** In Telegram `@BotFather` öffnen, `/newbot` senden, Namen wählen. Du bekommst einen Token. Nirgends veröffentlichen und nicht in einen Chat kopieren.
2. **Bot anschreiben:** Deinen neuen Bot öffnen und ihm „Hallo“ schicken.
3. **Repository anlegen:** Auf GitHub ein neues, **privates** Repository erstellen und die entpackten Dateien hochladen. Der Ordner `.github` ist auf manchen Rechnern unsichtbar. Fehlt er nach dem Hochladen, im Repository *Add file → Create new file* wählen, als Namen `.github/workflows/lernsatz.yml` eingeben und den Inhalt der Datei `lernsatz.yml` einfügen (liegt als Kopie im Hauptordner).
4. **Token hinterlegen:** *Settings → Secrets and variables → Actions → New repository secret*, Name `TELEGRAM_TOKEN`.
5. **Chat-ID ermitteln:** *Actions → Lernsatz → Run workflow*. Der Lauf endet absichtlich mit einem Fehler und zeigt im Protokoll deine `TELEGRAM_CHAT_ID`. Als zweites Secret mit diesem Namen eintragen.
6. **Testen:** Noch einmal *Run workflow*. Jetzt kommt ein zufälliger Satz.

## Zeiten

Etwa 10:17, 14:47 und 18:37 Uhr, in der Sommerzeit eine Stunde später. GitHub startet Läufe manchmal verspätet und lässt selten einen aus. Außerhalb von 10 bis 21 Uhr wird nichts gesendet. Wer die Zeiten in `lernsatz.yml` ändert, muss sie an beiden Stellen (`cron` und `SLOT`) gleich ändern.

## Sätze ändern

`saetze.txt`, ein Satz pro Zeile:

    У {темряві|темрява} я {злякався|злякатися} ... || Im Dunkeln habe ich ...

In Klammern: Form im Satz, dann Grundform. Ist beides gleich, reicht `{тарган}`. Neue Grundformen auch in `vokabeln.csv` eintragen.

300 Sätze reichen für 100 Tage, danach werden sie neu gemischt.

`python3 senden.py --vorschau` zeigt eine Nachricht, ohne sie zu senden.
