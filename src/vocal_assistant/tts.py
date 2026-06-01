import pyttsx3


class TextToSpeech:
    def __init__(self, rate: int = 150):
        self.rate = rate

    def say(self, text: str):
        engine = pyttsx3.init()
        engine.setProperty("rate", self.rate)
        engine.say(text)
        engine.runAndWait()
