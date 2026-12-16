"""
TASK 3: BASIC CHATBOT
A simple rule-based chatbot that responds to user messages.
Concepts: functions, while loop, if-elif-else and input/output.
"""

def chatbot_response(message):
    message = message.lower().strip()

    if message == "hello" or message == "hi":
        return "Hi! Nice to meet you."
    elif message == "how are you":
        return "I'm fine, thanks! How can I help you?"
    elif message == "what is your name":
        return "I'm Python Bot, your simple chatbot."
    elif message == "help":
        return "You can say hello, ask how I am, or say bye."
    elif message == "bye":
        return "Goodbye! Have a nice day."
    else:
        return "Sorry, I don't understand that. Please try again."


print("Welcome to Python Chatbot!")
print("Type 'help' for available commands.")
print("Type 'bye' to exit the chatbot.")

while True:
    user_message = input("\nYou: ")
    reply = chatbot_response(user_message)

    print("Bot:", reply)

    if user_message.lower().strip() == "bye":
        break
