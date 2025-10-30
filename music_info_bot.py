import openai
import speech_recognition as sr
import pyttsx3
import time

# ✅ Replace this key with your own if needed in future
openai.api_key = "sk-temp-key-you-should-replace"

recognizer = sr.Recognizer()
mic = sr.Microphone()
engine = pyttsx3.init()

# Set deep male voice (may vary by device)
voices = engine.getProperty('voices')
for voice in voices:
    if "male" in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break
engine.setProperty('rate', 135)  # Slower for deeper feel

def speak(text):
    engine.say(text)
    engine.runAndWait()

def get_gpt_response(prompt):
    print(f"🤖 Neo (thinking)...")
    try:
        completion = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}]
        )
        reply = completion.choices[0].message.content.strip()
        return reply
    except Exception as e:
        return f"Error from GPT: {e}"

def listen_loop():
    while True:
        print("\n🎤 Listening...")
        with mic as source:
            recognizer.adjust_for_ambient_noise(source)
            audio = recognizer.listen(source)
        try:
            query = recognizer.recognize_google(audio)
            print(f"👂 You said: {query}")
            response = get_gpt_response(query)
            print(f"🗣️ Neo says: {response}")
            speak(response)
        except sr.UnknownValueError:
            print("❌ Sorry, I didn't catch that.")
        except Exception as e:
            print(f"⚠️ Error: {e}")

if __name__ == "__main__":
    print("🔊 Neo is active. Say something...")
    listen_loop()
