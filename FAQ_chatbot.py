from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faq = {
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is machine learning": "Machine Learning is a subset of AI.",
    "who developed python": "Python was developed by Guido van Rossum.",
    "what is codealpha": "CodeAlpha provides internship opportunities."
}

questions = list(faq.keys())

vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(questions)

while True:
    user = input("You: ").lower()

    if user == "exit":
        break

    user_vector = vectorizer.transform([user])

    similarity = cosine_similarity(user_vector, vectors)

    index = similarity.argmax()

    print("Bot:", faq[questions[index]])