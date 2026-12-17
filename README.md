# Pixel Robot

Pixel ist ein kleiner Roboter mit roten Augen, der auf deinem Windows-Desktop schwebt. Er spricht, hört zu und kann auf Wunsch am PC etwas tun. Er denkt entweder mit einer **kostenlosen KI auf deinem PC** (ohne Konto, ohne Abo) oder mit Claude.

*English: a small, free German-speaking desktop robot for Windows. It runs completely free with a local model (Gemma 3 via Ollama), or with Claude Code and your own Claude plan or API key. It acts on keys, clicks and programs without asking for confirmation, so read "Bevor du ihn installierst" first.*

Pixel ist ein privates Projekt. Es stammt nicht von Anthropic und wird nicht von Anthropic unterstützt.

## Bevor du ihn installierst

- **Sieh zuerst nach, ob dein PC Pixel zulässt:** Windows-Sicherheit → App- & Browsersteuerung → Intelligente App-Steuerung (Smart App Control). Steht sie auf **Ein**, wird Pixel wahrscheinlich blockiert, weil er nicht signiert ist. Einzelne Ausnahmen gibt es dort nicht. Schalte den Schutz nicht extra für Pixel aus, sondern nimm einen anderen PC.
- **Pixel handelt ohne Nachfrage.** Sagst du ihm, er soll etwas tun, drückt er Tasten, klickt und öffnet Programme sofort. Er kann sich dabei irren. Nutze ihn nicht, wenn Wichtiges offen ist, das nicht gespeichert ist.
- **Er erkennt deine Stimme nicht.** Ist das Mikrofon an, kann ihm jeder im Raum etwas sagen, auch ein Video.
- **Stoppen:** Esc drücken, auf ihn klicken oder „Stopp“ sagen. Strg+Alt+N schaltet ihn aus und wieder an.
- PowerShell-Befehle laufen nur, wenn sie auf einer festen Liste stehen. Für Klicks und Tasten gibt es keine solche Sperre, nur Anweisungen an die KI.

## Welche Variante?

| | Gratis | Mit Claude |
|---|---|---|
| Kosten | keine | Claude-Abo oder API-Guthaben |
| Konto nötig | nein | ja |
| Wie schlau | einfache Fragen und Aufgaben | deutlich schlauer |
| Tempo | je nach PC, ohne Grafikkarte eher langsam | schnell |
| Fragen und Bilder | bleiben auf deinem PC | gehen an Claude |
| Öffnen, tippen, merken | ja, mit mehr Fehlern | ja |
| Klicken, markieren, Internet, Spotify, Kalender | nein | ja |

## Gratis installieren

Du brauchst Windows 10 oder 11, mindestens 8 GB Arbeitsspeicher (besser 16) und etwa 10 GB Platz.

1. Klick oben auf dieser Seite auf **Code** und dann auf **Download ZIP**.
2. Rechtsklick auf die ZIP-Datei, **Alle extrahieren**. Das ist wichtig: Direkt in der ZIP-Datei funktioniert der Installer nicht.
3. Doppelklick auf **Gratis installieren.cmd** und **J** drücken. Warnt Windows vor einer unbekannten Datei, liegt das daran, dass sie nicht signiert ist. Du kannst sie vorher mit dem Editor öffnen und lesen.

Das Laden dauert je nach Internet eine Weile. Danach startet Pixel, und auf dem Desktop liegt sein Symbol. Die erste Antwort nach dem Start dauert am längsten.

Hast du später Claude, wechselst du mit Rechtsklick auf Pixel und „Mit Claude-Konto verbinden“. Zurück geht es mit „Gratis-KI benutzen (Ollama)“.

## Mit Claude installieren

Du brauchst:

- Windows 10 oder 11, etwa 1,4 GB Platz und einen halbwegs schnellen Prozessor
- [Claude Code](https://code.claude.com/docs/en/setup), und dazu **eins** von beiden:
  - ein Claude-Abo wie Pro. Pixels Fragen zählen zu deinem Nutzungslimit.
  - einen API-Schlüssel mit Guthaben von [platform.claude.com](https://platform.claude.com). Jede Frage kostet dann etwas.
- [uv](https://docs.astral.sh/uv/): `winget install astral-sh.uv`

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

Nummer 4 klappt mit der Gratis-KI nur bei großem, einfachem Text.

1. „Pixel, warum ist der Himmel blau?“ Er antwortet mit Stimme und Sprechblase.
2. „Öffne YouTube und such nach Skispringen.“ Er öffnet die Seite sofort.
3. „Halte W und Leertaste drei Sekunden und tipp dabei zweimal A.“ Er drückt die Tasten im Programm, das vorn ist.
4. „Was ist die Lösung von Aufgabe 2 auf meinem Bildschirm?“ Er schaut sich den Bildschirm an und antwortet.

Klick auf Pixel öffnet den Chat, Rechtsklick das Menü mit Stimme, Zuhören, Zusehen und Kamera.

## Datenschutz

- **Mit der Gratis-KI** bleiben auch Fragen und Bildschirmfotos auf deinem PC.
- **Mit Claude** gehen an Claude deine Fragen als Text, Ausgaben von Befehlen und Bildschirmfotos, wenn du danach fragst, wenn das Zusehen an ist oder wenn eine Aufgabe es braucht. Das läuft über dein eigenes Claude-Konto und dessen Datenschutzregeln. Pixel kann damit auch im Internet suchen und, wenn du sie in Claude verbunden hast, Spotify benutzen und deinen Google-Kalender lesen.
- **Nur auf deinem PC** bleiben Ton und Kamerabilder. Beides wird nicht gespeichert. Für die Gesichtserkennung liegt ein Zahlencode deines Gesichts in `.null-bot\gesicht.npy`; im Menü löschst du ihn mit „Gesicht löschen“.
- **Notizen**, die Pixel sich merkt, liegen in `.null-bot\notizen.txt`.
- **Chats** liegen in `.null-bot\chats.json` und in den Gesprächen von Claude Code, bis du sie löschst.
- Die Macher von Pixel bekommen keine Daten.

## Probleme

- **Die Gratis-KI antwortet nicht:** Starte Ollama über das Startmenü oder führ „Gratis installieren.cmd“ nochmal aus. Ist sie sehr langsam, schließ große Programme.
- **Er antwortet mit Claude nicht:** Öffne den Chat. Steht dort „Verbinden“, klick darauf und melde dich bei Claude an, oder gib per Rechtsklick auf Pixel einen API-Schlüssel ein.
- **Er hört oder sieht nichts:** Erlaube in den Windows-Einstellungen unter Datenschutz Desktop-Apps den Zugriff auf Mikrofon oder Kamera.
- **Er tippt in ein Programm nicht:** Läuft es mit Administratorrechten, lässt Windows das nicht zu.
- **Windows blockiert die Datei:** Nennt die Meldung die Intelligente App-Steuerung, läuft Pixel auf diesem PC nicht, siehe oben. Nennt dein Virenschutz einen Virennamen, öffne die Datei nicht und melde den Namen hier unter „Issues“.
- **Die Einrichtung brach ab:** Starte `/pixel-robot:setup` oder „Gratis installieren.cmd“ nochmal.

## Entfernen

Beende Pixel über das Menü. Lösch dann den Ordner `.null-bot` in deinem Benutzerordner und das Symbol auf dem Desktop, und führe `/plugin uninstall pixel-robot@pixel-robot` aus. Hast du ihn gratis installiert, entfernst du stattdessen Ollama in den Windows-Einstellungen unter Apps.

## Lizenzen

Pixels Code steht unter der MIT-Lizenz. Fremde Teile werden erst bei der Einrichtung geladen, siehe [THIRD-PARTY.md](THIRD-PARTY.md). Die Stimme ist KI-erzeugt, und ihre Lizenz verbietet bestimmte Verwendungen.
