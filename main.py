

import os
import google.generativeai as genai
import pyttsx3
import speech_recognition as sr

# Initialize recognizer
recognizer = sr.Recognizer()

# Configure with API key from environment variable
genai.configure(api_key="secretkey")
# OR (from second image, hardcoded API key example)
# genai.configure(api_key="secretkey")

# Create the model
# See https://ai.google.dev/api/python/google/generativeai/GenerativeModel
generation_config = {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 64,
    "max_output_tokens": 8192,
    "response_mime_type": "text/plain",
}

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config,
    # safety_settings = Adjust safety settings
    # See https://ai.google.dev/gemini-api/docs/safety-settings
)

chat_session = model.start_chat(
    history=[
    ]
)
# Use the default microphone as audio source
with sr.Microphone() as source:
    print("Please speak now...")

    # Adjust for ambient noise
    recognizer.adjust_for_ambient_noise(source)

    # Listen for the first phrase (you can adjust timeout)
    audio = recognizer.listen(source, timeout=10)

    try:
        # Convert speech to text using Google Web Speech API
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        instruct="Talk Like Like Buddha"
        questionuser=instruct+text
        response = chat_session.send_message(questionuser)
        print(response.text)
        engine = pyttsx3.init()
        engine.say(response.text)
        engine.runAndWait()
    except sr.UnknownValueError:
        print("Sorry, could not understand audio")
    except sr.RequestError as e:
        print("Could not request results; {0}".format(e))
