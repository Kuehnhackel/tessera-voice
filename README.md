# Voice assistant plus

Tessera's own [Voice assistant](https://github.com/MaxGramser/tessera-plugins/tree/main/plugins/voice_assist) by
MaxGramser, with three things added:

- two more wake phrases, **Alexa** and **Hey Womo** (a German one of its own, "Womo" for camper), beside Okay Nabu,
  Hey Jarvis and Hey Mycroft;
- **German** words on the screen and in the app;
- **Resume music**: the radio or music that a question paused plays on once the answer was spoken.

Everything else is the original's. Talk to Home Assistant's Assist from the screen: the screen listens for a wake
phrase on its own, and only then sends what you say to Home Assistant; the answer comes from the screen's speaker.

Speech to text, the conversation and text to speech are whatever your Home Assistant uses for Assist: its own
conversation agent with Whisper and Piper, Home Assistant Cloud, or an AI such as OpenAI or Claude. The screen is a
voice satellite in Home Assistant, in the area you give it.

## What you need

- A screen with a microphone and a speaker: a board that brings them (the reTerminal D1001) or a plugin that does.
- An Assist pipeline in Home Assistant (Settings, Voice assistants) with speech to text and text to speech.

## Set up

1. If the screen has Tessera's **Voice assistant**, remove it first: the two cannot be on one screen.
2. In Tessera, add **Voice assistant plus** to the screen, from the Plugins page or by this repository's link. The
   screen builds once with it.
3. In Home Assistant, open the screen's device (Settings, Devices) and choose its Assist pipeline under
   **Assist pipeline**, if it is not the preferred one.
4. Put the tile **Assistant** on a page: it says what the assistant does, and a tap asks a question without the wake
   phrase, or stops one.
5. Optional: add **Assistant** to a page's top bar (Top bar, Add, From plugins). It shows while the assistant listens,
   thinks or answers.

## On the screen

Hold the top bar, then **Settings**, **Plugins**, **Voice assistant plus**:

- **Wake word**: whether the screen listens for its wake phrase. Off, a tap on the tile still asks.
- **Wake phrase**: Okay Nabu, Hey Jarvis, Hey Mycroft, Alexa or Hey Womo. Home Assistant shows the device's own
  **Wake word** setting too; when you change that one, Wake phrase follows it.
- **Wake sound**: a short sound when the screen starts to listen, after the wake phrase or a tap.
- **Thinking sound**: a soft sound, again and again, while Home Assistant works out the answer.
- **Show popup**: a popup over the screen while it listens, thinks and answers (on unless you turn it off). See below.
- **Resume music**: music or radio that a question paused plays on once the answer was spoken (on unless you turn it
  off).
- **Ask now**: asks a question at once.

The settings are entities of the screen in Home Assistant too ("Wake word", "Wake phrase", "Wake sound", "Thinking
sound", "Show popup", "Resume music"), and the editor shows them in the plugin's details on the screen's Plugins tab. The screen's own **Microphone** switch, on a board that has one,
silences it for the assistant as well.

## The popup

As soon as the screen hears its wake phrase, or you tap the tile, a popup comes over the screen, also when the screen
was dark or asleep. Rings ripple out of the microphone while it listens, an arc turns while Home Assistant thinks, and
under them comes what it heard and then the answer, word by word as the speaker says it; a long answer shows its last
lines. The popup stays 30 seconds after the answer so you can read it again. Its close key, a tap on it or a tap beside
it closes it sooner; while a question goes on, a tap on the popup stops it. It needs Tessera with plugin API 0.18.

The words of the answer come all at once from Home Assistant, at the end of its answer: Home Assistant does not send
an answer in pieces to an ESPHome screen while it is being written. The popup shows them at the pace of speech, in
step with the speaker.

## The sounds

They are two files in `components/voice_plus/sounds/`: `wake.wav` and `thinking.wav` (the screen plays it again as
soon as it ends, so its length sets the rhythm). Each is a WAV file of 16-bit samples, mono, at 48 kHz like the screen's speaker. A plugin of your
own made from this one can swap them; the build says so when a file is not such a WAV.

## Privacy

The wake phrase is recognised on the screen itself; nothing leaves the screen until it is heard or you tap the tile.
After that the question goes to your Home Assistant and on to whatever speech and conversation services its pipeline
uses.

## Good to know

- Made for the CrowPanel Advanced 10.1 ESP32-P4, where the original runs with its microphone and speaker.
- Hey Womo is a model of its own, trained with [microWakeWord](https://github.com/OHF-Voice/micro-wake-word) on
  German voices made by Piper; it may answer less surely than ESPHome's own models. Its files are in `models/`.
- A real Amazon Echo in the same room also answers to Alexa: choose another wake phrase there.
- With Home Assistant's Speech-to-Phrase, Assist understands fixed sentences (switch a light, set the heating, the
  time); with Whisper or Home Assistant Cloud, free sentences too.

## A hobby project

I make this plugin in my spare time, privately and not for money, and share it free as open source under the
[MIT License](LICENSE). It stays free: there is no paid version, no paid feature and no paid support.

Bug reports and ideas are welcome. Please keep in mind:

- There is no support and no promised response time. I answer when I can, and that may take days or weeks.
- Not every wish gets built. I add what fits the plugin and what I can keep working for a long time.
- Pull requests are welcome. For a larger change, please open an issue first, so we can agree on the way.

### No warranty, no liability

The plugin comes "as is", without any warranty and without promised support, updates or fixes. You use it at your own
risk. As far as the law allows, I am not liable for any damage or loss of data from using it. The full terms are in
the [MIT License](LICENSE).

### Buy me a coffee

If the plugin is useful to you and you would like to say thank you, you can buy me a coffee. It is entirely voluntary:
a thank-you, not a payment. It buys no support, no feature and no response time, and the plugin is the same for
everyone, whether they give or not.

[![Buy me a coffee](https://img.buymeacoffee.com/button-api/?text=Buy%20me%20a%20coffee&emoji=%E2%98%95&slug=kuehnhackel&button_colour=FFDD00&font_colour=000000&font_family=Cookie&outline_colour=000000&coffee_colour=ffffff)](https://buymeacoffee.com/kuehnhackel)

☕ [buymeacoffee.com/kuehnhackel](https://buymeacoffee.com/kuehnhackel)
