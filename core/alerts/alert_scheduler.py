import os
import time
import threading
from datetime import datetime
from typing import List, Dict

from .rule_engine import list_alert_rules, delete_alert_rule
from .notification_handler import send_alert_notification
from ..compute import list_vms, monitor_vm
from ..bigquery import get_bigquery_usage_by_day_user

_monitoring_active = False
_monitoring_thread = None

def start_monitoring(check_interval_seconds: int = 60) -> None:
    """Start background monitoring"""
    global _monitoring_active, _monitoring_thread
    
    if _monitoring_active:
        return
    
    _monitoring_active = True
    _monitoring_thread = threading.Thread(target=_monitoring_loop, args=(check_interval_seconds,), daemon=True)
    _monitoring_thread.start()

def stop_monitoring() -> None:
    """Stop background monitoring"""
    global _monitoring_active
    _monitoring_active = False

def check_alerts_once() -> List[Dict]:
    """Check all rules once"""
    triggered_alerts = []
    rules = list_alert_rules()
    
    for rule in rules:
        if rule.get("enabled", True):
            alert = _evaluate_rule(rule)
            if alert:
                triggered_alerts.append(alert)
                send_alert_notification(alert)
                delete_alert_rule(rule["name"])
    
    return triggered_alerts

def _monitoring_loop(check_interval_seconds: int) -> None:
    """Background monitoring loop"""
    while _monitoring_active:
        try:
            check_alerts_once()
        except Exception as e:
            print(f"Monitoring error: {e}")
        time.sleep(check_interval_seconds)

def _evaluate_rule(rule: Dict) -> Dict:
    """Check if rule threshold is exceeded"""
    current_value = _get_metric_value(rule["resource_type"], rule["metric"])
    
    if current_value and current_value > rule["threshold"]:
        return {
            "rule_name": rule["name"],
            "resource_type": rule["resource_type"],
            "metric": rule["metric"],
            "current_value": current_value,
            "threshold": rule["threshold"],
            "triggered_at": datetime.now().isoformat()
        }
    return None

def _get_metric_value(resource_type: str, metric: str):
    """Get current metric value (simplified demo version)"""
    try:
        if resource_type == "vm" and metric == "cpu_utilization":
            # For the sake of our demo, you can just replace this with a specific cpu_utilization value
            vms = list_vms(os.environ['GCP_PROJECT_NUMBER'], os.environ['GCP_ZONE'])
            if vms:
                cpu_data = monitor_vm(vms[0]["selfLink"])
                if cpu_data:
                    vm_name = list(cpu_data.keys())[0]
                    cpu_values = cpu_data[vm_name]["value"]
                    return cpu_values[-1] * 100 if cpu_values else None # Return last value in percentage
        
    except Exception as e:
        print(f"Error getting {resource_type}.{metric}: {e}")
    
    return None