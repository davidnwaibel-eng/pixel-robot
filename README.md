# Pixel Robot

Pixel ist ein kleiner Roboter mit roten Augen, der auf deinem Windows-Desktop schwebt. Er antwortet über Claude, spricht, hört zu und kann auf Wunsch am PC etwas tun.

*English: a small, free German-speaking desktop robot for Windows. It uses Claude Code with your own Claude plan or API key. It acts on keys, clicks and programs without asking for confirmation, so read "Bevor du ihn installierst" first.*

Pixel ist ein privates Projekt. Es stammt nicht von Anthropic und wird nicht von Anthropic unterstützt.

## Bevor du ihn installierst

- **Pixel handelt ohne Nachfrage.** Sagst du ihm, er soll etwas tun, drückt er Tasten, klickt und öffnet Programme sofort. Er kann sich dabei irren. Nutze ihn nicht, wenn Wichtiges offen ist, das nicht gespeichert ist.
- **Er erkennt deine Stimme nicht.** Ist das Mikrofon an, kann ihm jeder im Raum etwas sagen, auch ein Video.
- **Stoppen:** Esc drücken, auf ihn klicken oder „Stopp“ sagen. Strg+Alt+N schaltet ihn aus und wieder an.
- PowerShell-Befehle laufen nur, wenn sie auf einer festen Liste stehen. Für Klicks und Tasten gibt es keine solche Sperre, nur Anweisungen an Claude.

## Was du brauchst

- Windows 10 oder 11, etwa 1,4 GB Platz und einen halbwegs schnellen Prozessor
- [Claude Code](https://code.claude.com/docs/en/setup), und dazu **eins** von beiden:
  - ein Claude-Abo wie Pro. Pixels Fragen zählen zu deinem Nutzungslimit.
  - einen API-Schlüssel mit Guthaben von [platform.claude.com](https://platform.claude.com). Jede Frage kostet dann etwas.
- [uv](https://docs.astral.sh/uv/): `winget install astral-sh.uv`

## Installieren

In Claude Code:

```
/plugin marketplace add davidnwaibel-eng/pixel-robot
/plugin install pixel-robot@pixel-robot
/pixel-robot:setup
```

Danach startest du Pixel mit dem Symbol auf dem Desktop oder mit `/pixel-robot:start`.

### Mit Claude verbinden

Rechtsklick auf Pixel, dann:

- **Abo:** „Mit Claude-Konto verbinden“. Bist du in Claude Code schon angemeldet, brauchst du das nicht.
- **API-Schlüssel:** „API-Schlüssel eingeben“. Er hat Vorrang vor dem Abo und bleibt verschlüsselt auf deinem PC. Zurück zum Abo geht es mit „Mit Claude-Konto verbinden“.

## Beispiele

1. „Pixel, warum ist der Himmel blau?“ Er antwortet mit Stimme und Sprechblase.
2. „Öffne YouTube und such nach Skispringen.“ Er öffnet die Seite sofort.
3. „Halte W und Leertaste drei Sekunden und tipp dabei zweimal A.“ Er drückt die Tasten im Programm, das vorn ist.
4. „Was ist die Lösung von Aufgabe 2 auf meinem Bildschirm?“ Er schaut sich den Bildschirm an und antwortet.

Klick auf Pixel öffnet den Chat, Rechtsklick das Menü mit Stimme, Zuhören, Zusehen und Kamera.

## Datenschutz

- **An Claude** gehen deine Fragen als Text, Ausgaben von Befehlen und Bildschirmfotos, wenn du danach fragst, wenn das Zusehen an ist oder wenn eine Aufgabe es braucht. Das läuft über dein eigenes Claude-Konto und dessen Datenschutzregeln.
- **Nur auf deinem PC** bleiben Ton und Kamerabilder. Beides wird nicht gespeichert. Für die Gesichtserkennung liegt ein Zahlencode deines Gesichts in `.null-bot\gesicht.npy`; im Menü löschst du ihn mit „Gesicht löschen“.
- **Chats** liegen in `.null-bot\chats.json` und in den Gesprächen von Claude Code, bis du sie löschst.
- Die Macher von Pixel bekommen keine Daten.

## Probleme

- **Er antwortet nicht:** Öffne den Chat. Steht dort „Verbinden“, klick darauf und melde dich bei Claude an, oder gib per Rechtsklick auf Pixel einen API-Schlüssel ein.
- **Er hört oder sieht nichts:** Erlaube in den Windows-Einstellungen unter Datenschutz Desktop-Apps den Zugriff auf Mikrofon oder Kamera.
- **Er tippt in ein Programm nicht:** Läuft es mit Administratorrechten, lässt Windows das nicht zu.
- **Die Einrichtung brach ab:** Starte `/pixel-robot:setup` nochmal.

## Entfernen

Beende Pixel über das Menü. Lösch dann den Ordner `.null-bot` in deinem Benutzerordner und das Symbol auf dem Desktop, und führe `/plugin uninstall pixel-robot@pixel-robot` aus.

## Lizenzen

Pixels Code steht unter der MIT-Lizenz. Fremde Teile werden erst bei der Einrichtung geladen, siehe [THIRD-PARTY.md](THIRD-PARTY.md). Die Stimme ist KI-erzeugt, und ihre Lizenz verbietet bestimmte Verwendungen.
