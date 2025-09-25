"""Simple notification handler for alerts"""

from datetime import datetime
from typing import Dict

def send_alert_notification(alert: Dict) -> None:
    """Send alert notification (console only for demo)"""
    message = format_alert_message(alert)
    print("\n" + "="*40)
    print("🚨 ALERT TRIGGERED 🚨")
    print(f"Rule: {alert['rule_name']}")
    print(f"Current: {alert['current_value']} | Threshold: {alert['threshold']}")
    print(f"Time: {datetime.now().strftime('%H:%M:%S')}")
    print("="*40)
    print("User :> ", end="", flush=True)

def format_alert_message(alert: Dict) -> str:
    """Format alert into readable message"""
    return f"Alert: {alert['rule_name']} - {alert['metric']} is {alert['current_value']}, exceeds {alert['threshold']}"