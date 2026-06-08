# Import pakcages
import speech_recognition as sr
from gtts import gTTS
import pygame
import os
import tempfile
import time
import requests
import json
import msvcrt  

class SpeechProcessor:
    def __init__(self, api_key):
        self.api_key = api_key

    def listen_and_recognize(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Loading Speech-to-Text system...")
            print("Silakan berbicara...")
            audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio, language="id-ID")
            print(f"Input user: {text}")
            return text
        except sr.UnknownValueError:
            print("Maaf, tidak bisa mengenali ucapan.")
        except sr.RequestError as e:
            print(f"Permintaan ke Google Web Speech API gagal: {e}")
        return ""

    def text_to_speech(self, text):
        print("Loading Text-to-Speech system...")
        tts = gTTS(text=text, lang='id')
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
            temp_file = fp.name
            tts.save(temp_file)
        
        # Inisialisasi mixer pygame
        pygame.mixer.init()
        pygame.mixer.music.load(temp_file)
        pygame.mixer.music.play()

        # Wait playing
        while pygame.mixer.music.get_busy():
            continue
        
        # Stop speech
        pygame.mixer.music.stop()
        time.sleep(0.5)  

        # Error handling
        try:
            os.remove(temp_file)
        except PermissionError as e:
            #print(f"Kesalahan menghapus file: {e}")
            pass

    # Method prompt to openai
    def chat_with_openai(self, user_message):
        print("Loading OpenAI GPT-4o-mini...")
        url = 'https://api.openai.com/v1/chat/completions'
        data = {
            'model': 'gpt-4o-mini',
            'messages': [
                {"role": "system", "content": "Aku adalah AI personal assistant dan aku memiliki nama yaitu Unklabot. Jawab pertanyaan hanya dalam satu kalimat singkat saja. "}, # <-- This is the system message that provides context to the model
                {'role': 'user', 'content': "Pertanyaan yang harus dijawab yaitu: "+user_message}, # <-- This is the user message for which the model will generate a response
            ],
            'max_tokens': 300,
        }
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {self.api_key}',
        }

        response = requests.post(url, headers=headers, data=json.dumps(data))
        if response.status_code == 200:
            result = response.json()
            return result['choices'][0]['message']['content']
        else:
            print(f'Error: {response.status_code}, {response.text}')
            return None

    # Method generate reponse
    def respond_to_question(self, recognized_text):
        prompt_eng = "" + recognized_text
        response = self.chat_with_openai(prompt_eng)
        if response:
            print(f"Respons bot: {response}")
            self.text_to_speech(response)
        else:
            self.text_to_speech("Maaf, ada kesalahan saat menghubungi server.")

def main():
    api_key = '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'  # OpenAI API key
    processor = SpeechProcessor(api_key=api_key)
    
    print("Tekan ESC untuk keluar.")

    while True:
        # tombol ESC ditekan
        if msvcrt.kbhit() and msvcrt.getch() == b'\x1b':  # ESC key is 0x1b
            print("Keluar dari aplikasi...")
            break
        
        # Speech-to-Text (STT)
        recognized_text = processor.listen_and_recognize()

        # Answer questions
        if recognized_text:
            processor.respond_to_question(recognized_text)
        
        # wait
        time.sleep(1)

if __name__ == "__main__":
    main()
