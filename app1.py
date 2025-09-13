import spacy
# Load the small Spanish NLP model
nlp = spacy.load("es_core_news_sm")
# Process a text
text = "Apple está buscando comprar una startup del Reino Unido por 1.000 millones de dólares"
doc = nlp(text)
# Print named entities with their labels and positions
print("\nEntidades nombradas:")
for ent in doc.ents:
    print(f"texto: {ent.text}, tipo: {ent.label_}, inicio: {ent.start_char}, fin: {ent.end_char}")
# Print entities with their descriptions
print("Entidades y sus descripciones:")
for ent in doc.ents:
    print(f"texto: {ent.text}, descripción: {spacy.explain(ent.label_)}")