import json

# ---------------------------
# GREETING DETECTION SYSTEM
# ---------------------------

GREETINGS = {
    "hi", "hello", "hey", "yo", "good morning", "good evening",
    "good afternoon", "whatsup", "what's up", "sup", "hola",
    "how are you", "hi there", "hey there"
}

GREETING_RESPONSES = [
    "Hello! How can I help you with football today?",
    "Hi! Ask me anything about football rules or tactics!",
    "Hey! What football question do you have?",
    "Hello! I'm your football assistant. What would you like to know?",
    "Hi there! Ready to talk football? ⚽"
]

import random

def is_greeting(text: str):
    text = text.lower().strip()

    # Exact greeting
    if text in GREETINGS:
        return True

    # Partial greeting inside sentence
    return any(greet in text for greet in GREETINGS)


# ---------------------------
# MAIN OFFLINE FOOTBALL QA
# ---------------------------

def keyword_fallback(query, data_path):
    query_lower = query.lower().strip()

    # 1️⃣ Greeting detection first
    if is_greeting(query_lower):
        return random.choice(GREETING_RESPONSES)

    # 2️⃣ Load football dataset
    try:
        with open(data_path, "r", encoding="utf-8") as f:
            docs = json.load(f)
    except:
        return "Error: football_data.json is missing. Please add the dataset."

    best_match = None
    best_score = 0

    # 3️⃣ Simple keyword score matching
    for item in docs:
        text = item["text"].lower()
        score = sum(word in text for word in query_lower.split())

        if score > best_score:
            best_score = score
            best_match = item

    # 4️⃣ If match found
    if best_match:
        return best_match["text"]

    # 5️⃣ If nothing matches
    return (
        "I couldn't find an answer for that. Try questions about rules, "
        "fouls, cards, offside, formations, or tactics."
    )
