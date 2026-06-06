# Professional Rule-Based AI Chatbot (v1.0)

## 1. Project Overview
This project is a professional, console-based rule-based AI chatbot built in Python. It demonstrates foundational software engineering concepts including control flow, decision-making, dictionary-based intent matching, modular design, and robust input sanitization.

## 2. Objectives
- Implement a continuous loop for real-time user interaction.
- Utilize dictionary-based lookup for fast intent matching.
- Demonstrate safe input parsing (avoiding `eval()` for arithmetic).
- Maintain clean, modular code following PEP8 standards.
- Provide internship-level code quality.

## 3. Features
- **Continuous Interaction**: Runs continuously until an exit command is provided.
- **Input Sanitization**: Handles whitespace and capitalization gracefully.
- **Dictionary Lookup**: Fast O(1) matching for predefined responses.
- **Command Aliases**: Understands multiple variations of commands (e.g., 'hi' maps to 'hello').
- **Safe Calculator**: Manually parses and evaluates arithmetic without using unsafe `eval()` functions. Handles division by zero and invalid inputs.
- **Date/Time Utilities**: Provides real-time date and time lookups.
- **Session Tracking**: Tracks conversation count and total session duration, presenting a summary on exit.

## 4. Architecture
1. **Startup**: Display welcome message and pick a random greeting.
2. **Input Processing**: Loop captures raw user input, sanitizes it (`lower()` & `strip()`), and checks for exit triggers.
3. **Intent Mapping**: Input is matched against command aliases to determine the primary intent.
4. **Functional Handlers**: Specific logic applied for calculators or time utilities.
5. **Dictionary Lookup**: General intents look up values in the `RESPONSES` constant.
6. **Fallback**: Unmatched inputs return a helpful default message.
7. **Termination**: Exit command terminates the loop, triggering the session summary statistics.

## 5. Technology Stack
- **Language**: Python 3.x
- **Libraries**: `datetime`, `random`, `time` (Standard Library only, zero external dependencies)

## 6. Installation
No special installation or pip packages are required. Just ensure you have Python 3 installed.
```bash
# Clone the repository (if applicable)
git clone <repository_url>
cd <repository_folder>
```

## 7. Usage Guide
Run the script via your terminal or command prompt:
```bash
python chatbot.py
```

## 8. Available Commands
- **Greetings**: `hello`, `hi`, `hey`, `good morning`, `good evening`
- **Questions**: `how are you`, `what is your name`, `who created you`, `about`
- **Utilities**: 
  - `date`, `today`, `current date`
  - `time`, `current time`
  - `calculate A + B` (Supports `+`, `-`, `*`, `/`)
- **System**: `help`, `commands`, `menu`, `exit`, `quit`, `bye`

## 9. Sample Interactions
```text
======================================================
Welcome to the Professional Rule-Based AI Chatbot!
Type 'help' to view available commands.
Type 'exit' to quit.
======================================================

Bot: Greetings! How may I help you?

You: hey
Bot: Hey! Nice to meet you.

You: current time
Bot: The current time is 14:30:45.

You: calculate 10 / 0
Bot: Error: Division by zero is not allowed.

You: exit
Bot: Goodbye!

--- Session Summary ---
Total Conversations : 3
Session Duration    : 0m 45s
Thank you for using the chatbot! Have a great day.
-----------------------
```

## 10. Bonus Features Implemented
- Multiple random greetings at startup.
- Advanced session summary (Duration + Count).
- Command aliasing system.
- Robust manual calculator parsing with error handling.
- Modularized help menu.

## 11. Testing Strategy
A manual testing checklist ensures the following:
- Welcome message renders properly.
- Intents and aliases resolve correctly.
- Help menu formats legibly.
- Fallback response catches garbage input.
- Date/time accuracy.
- Calculator division-by-zero prevention.
- Application handles Ctrl+C and unexpected errors without crashing.

## 12. Future Enhancements
- Tkinter GUI version.
- Voice input and speech output.
- Database-backed knowledge base.
- Natural Language Processing (NLP).
- Machine Learning integration.
- Web-based chatbot interface.
- Multi-language support.

## 13. Author Information
Developed as part of an AI internship project, demonstrating professional Python capabilities.
