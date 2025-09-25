import json
import os
from typing import List, Dict

ALERT_RULES_FILE = "alert_rules.json"

def load_rules() -> List[Dict]:
    """Load all alert rules from file"""
    if not os.path.exists(ALERT_RULES_FILE):
        return []
    
    try:
        with open(ALERT_RULES_FILE, 'r') as f:
            return json.load(f)
    except:
        return []

def save_rules(rules: List[Dict]) -> None:
    """Save all rules to file"""
    with open(ALERT_RULES_FILE, 'w') as f:
        json.dump(rules, f, indent=2)

def save_rule(rule: Dict) -> None:
    """Save a single alert rule"""
    rules = load_rules()
    
    for i, existing in enumerate(rules):
        if existing["name"] == rule["name"]:
            rules[i] = rule
            break
    else:
        rules.append(rule)
    
    save_rules(rules)

def delete_rule(rule_name: str) -> bool:
    """Delete a rule by name"""
    rules = load_rules()
    new_rules = []
    for r in rules:
        if r["name"] != rule_name:
            new_rules.append(r) 
    rules = new_rules 
    save_rules(rules)
    return True