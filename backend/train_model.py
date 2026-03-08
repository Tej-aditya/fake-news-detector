import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import pickle
import os

# Sample training data (In a real scenario, this would load from a large CSV)
# For demonstration, we'll create a synthetic dataset if a real one isn't provided
def train_model():
    print("Training Fake News Detector Model...")
    
    # Example data: news text and label (0: REAL, 1: FAKE)
    data = {
        'text': [
            "NASA confirms world will end tomorrow in a massive solar flare.",
            "Scientists discover a new species of frog in the Amazon rainforest.",
            "Drinking bleach cures all viruses, says unauthorized doctor on WhatsApp.",
            "The stock market saw a 2% increase today after economic reports.",
            "Government announces free gold for all citizens who share this message.",
            "Latest study shows that regular exercise improves heart health.",
            "Aliens have landed in the middle of Washington D.C., video proof inside.",
            "The upcoming election will be held on the first Tuesday of November.",
            "WhatsApp will start charging $1 per message if you don't forward this to 10 people.",
            "A new library opened in the city center today."
        ],
        'label': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]
    }
    
    df = pd.DataFrame(data)
    
    # Feature extraction
    tfidf_vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
    
    # Splitting data
    x_train, x_test, y_train, y_test = train_test_split(df['text'], df['label'], test_size=0.2, random_state=7)
    
    # Vectorizing
    tfidf_train = tfidf_vectorizer.fit_transform(x_train)
    tfidf_test = tfidf_vectorizer.transform(x_test)
    
    # Model initialization
    pac = PassiveAggressiveClassifier(max_iter=50)
    pac.fit(tfidf_train, y_train)
    
    # Evaluation
    y_pred = pac.predict(tfidf_test)
    score = accuracy_score(y_test, y_pred)
    print(f'Accuracy: {round(score*100, 2)}%')
    
    # Save model and vectorizer
    if not os.path.exists('models'):
        os.makedirs('models')
        
    with open('models/model.pkl', 'wb') as f:
        pickle.dump(pac, f)
        
    with open('models/vectorizer.pkl', 'wb') as f:
        pickle.dump(tfidf_vectorizer, f)
        
    print("Model and Vectorizer saved to 'models/' directory.")

if __name__ == "__main__":
    train_model()
