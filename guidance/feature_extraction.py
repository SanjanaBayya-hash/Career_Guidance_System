from sklearn.feature_extraction.text import TfidfVectorizer
def vectorize(documents):
 model=TfidfVectorizer(ngram_range=(1,2),stop_words='english',sublinear_tf=True);matrix=model.fit_transform(documents);return model,matrix
