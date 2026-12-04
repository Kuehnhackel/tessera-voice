# „Hey Womo“ neu trainieren – mit deutschen Gegenbeispielen

Das erste Modell nahm fast jedes deutsche Wort („Hallo“, „Womo“ allein) als Aktivierungswort: Es kannte deutsche
Sprache nur als „Hey Womo“, die Gegenbeispiele des Notizbuchs sind englisch. Dieser Durchlauf bringt ihm bei, worauf es
**nicht** hören soll: normale deutsche Sätze, Radio-Ansagen und ähnlich klingende Wörter, gesprochen von denselben
deutschen Stimmen.

Notizbuch: https://colab.research.google.com/github/pafernanr/custom-microwakeword-training-colab/blob/main/custom_microwakeword_training.ipynb

## 0. Frisch anfangen

**Laufzeit → Laufzeit trennen und löschen**, dann **Laufzeit → Laufzeittyp ändern → T4 GPU**.

## 1. Zelle 1: diese Einstellungen

```python
CONFIG = {
    'WAKE_WORD_NAME': 'hey_womo_v2',
    'CLIP_DURATION_MS': 1800,
    'PROBABILITY_CUTOFF': 0.85,

    'TEST_VARIANTS': ['hey womo', 'hei womo', 'hey wohmo', 'hey, womo'],
    'SAMPLES_PER_COMBO': 400,

    'LANGUAGE': 'de_DE',
    'VOICE_QUALITY': 'medium',

    'NEGATIVE_CLASS_WEIGHT': 20,
    'TRAINING_STEPS': 20000,
    'EVAL_STEP_INTERVAL': 2000,

    'USE_DINNER_PARTY_EVAL': False,
}
```

## 2. Zellen 2 bis 8 wie beim ersten Mal

(Installation, Patch, Stimmen, Anhören, Auswahl, Aufnahmen, Geräusche, Spektrogramme.)

## 3. NEUE Zelle A – nach Zelle 8 („Generate spectrogram features“) einfügen

Maus unter Zelle 8 → **+ Code** → diesen Block hineinkopieren → ▶. Dauert etwa 10–20 Minuten.

```python
# Cell A: German negatives - everyday German, radio talk and words that sound like the wake word,
# spoken by the same German Piper voices, turned into features the model must NOT answer to.
import os, json, wave, random
import numpy as np, scipy.io.wavfile, scipy.signal
from piper import PiperVoice
try:
    from piper import SynthesisConfig
except ImportError:
    SynthesisConfig = None

TEXTS = """
hey
hallo
womo
wo
hallo womo
hey momo
hey mama
hey oma
hey omo
hey du
hey wo bist du
hey wolfgang
heimo
heimweh
homo sapiens
wohnmobil
mit dem wohnmobil
das womo steht draußen
wo mögen wir hin
wo ist mein handy
hey was machst du
hallo wie geht es dir
hallo zusammen
komm mal her
na wie war dein tag
okay
ja genau
nein danke
vielleicht morgen
wir fahren morgen nach norden
wie spät ist es eigentlich
mach mal das licht an
das wetter wird schön
es regnet schon wieder
hast du die schlüssel gesehen
der kaffee ist fertig
wir brauchen noch milch und brot
wann sind wir da
links abbiegen
an der nächsten kreuzung rechts
der campingplatz ist voll
wo ist der nächste stellplatz
morgen geht es weiter an die ostsee
hey wie geht es
hey leute
hey schatz
hey komm mal
oh wow
wow
wohnung
wovon redest du
womit fangen wir an
worüber lachst du
momentan
moment mal
mojo
homeoffice
emma
hey emma
hey hoppe
hey ho
hey ho let's go
he wo
hey wie bitte
hallo welt
guten morgen
guten abend
gute nacht
schönen tag noch
bis später
tschüss
und jetzt das wetter
hier ist ndr zwei
die nachrichten um zwölf uhr
der verkehr in norddeutschland
auf der a sieben staut es sich
das war der neue song von
gleich geht es weiter mit musik
bleiben sie dran
die temperaturen liegen bei zwanzig grad
im norden zieht ein gewitter auf
sie hören radio
und hier kommt alex
das ist ja ein ding
hey das ist ja toll
weißt du was
was meinst du dazu
hörst du mich
wo wohnst du
wo kommst du her
mo mo
womöglich
wohl
woher
wobei
hey bo
hey jo
hey joe
hey so
hey no
hey toto
hey lolo
hey robo
hey domo
hey nemo
nemo
memo
mama
oma und opa
emo
dimo
hallo nemo
hey hallo
na du
schau mal
gib mir mal das
wir grillen heute abend
die sonne scheint
das wasser ist noch kalt
der hund muss raus
hey wir sind gleich da
noch zwanzig kilometer
tank ist fast leer
""".strip().splitlines()

with open('/content/config.json') as f:
    CONFIG = json.load(f)
OUT = '/content/german_negatives'
os.makedirs(OUT, exist_ok=True)
random.seed(7)

def speak(voice, text, path, speed, speaker):
    with wave.open(path, 'wb') as w:
        if hasattr(voice, 'synthesize_wav'):  # piper-tts 1.3 and later
            cfg = SynthesisConfig(length_scale=speed, speaker_id=speaker) if SynthesisConfig else None
            voice.synthesize_wav(text, w, syn_config=cfg)
        else:                                 # piper-tts 1.2
            voice.synthesize(text, w, length_scale=speed, speaker_id=speaker)

n = 0
for name in CONFIG['VOICES']:
    voice = PiperVoice.load(f'/content/{name}.onnx')
    speakers = getattr(voice.config, 'num_speakers', 1) or 1
    rate = voice.config.sample_rate
    for text in TEXTS:
        for speed in (0.8, 1.0, 1.25):
            speaker = random.randrange(speakers) if speakers > 1 else None
            raw = f'{OUT}/raw.wav'
            speak(voice, text, raw, speed, speaker)
            sr, data = scipy.io.wavfile.read(raw)
            data = scipy.signal.resample_poly(data.astype(np.float32), 16000, sr)
            scipy.io.wavfile.write(f'{OUT}/{n}.wav', 16000, np.clip(data, -32768, 32767).astype(np.int16))
            n += 1
os.remove(f'{OUT}/raw.wav')
print(f'German negatives: {n} clips')

# The same features as the wake word's (Cell 8), into german_negative_features/<split>/german_mmap.
from microwakeword.audio.augmentation import Augmentation
from microwakeword.audio.clips import Clips
from microwakeword.audio.spectrograms import SpectrogramGeneration
from mmap_ninja.ragged import RaggedMmap

clips = Clips(input_directory=OUT, file_pattern='*.wav', max_clip_duration_s=None, remove_silence=False,
              random_split_seed=10, split_count=0.1)
augmenter = Augmentation(
    augmentation_duration_s=3.2,
    augmentation_probabilities={'SevenBandParametricEQ': 0.1, 'TanhDistortion': 0.1, 'PitchShift': 0.1,
                                'BandStopFilter': 0.1, 'AddColorNoise': 0.1, 'AddBackgroundNoise': 0.75,
                                'Gain': 1.0, 'RIR': 0.5},
    impulse_paths=['mit_rirs'], background_paths=['fma_16k', 'audioset_16k'],
    background_min_snr_db=-5, background_max_snr_db=10, min_jitter_s=0.195, max_jitter_s=0.205)
for split, name in (('training', 'train'), ('validation', 'validation'), ('testing', 'test')):
    out_dir = os.path.join('german_negative_features', split)
    os.makedirs(out_dir, exist_ok=True)
    spectrograms = SpectrogramGeneration(clips=clips, augmenter=augmenter,
                                         slide_frames=1 if split == 'testing' else 10, step_ms=10)
    RaggedMmap.from_generator(out_dir=os.path.join(out_dir, 'german_mmap'),
                              sample_generator=spectrograms.spectrogram_generator(
                                  split=name, repeat=3 if split == 'training' else 1),
                              batch_size=100, verbose=True)
print('German negative features ready')
```

## 4. Zellen 9 und 10 wie beim ersten Mal

## 5. NEUE Zelle B – nach Zelle 10 („Training config“) einfügen

```python
# Cell B: the German negatives into the training, weighed heavier than the English ones.
import yaml
with open('training_parameters.yaml') as f:
    cfg = yaml.safe_load(f)
cfg['features'] = [x for x in cfg['features'] if x['features_dir'] != 'german_negative_features']
cfg['features'].append({'features_dir': 'german_negative_features', 'sampling_weight': 8.0,
                        'penalty_weight': 2.0, 'truth': False, 'truncation_strategy': 'random',
                        'type': 'mmap'})
with open('training_parameters.yaml', 'w') as f:
    yaml.dump(cfg, f)
print([x['features_dir'] for x in cfg['features']])
```

Am Ende muss `german_negative_features` in der Liste stehen.

## 6. Zelle 11 (Training) und 12 (Download)

Das Training dauert jetzt etwa **40 Minuten** (doppelt so viele Schritte). Danach lädt Zelle 12 die `.tflite`
herunter: in `E:\Claude_AI\tessera-voice\models\` legen. **Bitte das Ende der Ausgabe von Zelle 11 als Screenshot**
(die Testwerte: *recall*, *false accepts per hour*).

## Wenn etwas schiefgeht

- Zelle A meldet einen Fehler bei `PiperVoice` oder `synthesize`: Screenshot der letzten Zeilen schicken.
- „Out of memory“ in Zelle 11: in Zelle B `sampling_weight` auf 5.0 senken, Zelle B und 11 erneut starten.
