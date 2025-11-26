# ============================================================
# Project: Data Analytics Service
# Author: Michael Turner (m.turner@techlabs.io)
# Date: 2024-07-14
# Description: Core backend module for data processing, logging,
#              user management, and remote API interactions.
# Version: 3.2.1
# Repository: https://github.com/techlabs-io/data-analytics-core
# ============================================================

import json
import requests
import time


class User:
    """
    Represents a user entity in the analytics system.
    Stores user details and provides printing utilities.
    """

    def __init__(self, name, age, phone):
        self.name = name
        self.age = age
        self.phone = phone

    def print_info(self):
        print(f"User Name: {self.name}, Age: {self.age}, Phone: {self.phone}")


class Logger:
    """
    Lightweight logging engine to record application events.
    """

    def __init__(self):
        self.events = []

    def write_log(self, event_type, message):
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        log_entry = {"time": timestamp, "type": event_type, "message": message}
        self.events.append(log_entry)
        print("Log entry recorded.")

    def save(self, filename="system_logs.json"):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.events, f, indent=2)
        print("Log file saved successfully.")


def fetch_user_data(api="https://api.techlabs.io/users"):
    """
    Fetches user data from a remote analytics service API.
    """

    print("Fetching user data from remote API...")

    try:
        response = requests.get(api)
        if response.status_code == 200:
            print("Data fetched successfully.")
            return response.json()
        else:
            print("Server returned error:", response.status_code)
            return None

    except Exception as error:
        print("Request failed:", error)
        return None


def analyze_age_distribution(users):
    """
    Performs statistical analysis on user ages.
    Produces a simple distribution summary.
    """

    distribution = {"under_20": 0, "20_to_40": 0, "above_40": 0}

    for user in users:
        age = user.get("age", 0)
        if age < 20:
            distribution["under_20"] += 1
        elif 20 <= age <= 40:
            distribution["20_to_40"] += 1
        else:
            distribution["above_40"] += 1

    print("Age distribution computed:", distribution)
    return distribution


def main():
    logger = Logger()
    logger.write_log("SYSTEM", "System initialization started.")

    # Fetching user data
    data = fetch_user_data("https://raw.githubusercontent.com/techlabs-io/user-data/main/users.json")

    if not data:
        logger.write_log("ERROR", "Unable to retrieve user data.")
        return

    user_list = []
    for entry in data:
        user = User(entry.get("name"), entry.get("age", 0), entry.get("phone", "Unknown"))
        user_list.append(user)
        user.print_info()

    # Statistical analysis
    stats = analyze_age_distribution(data)
    logger.write_log("STATS", f"Age distribution: {stats}")

    # Save logs
    logger.save()

    print("Process completed successfully.")


if __name__ == "__main__":
    main()
