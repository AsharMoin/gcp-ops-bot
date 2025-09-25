#!/usr/bin/env python3
"""
GCP Monitoring Bot - Main Entry Point

A QnA interface for monitoring GCP environments using Google Gemini API
"""
import sys
import os

from core.bot import create_bot
from core.utils.env_utils import load_environment_variables
from core.alerts.alert_scheduler import start_monitoring, stop_monitoring


def main():
    """
    Main entry point for the GCP Monitoring Bot
    """
    try:
        load_environment_variables()

        chat = create_bot()
        start_monitoring()

        print("GCP Monitoring Bot started. Type 'q', 'quit', or 'exit' to stop.")
        print("-" * 50)

        while True:
            user_prompt = input("User :> ")
            if user_prompt.lower() in ("q", "quit", "exit"):
                break
            resp = chat.send_message(user_prompt)
            print(f"Bot  :> {resp.text}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    
    finally:
        stop_monitoring()
        # Hard coded file name for now
        if os.path.exists("alert_rules.json"):
            os.remove("alert_rules.json")  

    return 0


if __name__ == "__main__":
    sys.exit(main())
