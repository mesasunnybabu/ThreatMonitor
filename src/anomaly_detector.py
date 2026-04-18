import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

class AnomalyDetector:
    def __init__(self):
        # contamination=0.05 means we expect roughly 5% of our data to be attacks/anomalies
        self.model = IsolationForest(n_estimators=50, contamination=0.05, random_state=42)
        self.model_path = 'models/isolation_forest.pkl'

    def train(self, data_path='data/training_data.csv'):
        print("Loading training data...")
        df = pd.read_csv(data_path)
        
        # We only look at the numbers, ignoring timestamps and labels
        features = ['file_access_count', 'cpu_usage', 'privilege_escalation']
        X = df[features]

        print("Training lightweight Isolation Forest model...")
        self.model.fit(X)

        # Save the model so we don't have to retrain it every time
        joblib.dump(self.model, self.model_path)
        print(f"✅ Model trained and saved to {self.model_path}")

    def predict(self, file_access, cpu, priv):
        # Load the saved model if predicting
        model = joblib.load(self.model_path)
        
        # Isolation Forest returns 1 for Normal, -1 for Anomaly
        prediction = model.predict([[file_access, cpu, priv]])
        
        # Get raw anomaly score (lower/negative means MORE abnormal)
        score = model.score_samples([[file_access, cpu, priv]])[0]
        
        is_suspicious = bool(prediction[0] == -1)
        
        return is_suspicious, score

if __name__ == "__main__":
    detector = AnomalyDetector()
    detector.train()