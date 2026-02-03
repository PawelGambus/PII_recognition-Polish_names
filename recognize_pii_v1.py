# pip install -U spacy
# python -m spacy download pl_core_news_sm
import spacy

# Load Polish tokenizer, tagger, parser and NER
nlp = spacy.load("pl_core_news_sm")

# Process whole documents
text = ("Gdy Kasia Kot gorzko płakała, Aneta Bruzda wzięła ją za rękę i powiedziała, że Paweł już nie wróci")
doc = nlp(text)

# Analyze syntax
print("Słowa:", [token.lemma_ for token in doc])

# Find named entities, phrases and concepts
print("\nOsoby:\n")
for entity in doc.ents:
    #print(entity.text, entity.label_)
    if entity.label_ == "persName":
        print(entity.text)