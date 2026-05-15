# ============================================
# Rule-Based Chatbot with Categories
# Author: Dixitbhai Kakadiya
# GitHub: github.com/Dixitkakadiya10
# Description: A simple rule-based chatbot
#              built with Python fundamentals
# ============================================

# --- Response Library ---
responses = {

    # Greetings
    "greetings": {
        "keywords": ["hello", "hi", "hey", "good morning", "good evening", "howdy", "what's up"],
        "replies": [
            "Hello! How can I help you today?",
            "Hi there! What can I do for you?",
            "Hey! Great to see you. How can I assist?"
        ]
    },

    # Help
    "help": {
        "keywords": ["help", "support", "assist", "guide", "how does this work", "what can you do"],
        "replies": [
            "I can help you with greetings, general questions, and more. Just type something!",
            "Sure! Try asking me about my features, or just say hello.",
            "I am here to assist. You can ask me anything and I will do my best!"
        ]
    },

    # About
    "about": {
        "keywords": ["who are you", "what are you", "tell me about yourself", "about you", "your name"],
        "replies": [
            "I am a simple rule-based chatbot built with Python by Dixitbhai Kakadiya.",
            "I am a Python chatbot created to demonstrate core programming skills.",
            "My name is PyBot! I was built using Python fundamentals like functions, loops, and conditionals."
        ]
    },

    # Feelings
    "feelings": {
        "keywords": ["how are you", "are you okay", "how do you feel", "you good"],
        "replies": [
            "I am just a bot, but I am doing great! Thanks for asking.",
            "Running smoothly! How about you?",
            "All systems go! How can I help you today?"
        ]
    },

    # Weather (simulated)
    "weather": {
        "keywords": ["weather", "temperature", "rain", "sunny", "forecast", "hot", "cold"],
        "replies": [
            "I am not connected to weather data yet, but I hope it is sunny where you are!",
            "Weather updates are not in my skill set yet. Try checking weather.com!",
            "I cannot check the weather, but I can help you with other things!"
        ]
    },

    # Jokes
    "jokes": {
        "keywords": ["joke", "funny", "laugh", "make me laugh", "tell me something funny"],
        "replies": [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the Python programmer get cold? Because they left a window open.",
            "A SQL query walks into a bar, sees two tables and asks: Can I join you?"
        ]
    },

    # Goodbye
    "goodbye": {
        "keywords": ["bye", "goodbye", "see you", "exit", "quit", "stop", "ciao", "later"],
        "replies": [
            "Goodbye! Have a great day!",
            "See you later! Take care.",
            "Bye! It was nice chatting with you."
        ]
    }
}

# --- Default Response ---
default_responses = [
    "I am not sure I understand. Could you rephrase that?",
    "Hmm, I don't have an answer for that yet. Try asking something else!",
    "That's an interesting question, but I am still learning. Try asking about greetings or jokes!"
]


# --- Core Functions ---

import random

def get_response(user_input):
    """
    Match user input to a category and return a response.
    If no match found, return a default response.
    """
    user_input = user_input.lower().strip()

    # Check for goodbye first to allow clean exit
    for keyword in responses["goodbye"]["keywords"]:
        if keyword in user_input:
            reply = random.choice(responses["goodbye"]["replies"])
            print(f"\n🤖 Bot: {reply}\n")
            return "exit"

    # Check all other categories
    for category, data in responses.items():
        if category == "goodbye":
            continue
        for keyword in data["keywords"]:
            if keyword in user_input:
                reply = random.choice(data["replies"])
                return reply

    # No match found
    return random.choice(default_responses)


def display_welcome():
    """Display a welcome message when the chatbot starts."""
    print("=" * 45)
    print("        Welcome to PyBot 🤖")
    print("  A simple rule-based Python chatbot")
    print("=" * 45)
    print("  Type 'help' to see what I can do")
    print("  Type 'bye' to exit")
    print("=" * 45)
    print()


def run_chatbot():
    """Main loop to run the chatbot."""
    display_welcome()

    while True:
        try:
            user_input = input("You: ").strip()

            # Handle empty input
            if not user_input:
                print("\n🤖 Bot: Please type something!\n")
                continue

            # Get response
            response = get_response(user_input)

            # Exit condition
            if response == "exit":
                break

            print(f"\n🤖 Bot: {response}\n")

        except KeyboardInterrupt:
            print("\n\n🤖 Bot: Goodbye! See you next time.\n")
            break


# --- Run ---
if __name__ == "__main__":
    run_chatbot()
