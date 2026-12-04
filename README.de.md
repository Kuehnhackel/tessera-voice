# Sprachassistent plus

Tesseras eigener [Sprachassistent](https://github.com/MaxGramser/tessera-plugins/tree/main/plugins/voice_assist)
(Voice assistant) von MaxGramser, mit drei Ergänzungen:

- zwei weitere Aktivierungswörter, **Alexa** und **Hey Womo** (ein eigenes, deutsches), neben Okay Nabu, Hey Jarvis
  und Hey Mycroft;
- **deutsche** Texte auf dem Bildschirm und in der App;
- **Musik fortsetzen**: Radio oder Musik, die eine Frage pausiert hat, spielen weiter, sobald die Antwort gesprochen ist.

Alles andere ist wie im Original. Du sprichst vom Bildschirm aus mit Assist von Home Assistant: Der Bildschirm hört
selbst auf sein Aktivierungswort und schickt erst danach, was du sagst, an Home Assistant; die Antwort kommt aus seinem
Lautsprecher.

Spracherkennung, Gespräch und Sprachausgabe sind das, was dein Home Assistant für Assist nutzt: Speech-to-Phrase oder
Whisper mit Piper, Home Assistant Cloud oder eine KI wie OpenAI oder Claude. Der Bildschirm ist in Home Assistant ein
Sprach-Satellit im Bereich, den du ihm gibst.

## Was du brauchst

- Einen Bildschirm mit Mikrofon und Lautsprecher, zum Beispiel das CrowPanel Advanced 10.1 ESP32-P4.
- Eine Assist-Pipeline in Home Assistant (Einstellungen, Sprachassistenten) mit Sprache-zu-Text und Text-zu-Sprache.

## Einrichten

1. Hat der Bildschirm Tesseras **Voice assistant**, entferne ihn zuerst: Beide gehen nicht auf einem Bildschirm.
2. Füge in Tessera dem Bildschirm **Sprachassistent plus** hinzu, aus der Plugin-Liste oder über den Link dieses
   Repositorys. Der Bildschirm wird einmal neu gebaut.
3. Öffne in Home Assistant das Gerät des Bildschirms (Einstellungen, Geräte) und wähle unter **Assistent** seine
   Pipeline, wenn es nicht die bevorzugte ist.
4. Lege die Kachel **Assistent** auf eine Seite: Sie zeigt, was der Assistent tut, und ein Tipp stellt eine Frage ohne
   Aktivierungswort oder bricht eine ab.
5. Optional: Füge **Assistent** der oberen Leiste einer Seite hinzu. Es erscheint, während der Assistent zuhört,
   nachdenkt oder antwortet.

## Auf dem Bildschirm

Obere Leiste gedrückt halten, dann **Einstellungen**, **Plugins**, **Sprachassistent plus**:

- **Aktivierungswort**: ob der Bildschirm auf seine Aktivierungsphrase hört. Aus fragt ein Tipp auf die Kachel trotzdem.
- **Aktivierungsphrase**: Okay Nabu, Hey Jarvis, Hey Mycroft, Alexa oder Hey Womo. Home Assistant zeigt beim Gerät
  auch sein eigenes **Aktivierungswort**; stellst du das um, folgt die Aktivierungsphrase von selbst.
- **Ton beim Zuhören**: ein kurzer Ton, wenn der Bildschirm zuhört.
- **Ton beim Nachdenken**: ein leiser Ton, immer wieder, während Home Assistant die Antwort sucht.
- **Popup zeigen**: ein Popup über dem Bildschirm mit dem Gehörten und der Antwort.
- **Musik fortsetzen**: Radio oder Musik, die eine Frage pausiert hat, spielen nach der Antwort weiter.
- **Jetzt fragen**: stellt sofort eine Frage.

Die Einstellungen sind auch Entitäten des Bildschirms in Home Assistant ("Wake word", "Wake phrase", "Wake sound",
"Thinking sound", "Show popup", "Resume music").

## Gut zu wissen

- Gemacht für das CrowPanel Advanced 10.1 ESP32-P4, auf dem das Original mit Mikrofon und Lautsprecher läuft.
- Hey Womo ist ein eigenes Modell, trainiert mit [microWakeWord](https://github.com/OHF-Voice/micro-wake-word) auf
  deutschen Piper-Stimmen; es erkennt eventuell etwas weniger sicher als die Modelle von ESPHome. Die Dateien liegen
  in `models/`.
- Ein echter Amazon Echo im selben Raum reagiert auch auf Alexa: Wähle dann eine andere Aktivierungsphrase.
- Mit Speech-to-Phrase versteht Assist feste Sätze (Licht schalten, Heizung stellen, die Uhrzeit), mit Whisper oder
  Home Assistant Cloud auch freie Sätze.

## Datenschutz

Das Aktivierungswort erkennt der Bildschirm selbst; bis es gehört wurde oder du die Kachel antippst, verlässt nichts den
Bildschirm. Danach geht die Frage an dein Home Assistant und an die Sprach- und Gesprächsdienste seiner Pipeline.

## Ein Hobbyprojekt

Ich mache dieses Plugin in meiner Freizeit, privat und nicht für Geld, und teile es kostenlos als Open Source unter der
[MIT-Lizenz](LICENSE). Es bleibt kostenlos: Es gibt keine bezahlte Version, keine bezahlten Funktionen und keinen
bezahlten Support.

Fehlermeldungen und Ideen sind willkommen. Bitte bedenke dabei:

- Es gibt keinen Support und keine zugesagte Antwortzeit. Ich antworte, wenn ich Zeit habe, und das kann Tage oder
  Wochen dauern.
- Nicht jeder Wunsch wird umgesetzt. Ich baue ein, was zum Plugin passt und was ich auf Dauer pflegen kann.
- Pull Requests sind willkommen. Für eine größere Änderung öffne bitte zuerst ein Issue, damit wir uns über den Weg
  einig werden.

### Keine Gewährleistung, keine Haftung

Das Plugin wird so bereitgestellt, wie es ist, ohne Gewährleistung und ohne zugesagten Support, Updates oder
Fehlerbehebungen. Du nutzt es auf eigenes Risiko. Soweit gesetzlich zulässig, hafte ich nicht für Schäden oder
Datenverlust durch seine Nutzung. Die vollständigen Bedingungen stehen in der [MIT-Lizenz](LICENSE).

### Spendier mir einen Kaffee

Wenn dir das Plugin nützt und du Danke sagen möchtest, kannst du mir einen Kaffee spendieren. Das ist ganz freiwillig:
ein Dankeschön, keine Bezahlung. Es kauft keinen Support, keine Funktion und keine Antwortzeit, und das Plugin ist für
alle gleich, ob sie etwas geben oder nicht.

[![Buy me a coffee](https://img.buymeacoffee.com/button-api/?text=Buy%20me%20a%20coffee&emoji=%E2%98%95&slug=kuehnhackel&button_colour=FFDD00&font_colour=000000&font_family=Cookie&outline_colour=000000&coffee_colour=ffffff)](https://buymeacoffee.com/kuehnhackel)

☕ [buymeacoffee.com/kuehnhackel](https://buymeacoffee.com/kuehnhackel)
