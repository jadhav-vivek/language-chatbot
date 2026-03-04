# Language Chatbot 🌍🤖

A Flask-based multilingual chatbot that automatically translates user input to English, processes it using OpenAI's GPT-3.5 model, and translates the AI's response back to the user's original language (or any target language they choose).

## Features
- **Auto-Language Detection**: Detects the language of the user's input automatically using `langdetect`.
- **Seamless Translation**: Translates queries to English before sending them to the AI, and translates the exact response back to the original language using `deep-translator`.
- **OpenAI Integration**: Powered by OpenAI's `gpt-3.5-turbo` for contextual and high-quality conversational responses.
- **REST API Endpoint**: Exposes a clean `/chat` JSON endpoint for frontend interactions.
- **Context Awareness**: Maintains conversation history to provide relevant responses.

## Prerequisites
- **Python 3.8+**
- An **OpenAI API Key**

## Installation

1. **Clone the repository** (or download the source code):
   ```bash
   git clone https://github.com/yourusername/language_chatbot.git
   cd language_chatbot
   ```

2. **Create and activate a virtual environment** (recommended):
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up the Environment Variables**:
   Create a `.env` file in the root directory and add your OpenAI API Key:
   ```env
   OPENAI_API_KEY=your_actual_api_key_here
   ```

## Running the Application

Start the Flask server:
```bash
python app.py
```

Open your web browser and navigate to:
`http://127.0.0.1:5000`

## API Usage

The backend exposes a single POST endpoint `/chat` which accepts JSON payloads:

### Request Format
```json
POST /chat
{
  "message": "Hola, ¿cómo estás?",
  "target_lang": "auto",
  "history": [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hi there! How can I help you?"}
  ]
}
```

### Parameters
- `message` *(string, required)*: The text input from the user.
- `target_lang` *(string, optional)*: Keep as `"auto"` to reply in the detected source language, or specify a specific language code (e.g., `"es"` for Spanish).
- `history` *(list, optional)*: A list of dictionaries representing the chat history context.

### Response Format
```json
{
  "language": "es",
  "response": "¡Hola! Estoy funcionado como un asistente simulado ahora mismo. ¿En qué te puedo ayudar?"
}
```

## Technologies Used
- Backend: **Flask**, **Python**
- APIs: **OpenAI** (`gpt-3.5-turbo`)
- Translation: **deep-translator**, **langdetect**
- Frontend: HTML/CSS/JS (inside templates and static folders)
