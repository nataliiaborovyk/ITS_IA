import spacy

nlp = spacy.load("it_core_news_sm")

doc = nlp('Mario lavora a Roma')

for token in doc:
    print(token.text, token.pos_)


