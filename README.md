# local-chatgpt

Local ChatGPT-style assistant built with Chainlit and Ollama.

This project runs a simple conversational UI in the browser using Chainlit, sends prompts to a local Ollama model (`phi3`), and streams responses back character-by-character.

## Current Features

- Local chat interface powered by Chainlit.
- Session-based conversation memory for the current chat.
- System prompt initialized at chat start.
- Welcome/start message with visible streaming effect.
- Assistant response streaming in the UI.

## Project Structure

- `main.py`: Core Chainlit application logic.
- `pyproject.toml`: Project metadata and dependencies.
- `chainlit.md`: Chainlit welcome screen content.
- `README.md`: Project documentation.

## Requirements

- Python 3.12+
- Ollama installed and running locally
- A pulled Ollama model named `phi3`

## Install

### Option 1: Using `uv` (recommended)

```bash
uv sync
```

### Option 2: Using `pip`

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -U pip
pip install chainlit ollama
```

## Ollama Setup

Make sure Ollama is running and the model exists:

```bash
ollama pull phi3
ollama list
```

## Run the App

From the project root:

```bash
chainlit run main.py -w
```

Then open the local URL shown in the terminal.

## How It Works

1. `@cl.on_chat_start` initializes session history with a system message.
2. A welcome message is streamed token-by-token.
3. `@cl.on_message` receives user input.
4. `ollama.chat(...)` is called with the accumulated message history.
5. Assistant output is streamed back to the UI.

## Notes

- The configured model is currently `phi3` in `main.py`.
- Conversation memory is stored in Chainlit user session state.
- Web search/tool-calling is not enabled in the current code.

## Troubleshooting

- If responses fail, verify Ollama is running.
- If model is missing, run `ollama pull phi3`.
- If Chainlit command is not found, ensure your environment is activated and dependencies are installed.

## Next Improvements (Optional)

- Add model selection from the UI.
- Add web search tool-calling for time-sensitive queries.
- Add error handling for Ollama connection failures.
- Add chat reset and export features.
