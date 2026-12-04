# Changelog

## 0.3.1
- Hey Womo is stricter: it must be 97 % sure over a slightly longer stretch of sound, so "Hallo hallo" should no longer
  wakes it. Say "Hey Womo" clearly; if it now misses you too often, tell us.

## 0.3.0
- Hey Womo is trained anew, now also with German speech it must not answer to: everyday sentences, radio talk and
  words that sound alike (Hallo, Womo alone, Hey Momo). It reacts far less to the radio and to talk in the room.

## 0.2.2
- Wake phrase follows Home Assistant's own Wake word setting of the device: change it there, and the screen's setting and
  the tile follow. The tile always says the phrase that really listens.
- In the editor the tile's example says "Say your wake phrase" instead of Okay Nabu.

## 0.2.1
- Hey Womo answers less to the radio: it must be surer (95 % instead of 85 %) and hear the phrase a little longer.
  Say it clearly; if it now misses you too often, tell us.

## 0.2.0
- A fifth wake phrase, Hey Womo: a model of its own, trained on German voices. Choose it under Wake phrase.
- The build fetches the model from this plugin's GitHub repository, so it needs the internet once.

## 0.1.0
- First version, made from Tessera's Voice assistant 0.4.0 (MaxGramser): a fourth wake phrase, Alexa; German texts on
  the screen and in the app; and a new setting, Resume music: music or radio that a question paused plays on once the
  answer was spoken.
- Use it instead of the Voice assistant, not beside it: remove that one from the screen first.
