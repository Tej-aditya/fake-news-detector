import pickle
import os
import re

class NewsDetector:
    def __init__(self, model_path='models/model.pkl', vectorizer_path='models/vectorizer.pkl'):
        self.model_path = model_path
        self.vectorizer_path = vectorizer_path
        self.model = None
        self.vectorizer = None
        self.load_model()

    def load_model(self):
        if os.path.exists(self.model_path) and os.path.exists(self.vectorizer_path):
            with open(self.model_path, 'rb') as f:
                self.model = pickle.load(f)
            with open(self.vectorizer_path, 'rb') as f:
                self.vectorizer = pickle.load(f)
        else:
            print("Model or Vectorizer not found. Please run train_model.py first.")

    def preprocess_text(self, text):
        # Basic cleaning
        text = text.lower()
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        return text

    def predict(self, text):
        if not self.model or not self.vectorizer:
            return {"error": "Model not loaded"}
            
        cleaned_text = self.preprocess_text(text)
        vectorized_text = self.vectorizer.transform([cleaned_text])
        prediction = self.model.predict(vectorized_text)
        
        # PassiveAggressiveClassifier doesn't give direct probabilities easily, 
        # but we can use decision_function for a "confidence" score
        decision_score = self.model.decision_function(vectorized_text)[0]
        
        # Map prediction to labels
        label = "FAKE" if prediction[0] == 1 else "REAL"
        
        # WhatsApp Specific Patterns (Heuristics)
        is_whatsapp_viral = self.check_viral_patterns(text)
        
        return {
            "prediction": label,
            "score": float(abs(decision_score)),
            "whatsapp_viral": is_whatsapp_viral,
            "summary": "This message exhibits common patterns of misinformation." if label == "FAKE" else "This message appears to be credible."
        }

    def check_viral_patterns(self, text):
        # Common WhatsApp fake news tropes
        viral_keywords = ["forward this", "whatsapp will charge", "breaking news", "share with everyone", "must read", "miracle cure"]
        text_lower = text.lower()
        count = sum(1 for word in viral_keywords if word in text_lower)
        return count > 0

detector = NewsDetector()
