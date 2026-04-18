class RiskEngine:
    @staticmethod
    def evaluate_risk(is_suspicious, anomaly_score, file_access, priv_escalation):
        """
        Takes the ML model's prediction and raw metrics to assign a risk level.
        """
        # If the ML model says it is normal behavior
        if not is_suspicious:
            return "LOW"
        
        # If it's suspicious AND there is a massive file access spike (Ransomware) 
        # OR they gained admin rights
        if file_access > 300 or priv_escalation == 1:
            return "HIGH"
        
        # If it's suspicious but doesn't meet the critical thresholds yet 
        # (e.g., just unusual CPU usage)
        return "MEDIUM"

if __name__ == "__main__":
    # Quick test to make sure our logic works
    engine = RiskEngine()
    print("Testing Risk Engine Logic:")
    print("Scenario 1 (Normal User):", engine.evaluate_risk(False, 0.5, 20, 0))
    print("Scenario 2 (Weird CPU, normal files):", engine.evaluate_risk(True, -0.2, 50, 0))
    print("Scenario 3 (Ransomware Encryption!):", engine.evaluate_risk(True, -0.8, 900, 0))