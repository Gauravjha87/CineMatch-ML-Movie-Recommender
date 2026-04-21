import pickle
import pandas as pd

tfidf_matrix = pickle.load(open('tfidf_matrix.pkl', 'rb'))
indices = pickle.load(open('indices.pkl', 'rb'))
df = pd.read_pickle('df.pkl')
tfidf = pickle.load(open('tfidf.pkl', 'rb'))

print("Loaded successfully")