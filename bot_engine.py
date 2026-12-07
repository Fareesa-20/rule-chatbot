import json
import random
import re
from datetime import datetime
from difflib import SequenceMatcher
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INTENTS_PATH = BASE_DIR / "intents.json"

SLANG_MAP = {
    "r": "are",
    "u": "you",
    "ur": "your",
    "pls": "please",
    "plz": "please",
    "thx": "thanks",
    "ty": "thank you",
    "wut": "what",
    "wat": "what",
    "cya": "see you",
    "oh": "oh",
}


def load_intents() -> dict:
    with open(INTENTS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


INTENTS = load_intents()


def _collapse_stretched_letters(word: str) -> str:
    # Turn 3+ repeated letters into 2 first (e.g., "niceee" -> "nicee"), then check known words
    collapsed_two = re.sub(r"(.)\1{2,}", r"\1\1", word)
    collapsed_one = re.sub(r"(.)\1{1,}", r"\1", word)
    if collapsed_one in SLANG_MAP or len(collapsed_one) >= 3:
        return collapsed_one
    return collapsed_two


def _normalize(text: str) -> str:
    cleaned = re.sub(r"[^a-z0-9\s']", " ", text.lower()).strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    words = []
    for raw_word in cleaned.split():
        w = _collapse_stretched_letters(raw_word)
        w = SLANG_MAP.get(w, w)
        words.append(w)
    return " ".join(words)


def _similarity(a: str, b: str) -> float:
    return SequenceMatcher(None, a, b).ratio()


def detect_intent(user_input: str) -> tuple[str, float]:
    normalized = _normalize(user_input)
    if not normalized:
        return "empty", 1.0

    best_intent = "unknown"
    best_score = 0.0
    user_words = set(normalized.split())

    for intent, data in INTENTS.items():
        for pattern in data.get("patterns", []):
            norm_pattern = _normalize(pattern)
            pattern_words = set(norm_pattern.split())
            substring_bonus = 0.25 if norm_pattern in normalized else 0.0
            word_overlap = len(user_words & pattern_words) / max(len(pattern_words), 1)
            seq_ratio = _similarity(normalized, norm_pattern)
            score = max(seq_ratio, 0.7 * word_overlap + 0.3 * seq_ratio) + substring_bonus

            if score > best_score:
                best_score = score
                best_intent = intent

    return (best_intent, best_score) if best_score >= 0.50 else ("unknown", best_score)


def get_reply(user_input: str) -> dict:
    intent, confidence = detect_intent(user_input)

    if intent == "empty":
        reply = "Please type a message so I know what you're looking for."
    elif intent == "unknown":
        reply = "I'm not quite sure what you mean by that. Try asking 'what questions can i ask' or type 'help'."
    else:
        data = INTENTS[intent]
        dynamic_type = data.get("dynamic")
        if dynamic_type == "time":
            now = datetime.now().strftime("%I:%M %p")
            reply = f"The current time is {now}."
        elif dynamic_type == "date":
            today = datetime.now().strftime("%A, %B %d, %Y")
            reply = f"Today is {today}."
        else:
            reply = random.choice(data.get("responses", ["Okay!"]))

    return {"intent": intent, "confidence": round(confidence, 2), "reply": reply}