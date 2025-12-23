import pyttsx3
import os

class TTSEngine:
    """
    Offline Text-to-Speech Engine using pyttsx3
    """

    def __init__(self):
        try:
            self.engine = pyttsx3.init()
        except Exception as e:
            raise RuntimeError(f"TTS initialization failed: {e}")

    def save_audio(self, text_chunks: list, output_path: str, speed_rate: int = 150):
        if not text_chunks:
            return False, "No text provided."

        try:
            self.engine.setProperty('rate', speed_rate)
            self.engine.setProperty('volume', 1.0)

            voices = self.engine.getProperty('voices')
            if voices:
                self.engine.setProperty('voice', voices[0].id)

            full_text = " ".join(text_chunks)
            os.makedirs(os.path.dirname(output_path), exist_ok=True)

            self.engine.save_to_file(full_text, output_path)
            self.engine.runAndWait()

            return True, "Conversion successful"

        except Exception as e:
            return False, str(e)


if __name__ == "__main__":
    engine = TTSEngine()
    success, msg = engine.save_audio(
        ["Hello world.", "PDF to audio works."],
        "output_audio/test.mp3"
    )
    print(msg)
