
from bot_engine import get_response

# Test messages
test_messages = [
    "Hello there",
    "How are you doing?",
    "Can you tell me your name?",
    "I really appreciate your help",
    "I need some assistance",
    "See you later",
    "What is artificial intelligence?",
    "Explain quantum computing"
]

print("==============================")
print("       AI MODEL TESTING")
print("==============================")

for message in test_messages:

    reply, intent, confidence = get_response(message)

    print("\nUser:", message)
    print("Predicted Intent:", intent)
    print("Confidence:", round(confidence * 100, 2), "%")
    print("Bot:", reply)
