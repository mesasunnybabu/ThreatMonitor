import json
import time

class ReplayEngine:
    def __init__(self, log_file='logs/system_alerts.json'):
        self.log_file = log_file

    def play(self):
        print("\n" + "="*55)
        print(" ⏪ INITIATING ATTACK TIMELINE REPLAY ⏪")
        print("="*55 + "\n")
        
        try:
            with open(self.log_file, 'r') as f:
                logs = f.readlines()
        except FileNotFoundError:
            print("No logs found. Run the monitor first!")
            return

        attack_started = False

        for line in logs:
            event = json.loads(line.strip())
            
            time_str = event['timestamp']
            risk = event['risk_level']
            files = event['file_access']
            cpu = event['cpu_usage']
            
            # Detect the exact moment the attack begins
            if risk == "HIGH" and not attack_started:
                print("\n" + "!"*55)
                print(" ⚠️  CRITICAL: RANSOMWARE BEHAVIOR DETECTED ⚠️")
                print("!"*55)
                attack_started = True
                
            if risk == "HIGH":
                print(f"🔴 [{time_str}] ENCRYPTION SPIKE: {files} files | CPU {cpu}%")
            elif risk == "MEDIUM":
                print(f"🟡 [{time_str}] Suspicious Activity: {files} files | CPU {cpu}%")
            else:
                print(f"🟢 [{time_str}] Normal Activity: {files} files | CPU {cpu}%")
            
            # 0.5 second delay to visually simulate reading the timeline
            time.sleep(0.5) 

        print("\n✅ Replay Complete. End of log file.")

if __name__ == "__main__":
    engine = ReplayEngine()
    engine.play()