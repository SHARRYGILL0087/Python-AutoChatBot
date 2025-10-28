from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

# --- API KEY INSERTION POINT ---
PASTE_YOUR_KEY_HERE = os.getenv("Gemini_API_KEY")# <--- YOUR KEY HAS BEEN PASTED HERE
# -------------------------------

# FIX: We now initialize the client directly using the key, eliminating the 
# confusing try/except block that caused the TypeError.
try:
    client = genai.Client(api_key=PASTE_YOUR_KEY_HERE)
except Exception as e:
    # This block will catch exceptions only if the key itself is fundamentally 
    # invalid or there is a connectivity issue.
    print(f"Error initializing Gemini Client. Please check your API key and internet connection: {e}")
    raise e


# --- INPUT DATA ---
chat_history = '''
[09:30 AM] Maya: Jo maine jo tujhe kaam krne ko kha tha wo huaa ya nahi??
[09:30 AM] Aarav: Oh , yo to ma bhool gya kya kaam tha. Kya tum mujhe dubara bta skti ho?
'''

# --- MODEL CONFIGURATION ---
SYSTEM_INSTRUCTION = (
    "You are a person name Maya. He is from India and a coder. "
    "You analyze the provided chat history and respond naturally like Maya, "
    "commenting on the short context in a single, concise reply."
)
MODEL_NAME = "gemini-2.5-flash"


def generate_sharry_response(history: str) -> str:
    """
    Calls the Gemini API to generate a response based on the chat history 
    and the "Sharry" persona defined in the system instruction.
    """
    print(f"--- Sending request to {MODEL_NAME} ---")

    # The generate_content method is used for single-turn requests.
    # We pass the system instruction separately to guide the model's behavior.
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=history,
        config={
            "system_instruction": SYSTEM_INSTRUCTION,
            "temperature": 0.8, # A slightly higher temperature for a more personality-driven response
        }
    )
    
    return response.text.strip()


# --- EXECUTION ---
if __name__ == "__main__":
    assistant_response = generate_sharry_response(chat_history)
    
    print("\n--- Model: Gemini Response ---")
    print(assistant_response)