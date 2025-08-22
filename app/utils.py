# app/utils.py

import spacy

nlp = spacy.load("en_core_web_sm")
STOPWORDS = {"am", "is", "are", "the", "to", "a", "an"}

# Expanded dictionary (sample)
DICTIONARY = {
    "HELLO": "HELLO_SIGN",
    "I": "I_SIGN",
    "GO": "GO_SIGN",
    "STORE": "STORE_SIGN",
    "EAT": "EAT_SIGN",
    "APPLE": "APPLE_SIGN",
    "WE": "WE_SIGN",
    "PLAY": "PLAY_SIGN",
    "FOOTBALL": "FOOTBALL_SIGN",
    # Additional realistic entries
    "THANK": "THANK_SIGN",
    "YOU": "YOU_SIGN",
    "GOOD": "GOOD_SIGN",
    "MORNING": "MORNING_SIGN",
    "HELP": "HELP_SIGN"
}

def english_to_asl(text: str) -> str:
    doc = nlp(text)
    subject, verbs, objects, others = [], [], [], []

    for token in doc:
        if token.text.lower() in STOPWORDS:
            continue
        word = token.text.upper()
        if token.dep_ in ("nsubj", "nsubjpass"):
            subject.append(word)
        elif token.pos_ in ("VERB", "AUX"):
            verbs.append(word)
        elif token.dep_ in ("dobj", "pobj", "attr", "oprd"):
            objects.append(word)
        else:
            others.append(word)

    asl_order = objects + verbs + subject + others
    return " ".join(asl_order)

def map_to_signs(asl_text: str):
    words = asl_text.split()
    return [
        DICTIONARY.get(w, f"FINGERSPELL_{w}") for w in words
    ]
