import os
import openai
import logging
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

def get_chatbot_response(text: str, history: List[Dict[str, Any]]) -> str:
    """Generates a chatbot response using OpenAI API given the text and prior history."""
    try:
        messages = [{"role": "system", "content": "You are a helpful, conversational assistant who provides well formatted markdown answers."}]
        
        # Append previous conversation history
        for msg in history:
            messages.append({"role": msg.get("role", "user"), "content": msg.get("content", "")})
            
        # Append the new user text
        messages.append({"role": "user", "content": text})

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=messages
        )
        return response.choices[0].message['content'].strip()
    except Exception as e:
        # Fallback response so the app still works even if the API fails
        logging.error(f"OpenAI API Error: {str(e)}")
        return f"This is a simulated response because the OpenAI API is currently unavailable. You said: '{text}'"