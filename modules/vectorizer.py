from sklearn.feature_extraction.text import TfidfVectorizer

def vectorize_texts(text1, text2):


    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([text1, text2])
    return vectors