from transformers import pipeline

if __name__ == "__main__":
    #modelo publico de sentimiento en español
    sentiment_analysis = pipeline("sentiment-analysis", model="finiteautomata/beto-sentiment-analysis")
    frase = "Me encanta la inteligencia artificial y el aprendizaje automático."
    resultado = sentiment_analysis(frase)
    print(f"Frase: {frase}")
    print(f"Sentimiento: {resultado[0]['label']}")
    print(f"Confianza: {resultado[0]['score']:.4f}")
