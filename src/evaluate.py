import pandas as pd
import joblib
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

def evaluate_model():
    print("📊 Loading model and data...")
    model = joblib.load('models/isolation_forest.pkl')
    df = pd.read_csv('data/training_data.csv')
    
    # 1. Get the actual labels from our data (0 = Normal, 1 = Attack)
    y_true = df['label']
    
    # 2. Get the features to test
    X = df[['file_access_count', 'cpu_usage', 'privilege_escalation']]
    
    # 3. Make predictions using the model
    raw_predictions = model.predict(X)
    
    # Note: Isolation Forest outputs 1 for Normal, -1 for Anomaly. 
    # We need to map this to match our labels (0 for Normal, 1 for Attack)
    y_pred = [1 if pred == -1 else 0 for pred in raw_predictions]
    
    # 4. Calculate core metrics
    acc = accuracy_score(y_true, y_pred)
    prec = precision_score(y_true, y_pred)
    rec = recall_score(y_true, y_pred)
    f1 = f1_score(y_true, y_pred)
    
    print("\n" + "="*40)
    print(" 🎯 CYBERSECURITY MODEL METRICS 🎯")
    print("="*40)
    print(f"Accuracy  : {acc * 100:.2f}% (Overall correctness)")
    print(f"Precision : {prec * 100:.2f}% (When it says 'Attack', how often is it right?)")
    print(f"Recall    : {rec * 100:.2f}% (Out of all real attacks, how many did it catch?)")
    print(f"F1-Score  : {f1 * 100:.2f}% (Balance between Precision & Recall)")
    print("="*40)
    
    # For a deep dive:
    print("\nDetailed Classification Report:")
    print(classification_report(y_true, y_pred, target_names=["Normal", "Attack"]))

if __name__ == "__main__":
    evaluate_model()