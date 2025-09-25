from datetime import datetime
from typing import Dict, List
from .alert_storage import save_rule, load_rules, delete_rule

def create_alert_rule(rule_name: str, resource_type: str, metric: str, threshold: float) -> dict:
    """Create a simple alert rule"""
    rule = {
        "name": rule_name,
        "resource_type": resource_type,
        "metric": metric,
        "threshold": threshold,
        "created": datetime.now().isoformat(),
        "enabled": True
    }
    save_rule(rule)
    return rule

def list_alert_rules() -> List[dict]:
    """Get all alert rules"""
    return load_rules()

def delete_alert_rule(rule_name: str) -> bool:
    """Delete an alert rule by name"""
    return delete_rule(rule_name)

def get_alert_rule(rule_name: str) -> dict:
    """Get a specific rule by name"""
    for rule in load_rules():
        if rule["name"] == rule_name:
            return rule
    return None