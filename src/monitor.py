import time
from datetime import datetime
from anomaly_detector import AnomalyDetector
from risk_engine import RiskEngine
from logger import AlertLogger

def run_simulation():
    detector = AnomalyDetector()
    engine = RiskEngine()
    logger = AlertLogger()
    
    print("🛡️ Starting Real-Time Threat Monitor...\n")
    
    # We will simulate 10 seconds of activity: 8 normal seconds, then a 2-second attack
    events_to_simulate = [
        (20, 15.0, 0), (15, 12.0, 0), (25, 20.0, 0), (10, 10.0, 0), 
        (30, 25.0, 0), (18, 14.0, 0), (22, 18.0, 0), (19, 16.0, 0),
        (850, 95.0, 1), # BOOM! RANSOMWARE STARTS ENCRYPTING FILES & GRABS ADMIN
        (1200, 99.0, 1) # ENCRYPTION MAXING OUT CPU
    ]

    for file_access, cpu, priv in events_to_simulate:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # START THE REAL-TIME STOPWATCH
        start_time = time.perf_counter()
        
        # 1. Ask ML model if this is weird
        is_suspicious, score = detector.predict(file_access, cpu, priv)
        
        # 2. Ask Risk Engine how bad it is
        risk = engine.evaluate_risk(is_suspicious, score, file_access, priv)
        
        # STOP THE STOPWATCH
        end_time = time.perf_counter()
        
        # Calculate how many milliseconds it took to process
        processing_time_ms = (end_time - start_time) * 1000 
        
        # 3. Save to logs
        logger.log_event(timestamp, file_access, cpu, priv, is_suspicious, score, risk)
        
        # 4. Print to console (with colors and latency!)
        color = "\033[91m" if risk == "HIGH" else "\033[92m" # Red for High, Green for Low
        reset = "\033[0m"
        print(f"[{timestamp}] Activity: {file_access} files | CPU: {cpu}% -> {color}RISK: {risk}{reset} (Processed in {processing_time_ms:.2f} ms)")
        
        time.sleep(1) # Wait 1 second before the next event

    print("\n✅ Simulation complete. Logs saved to logs/system_alerts.json")

if __name__ == "__main__":
    run_simulation()