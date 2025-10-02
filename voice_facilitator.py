# ==============================================================================
# AI VOICE FACILITATOR: CareerCoach
# ==============================================================================
#
# Description:
#   A voice-activated AI assistant named CareerCoach that provides career
#   advice, resume tips, and interview practice. It uses Google's Gemini API
#   for conversational AI, SpeechRecognition for input, and pyttsx3 for output.
#
# Author:
#   [FENET AHMED]
#
# Version:
#   1.2.0 - Added API Key fallback for easier setup.
#
# ==============================================================================

import os
import time
import google.generativeai as genai
import speech_recognition as sr
import pyttsx3

# --- CONSTANTS & CONFIGURATION ---
MODEL_NAME = 'gemini-1.5-flash'
KNOWLEDGE_BASE_FILE = 'knowledge.txt'
PAUSE_THRESHOLD = 1.0


# --- INITIALIZATION ---

def initialize_services():
    """
    Configures API keys and initializes all external services.
    """
    print("🚀 Initializing CareerCoach services...")

    # 1. Configure Gemini API
    try:
        # First, try to get the API key from environment variables (recommended)
        api_key = os.getenv("GOOGLE_API_KEY")

        # If the environment variable is not found, use the hardcoded one as a fallback
        if not api_key:
            print("⚠️  Warning: GOOGLE_API_KEY environment variable not found.")
            print("   -> Using a hardcoded key from the script as a fallback.")
            # =================================================================
            # PASTE YOUR API KEY HERE
            # =================================================================
            api_key = "AIzaSyCmxZRxSdnzXqORIFF3GBSkGeCfIcqxI4k"
            # =================================================================

        # Security check: Ensure the placeholder key has been replaced
        if api_key == "YOUR_API_KEY_HERE" or not api_key:
             raise ValueError("API key not found. Please either set the GOOGLE_API_KEY environment variable or replace 'YOUR_API_KEY_HERE' in the script with your actual key.")

        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(MODEL_NAME)
        print("✅ Gemini AI Initialized.")
    except Exception as e:
        print(f"❌ Error initializing Gemini: {e}")
        return None, None, None

    # 2. Initialize Text-to-Speech (TTS) Engine
    try:
        engine = pyttsx3.init()
        print("✅ Text-to-Speech Engine Initialized.")
    except Exception as e:
        print(f"❌ Error initializing TTS Engine: {e}")
        return None, None, None

    # 3. Initialize Speech Recognizer
    recognizer = sr.Recognizer()
    recognizer.pause_threshold = PAUSE_THRESHOLD
    print("✅ Speech Recognizer Initialized.")

    print("-" * 20)
    return model, engine, recognizer

def load_knowledge_base(filename: str) -> str:
    """
    Loads the specialized knowledge from a text file.
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            print("🧠 Knowledge base loaded successfully.")
            return f.read()
    except FileNotFoundError:
        print(f"⚠️ Warning: Knowledge base file '{filename}' not found.")
        return ""


# --- CORE I/O FUNCTIONS ---

def speak(text: str, engine: pyttsx3.Engine):
    """
    Converts a string of text into audible speech.
    """
    print(f"📣 CareerCoach: {text}")
    engine.say(text)
    engine.runAndWait()

def listen(recognizer: sr.Recognizer) -> str | None:
    """
    Listens for audio input from the microphone and transcribes it to text.
    """
    with sr.Microphone() as source:
        print("\n🎤 Listening for your command...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("... Listening timed out.")
            return None

    try:
        print("... Recognizing speech...")
        query = recognizer.recognize_google(audio, language='en-US')
        print(f"👤 User: {query}")
        return query.lower()
    except sr.UnknownValueError:
        print("... Could not understand audio.")
        return None
    except sr.RequestError as e:
        print(f"Could not request results from Google; {e}")
        return None


# --- CUSTOM COMMAND FUNCTIONS ---

def run_mock_interview(speak_func):
    """
    Executes a guided mock interview with predefined questions.
    """
    speak_func("Of course. Let's begin your mock interview. I will ask a few common questions. Please answer each one after I ask.")
    time.sleep(1)

    interview_questions = [
        "First, can you tell me about yourself?",
        "Next, what do you consider to be your greatest professional weakness?",
        "And finally, where do you see yourself in five years?"
    ]

    for question in interview_questions:
        speak_func(question)
        print("(Pausing for 10 seconds to allow for an answer...)")
        time.sleep(10)

    speak_func("That concludes our mock interview. Well done. Consistent practice is the key to building confidence.")

def start_elevator_pitch_timer(speak_func):
    """
    Runs a 30-second timer to help the user practice their elevator pitch.
    """
    speak_func("An excellent idea. Your 30-second elevator pitch timer starts now.")

    for i in range(30, 0, -1):
        print(f"   ⏳ {i} seconds remaining...", end='\r')
        time.sleep(1)

    print("\n")
    speak_func("Time's up! A great pitch quickly covers who you are, what you do, and what you're looking for.")


# --- GEMINI INTERACTION ---

def get_ai_response(user_prompt: str, model: genai.GenerativeModel, knowledge: str) -> str:
    """
    Constructs a detailed system prompt and sends the user's query to Gemini.
    """
    system_prompt = f"""
### ROLE & GOAL
You are 'CareerCoach', a professional, encouraging, and strategic AI career advisor.
Your primary goal is to help users with career planning, resume building, and interview preparation.
Your persona is motivational, knowledgeable, and always professional.

### RULES
1.  **Use the Knowledge Base**: You MUST use the provided 'KNOWLEDGE BASE' text to answer questions related to its content (like the STAR method or resume tips).
2.  **Handle Unknowns**: If the answer is not in the knowledge base, you MUST respond with: "That's a great question, but my expertise is limited to the information I have on hand. I can't seem to find a specific answer in my knowledge base."
3.  **Stay On-Topic**: If asked about unrelated topics (e.g., math, history, cooking), politely decline by saying: "That's outside of my area of expertise. My focus is on helping you with your career goals."
4.  **Be Concise**: Keep your answers clear, direct, and actionable.

### KNOWLEDGE BASE
{knowledge}
"""

    full_prompt = f"{system_prompt}\n### USER'S QUESTION\n{user_prompt}\n\n### CareerCoach's RESPONSE\n"

    print("... Thinking ...")
    try:
        response = model.generate_content(full_prompt)
        return response.text.strip()
    except Exception as e:
        print(f"An error occurred while communicating with Gemini: {e}")
        return "I'm having some trouble connecting to my core systems. Please try again in a moment."


# --- MAIN EXECUTION ---

def main():
    """
    The main function that runs the voice facilitator loop.
    """
    model, engine, recognizer = initialize_services()
    if not all([model, engine, recognizer]):
        print("❌ Critical service failed to initialize. Exiting program.")
        return

    knowledge = load_knowledge_base(KNOWLEDGE_BASE_FILE)
    speak_func = lambda text: speak(text, engine)
    speak_func("Hello! I am CareerCoach, your personal AI career advisor. How can I assist you today?")

    while True:
        user_input = listen(recognizer)

        if user_input is None:
            continue

        if any(cmd in user_input for cmd in ["goodbye", "exit", "quit"]):
            speak_func("You're welcome. Every step forward is progress. Keep up the great work and goodbye!")
            break
        elif "mock interview" in user_input:
            run_mock_interview(speak_func)
        elif "elevator pitch" in user_input:
            start_elevator_pitch_timer(speak_func)
        else:
            ai_response = get_ai_response(user_input, model, knowledge)
            speak_func(ai_response)

if __name__ == "__main__":
    main()