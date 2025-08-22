import spacy

# Load English model
nlp = spacy.load("en_core_web_sm")

sentence = "I am going to the store"
doc = nlp(sentence)

print("Tokens:")
for token in doc:
    print(token.text, "->", token.pos_, token.dep_)
