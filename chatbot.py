"""
Professional Rule-Based AI Chatbot (v1.0)
This module implements a console-based rule-based AI chatbot demonstrating control flow,
decision making, dictionary-based intent matching, modular programming, input sanitization,
and software engineering best practices.
"""

import datetime
import random
import time

# --- Constants & Configuration ---

RESPONSES = {
    "hello": "Hi there!",
    "hi": "Hello!",
    "hey": "Hey! Nice to meet you.",
    "how are you": "I am doing great.",
    "what is your name": "I am a Rule-Based AI Chatbot.",
    "who created you": "I was created as part of an AI internship project.",
    "about": "I am a professional rule-based AI chatbot built using Python.",
    "help": "Display all available commands.",
    "thanks": "You're welcome!",
    "good morning": "Good morning! Have a productive day.",
    "good evening": "Good evening! Hope you're doing well.",
    "bye": "Goodbye!"
}

COMMAND_ALIASES = {
    "hello": ["hi", "hey"],
    "help": ["commands", "menu"],
    "date": ["today", "current date"],
    "time": ["current time"]
}

EXIT_COMMANDS = {"exit", "quit", "bye"}

GREETING_RESPONSES = [
    "Hello! How can I assist you today?",
    "Hi there! What's on your mind?",
    "Greetings! How may I help you?",
    "Hey! Ready to chat?"
]

STARTUP_MESSAGE = (
    "\n======================================================\n"
    "Welcome to the Professional Rule-Based AI Chatbot!\n"
    "Type 'help' to view available commands.\n"
    "Type 'exit' to quit.\n"
    "======================================================\n"
)

FALLBACK_RESPONSE = "Sorry, I don't understand that. Type 'help' to see available commands."

# --- Helper Functions ---

def sanitize_input(user_input: str) -> str:
    """Convert input to lowercase and remove extra whitespace."""
    return user_input.strip().lower()

def display_help() -> str:
    """Show available commands and usage examples."""
    help_text = (
        "\n--- Available Commands ---\n"
        "1. Greetings: hello, hi, hey, good morning, good evening\n"
        "2. Questions: how are you, what is your name, who created you, about\n"
        "3. Utilities:\n"
        "   - date (or 'today', 'current date')\n"
        "   - time (or 'current time')\n"
        "   - calculate [expression] (e.g., 'calculate 10 + 5')\n"
        "4. Exit: exit, quit, bye\n"
        "--------------------------"
    )
    return help_text

def get_date_time(command: str) -> str:
    """Return current date or time based on the command."""
    now = datetime.datetime.now()
    if command == "date":
        return f"Today's date is {now.strftime('%Y-%m-%d')}."
    elif command == "time":
        return f"The current time is {now.strftime('%H:%M:%S')}."
    return ""

def calculate_expression(expression: str) -> str:
    """Safely process arithmetic expressions without using eval."""
    # Supported operators: +, -, *, /
    # Note: This is a simple manual parser assuming format "A op B"
    parts = expression.split()
    if len(parts) != 3:
        return "Error: Invalid expression format. Please use 'calculate A + B'."

    num1_str, operator, num2_str = parts
    
    try:
        num1 = float(num1_str)
        num2 = float(num2_str)
    except ValueError:
        return "Error: Invalid numbers provided. Please use numeric values."

    if operator not in ["+", "-", "*", "/"]:
        return f"Error: Unsupported operator '{operator}'. Supported: +, -, *, /"

    result = 0.0
    if operator == "+":
        result = num1 + num2
    elif operator == "-":
        result = num1 - num2
    elif operator == "*":
        result = num1 * num2
    elif operator == "/":
        if num2 == 0:
            return "Error: Division by zero is not allowed."
        result = num1 / num2

    # Formatting to remove trailing .0 if integer
    return f"The result of {num1_str} {operator} {num2_str} is {result:g}"

def resolve_alias(user_input: str) -> str:
    """Map user input to primary intent using COMMAND_ALIASES."""
    # Direct match first
    if user_input in RESPONSES:
        return user_input
    
    # Check aliases
    for primary_intent, aliases in COMMAND_ALIASES.items():
        if user_input in aliases:
            return primary_intent
            
    # Check if direct alias for date/time/help that isn't in RESPONSES
    for primary_intent, aliases in COMMAND_ALIASES.items():
        if user_input in aliases:
             return primary_intent
             
    return user_input

def get_response(user_input: str) -> str:
    """Process user input and return chatbot response."""
    # First, handle prefixes like calculate
    if user_input.startswith("calculate "):
        expression = user_input[len("calculate "):].strip()
        return calculate_expression(expression)

    # Resolve aliases
    intent = resolve_alias(user_input)

    # Check functional commands
    if intent in ["help", "commands", "menu"]:
        return display_help()
    
    if intent in ["date", "time"]:
        return get_date_time(intent)

    # Check knowledge base dictionary
    return RESPONSES.get(intent, FALLBACK_RESPONSE)

def display_session_summary(start_time: float, conv_count: int) -> None:
    """Show total conversations and duration before exiting."""
    end_time = time.time()
    duration = end_time - start_time
    minutes, seconds = divmod(int(duration), 60)
    
    print("\n--- Session Summary ---")
    print(f"Total Conversations : {conv_count}")
    print(f"Session Duration    : {minutes}m {seconds}s")
    print("Thank you for using the chatbot! Have a great day.")
    print("-----------------------\n")

# --- Main Application Controller ---

def chatbot():
    """Main chatbot loop and application controller."""
    print(STARTUP_MESSAGE)
    
    # Initialization
    start_time = time.time()
    conversation_counter = 0
    
    # Initial random greeting
    print(f"Bot: {random.choice(GREETING_RESPONSES)}")
    
    while True:
        try:
            # 1. Accept user input
            raw_input = input("\nYou: ")
            
            # 2. Sanitize input
            user_input = sanitize_input(raw_input)
            
            # Skip empty input
            if not user_input:
                continue
                
            # 3. Check exit commands
            if user_input in EXIT_COMMANDS:
                print(f"Bot: {RESPONSES.get('bye')}")
                break
            
            # 4. Get response
            response = get_response(user_input)
            
            # 5. Display response
            print(f"Bot: {response}")
            
            # 6. Increment counter
            conversation_counter += 1
            
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\nBot: Session forcefully interrupted. Goodbye!")
            break
        except Exception as e:
            # Handle unexpected errors
            print(f"Bot: An unexpected error occurred ({e}). Let's try again.")

    # 7. Display summary on exit
    display_session_summary(start_time, conversation_counter)

if __name__ == '__main__':
    chatbot()
