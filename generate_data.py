import pandas as pd
import random
from datetime import datetime, timedelta

def generate_log_data(num_normal=1000, num_attack=50):
    data = []
    
    # Start simulating logs from 24 hours ago
    start_time = datetime.now() - timedelta(days=1)

    # 1. Simulate Normal User Behavior
    for i in range(num_normal):
        timestamp = start_time + timedelta(minutes=i)
        file_access = random.randint(5, 50)      # Normal users read/write a few files
        cpu_usage = random.uniform(5.0, 35.0)    # Normal CPU load
        priv_escalation = 0                      # No suspicious admin activity
        
        data.append([timestamp, file_access, cpu_usage, priv_escalation, 0]) # 0 = Normal

    # 2. Simulate Ransomware Attack Behavior
    attack_time = start_time + timedelta(minutes=num_normal)
    for i in range(num_attack):
        timestamp = attack_time + timedelta(minutes=i)
        file_access = random.randint(400, 1500)  # Mass file encryption (huge spike)
        cpu_usage = random.uniform(80.0, 99.9)   # CPU maxing out from encryption
        priv_escalation = random.choice([0, 1])  # Attackers often try to gain admin rights
        
        data.append([timestamp, file_access, cpu_usage, priv_escalation, 1]) # 1 = Attack

    # Convert to a structured DataFrame and save as CSV
    columns = ['timestamp', 'file_access_count', 'cpu_usage', 'privilege_escalation', 'label']
    df = pd.DataFrame(data, columns=columns)
    
    # Save into our data folder
    file_path = 'data/training_data.csv'
    df.to_csv(file_path, index=False)
    
    print(f"✅ Data generation complete!")
    print(f"✅ Saved {len(df)} log events to {file_path}")

if __name__ == "__main__":
    generate_log_data()