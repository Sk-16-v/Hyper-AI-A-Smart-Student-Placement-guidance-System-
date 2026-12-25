
import joblib

# Load the trained model
model = joblib.load("chatbot_model.pkl")

# Chatbot responses
responses = {
    "greeting": "Hello! How can I help you today?",
    "goodbye": "Goodbye! Have a wonderful day!",
    "thanks": "You're very welcome! Happy to help.",
    "name": "I am Hyper AI chatbot, built using Python and Machine Learning.",
    "help": "Of course! Tell me what you need help with.",
    "technology": "I can help explain basic technology concepts. What would you like to learn?"
}

# Confidence threshold
MIN_CONFIDENCE = 0.40


def get_response(user_input):

    user_input = user_input.strip()

    # Handle empty messages
    if not user_input:
        return "Please enter a message.", "unknown", 0.0

    # Get prediction probabilities
    probabilities = model.predict_proba([user_input])[0]

    # Find highest probability
    best_index = probabilities.argmax()

    intent = model.classes_[best_index]
    confidence = probabilities[best_index]

    # Check confidence
    if confidence < MIN_CONFIDENCE:
        reply = "I'm not sure I understand. Could you rephrase that?"

    else:
        reply = responses.get(
            intent,
            "Sorry, I don't have a response for that."
        )

    return reply, intent, confidence
