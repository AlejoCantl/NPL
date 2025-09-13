from textblob import TextBlob
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

import nltk
# Download necessary NLTK resources
nltk.download('stopwords')

# Sample text
text = "Un estudio reciente muestra que el 70% de los usuarios prefieren aplicaciones móviles. " \
"Además, el 50% de ellos utilizan sus dispositivos para compras en línea." \
" La tecnología está avanzando rápidamente." \
" La inteligencia artificial es el futuro." \
" El aprendizaje automático está en auge." \
" Los datos son el nuevo petróleo." \
" La ciberseguridad es crucial en la era digital." \
" La nube está transformando la forma en que almacenamos información." \
" El Internet de las cosas conecta dispositivos de manera inteligente." \
" La realidad aumentada y la realidad virtual están cambiando la experiencia del usuario." \
" La 5G promete velocidades de conexión ultrarrápidas." \
" La automatización está mejorando la eficiencia en diversas industrias." \
" La innovación tecnológica impulsa el crecimiento económico."
# Create a TextBlob object
blob = TextBlob(text)

#Get sentences
sentences = blob.sentences

#Eliminate stop words in Spanish
stop_words = set(stopwords.words('spanish'))

#Function process sentences and remove stop words
def process_sentences(sentences):
    summarized_sentences = word_tokenize(sentences.string)
    filtered_sentences = [word for word in summarized_sentences if word not in stop_words and word.isalnum()]
    return ' '.join(filtered_sentences)

summary = " ".join(process_sentences(sentence) for sentence in sentences[:2])  # Summarize first 2 sentences
print("Resumen:")
print(summary)

