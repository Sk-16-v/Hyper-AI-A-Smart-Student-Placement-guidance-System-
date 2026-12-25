
import joblib

# Load trained AI model
model = joblib.load("chatbot_model.pkl")

# Predefined chatbot responses
responses = {
    "greeting": "Hello! How can I help you?",
    "goodbye": "Goodbye! Have a great day!",
    "thanks": "You're welcome!",
    "name": "I am a Python-based AI chatbot.",
    "help": "I can answer greetings, thanks, name and help requests."
}

# Chatbot interface
print("==============================")
print("       MY AI CHATBOT")
print("==============================")
print("Type 'exit' to stop chatting.\n")

while True:

    user_input = input("You: ")

    # Exit chatbot
    if user_input.lower().strip() == "exit":
        print("Bot: Goodbye!")
        break

    # Predict intent
    probabilities = model.predict_proba([user_input])[0]

    best_index = probabilities.argmax()
    intent = model.classes_[best_index]
    confidence = probabilities[best_index]

    # Check prediction confidence
    if confidence < 0.35:
        print("Bot: Sorry, I don't understand that yet.")
    else:
        print("Bot:", responses[intent])
