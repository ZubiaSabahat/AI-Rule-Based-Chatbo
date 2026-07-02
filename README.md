# Nexora — Rule-Based AI Chatbot

Nexora is a terminal-based, rule-based AI chatbot built in Python. It answers questions about AI, Machine Learning, Python, and general chatbot concepts using a structured if-elif rule engine, without relying on any external AI models or APIs.

## Features

- **IPO Architecture** — follows a clean Input → Process → Output flow for every conversation turn.
- **Rule-Based Engine** — every response comes from a fixed if-elif rule, so answers are predictable and easy to trace.
- **Slang Normalization** — understands common short-forms and casual phrasing, such as `hru`, `wassup`, `idk`, and `thx`, and converts them into their full form before processing.
- **Fuzzy Matching** — if the exact phrase isn't recognized, the bot looks for the closest known intent based on shared keywords, so minor variations in wording still get a relevant answer.
- **Multi-turn Context Memory** — remembers the last topic discussed, so follow-up phrases like "tell me more" or "go on" continue the previous answer.
- **Session Analytics** — tracks total messages, how many were successfully matched, how many fell back to a default response, and how much slang was used during the session.
- **Typing Simulation** — responses are printed character by character with color, giving the terminal output a more natural, conversational feel.

## How to Run

Make sure Python 3.8 or later is installed, then run:

    python chatbot.py

No installation of external packages is needed — see `requirements.txt` for details.

## Example Conversation

    You  -> hi
    Bot -> Hi there! Ask me anything about AI, Python, or tech.

    You  -> how r u
      [Normalized: 'how r u' -> 'how are you']
    Bot -> I am doing good, what about you?

    You  -> i am fine
    Bot -> Glad you're doing well! How can I help you today?

## Built-in Commands

| Command | Action |
|---|---|
| `help` | Shows a list of available topics you can ask about |
| `stats` | Displays session analytics (messages, matches, fallbacks, slang usage) |
| `bye` / `exit` / `quit` | Ends the session and shows a final summary |

## Topics Covered

- Artificial Intelligence, Machine Learning, Deep Learning, NLP, Data Science
- Python programming, Neural Networks, Chatbots, the IPO Model, and Rule-Based Systems

## Tech Stack

- **Language:** Python 3.8+
- **Dependencies:** None — built entirely with Python's standard library (`time`, `random`, `sys`, `datetime`)

## Author

**Zubia Sabahat**
Computer Science Student