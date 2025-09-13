import nltk
from nltk.probability import FreqDist
from nltk.tokenize import wordpunct_tokenize
from nltk.corpus import stopwords

# Download necessary NLTK resources
nltk.download('punkt')
nltk.download('stopwords')

# Sample text

text = "Apple está buscando comprar una startup del Reino Unido por 1.000 millones de dólares"

# Tokenization
tokens = wordpunct_tokenize(text.lower())

# Remove stop words
try:
    stop_words = set(stopwords.words('spanish'))
except:
    print("Error loading stop words. Make sure NLTK stopwords are downloaded.")
    stop_words = set()
# Filter tokens
filtered_tokens = [word for word in tokens if word.isalnum() and word not in stop_words]
# Frequency distribution
freq_dist = FreqDist(filtered_tokens)
# Print the most common words
print("Palabras más comunes:")
for word, frequency in freq_dist.most_common(5):
    print(f"{word}: {frequency}")

