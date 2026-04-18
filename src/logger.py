import json
from datetime import datetime

class AlertLogger:
    def __init__(self, log_file='logs/system_alerts.json'):
        self.log_file = log_file

    def log_event(self, timestamp, file_access, cpu, priv, is_suspicious, score, risk_level):
        # Create a structured dictionary of the event
        event = {
            "timestamp": timestamp,
            "file_access": file_access,
            "cpu_usage": round(cpu, 2),
            "privilege_escalation": priv,
            "is_anomaly": bool(is_suspicious),
            "anomaly_score": float(score),
            "risk_level": risk_level
        }
        
        # Append it as a new line in our JSON log file
        with open(self.log_file, 'a') as f:
            f.write(json.dumps(event) + '\n')