from flask import Flask, render_template_string
import json
import os

app = Flask(__name__)

# This is our minimal, dark-mode HTML dashboard
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>ThreatMonitor Dashboard</title>
    <meta http-equiv="refresh" content="3">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background-color: #121212; color: #ffffff; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
        .card { background-color: #1e1e1e; border: 1px solid #333; }
        .text-high { color: #ff4c4c; font-weight: bold; }
        .text-medium { color: #ffb84d; font-weight: bold; }
        .text-low { color: #4cff4c; }
        .table { color: #fff; }
        .table-dark { background-color: #1e1e1e; }
    </style>
</head>
<body class="container mt-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
        <h2>🛡️ ThreatMonitor Dashboard</h2>
        <span class="badge bg-secondary p-2">Live Status: Active</span>
    </div>
    
    <div class="row mb-4">
        <div class="col-md-4">
            <div class="card p-3 text-center">
                <h4>Total Events Monitored</h4>
                <h2>{{ total }}</h2>
            </div>
        </div>
        <div class="col-md-4">
            <div class="card p-3 text-center">
                <h4>High Risk Alerts</h4>
                <h2 class="text-high">{{ high_alerts }}</h2>
            </div>
        </div>
        <div class="col-md-4">
            <div class="card p-3 text-center">
                <h4>System Integrity</h4>
                <h2>
                    {% if high_alerts > 0 %}
                        <span class="text-high">COMPROMISED</span>
                    {% else %}
                        <span class="text-low">SECURE</span>
                    {% endif %}
                </h2>
            </div>
        </div>
    </div>

    <h4>Live Activity Feed</h4>
    <div class="table-responsive">
        <table class="table table-dark table-hover mt-2">
            <thead>
                <tr>
                    <th>Timestamp</th>
                    <th>Files Accessed</th>
                    <th>CPU Usage</th>
                    <th>Risk Level</th>
                </tr>
            </thead>
            <tbody>
                {% for event in logs %}
                <tr>
                    <td>{{ event.timestamp }}</td>
                    <td>{{ event.file_access }}</td>
                    <td>{{ event.cpu_usage }}%</td>
                    <td class="{% if event.risk_level == 'HIGH' %}text-high{% elif event.risk_level == 'MEDIUM' %}text-medium{% else %}text-low{% endif %}">
                        {{ event.risk_level }}
                    </td>
                </tr>
                {% endfor %}
            </tbody>
        </table>
    </div>
</body>
</html>
"""

@app.route('/')
def dashboard():
    logs = []
    log_path = 'logs/system_alerts.json'
    
    # Read logs if they exist
    if os.path.exists(log_path):
        with open(log_path, 'r') as f:
            for line in f:
                if line.strip():
                    logs.append(json.loads(line.strip()))
    
    # Reverse so the newest events show at the top of the table
    logs.reverse()
    
    total_events = len(logs)
    high_alerts = sum(1 for log in logs if log.get('risk_level') == 'HIGH')
    
    return render_template_string(HTML_TEMPLATE, logs=logs, total=total_events, high_alerts=high_alerts)

if __name__ == '__main__':
    # Run the Flask app locally
    app.run(debug=True, port=5000)