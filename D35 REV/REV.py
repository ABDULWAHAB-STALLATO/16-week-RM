import requests
import os
import json
import time
from dotenv import load_dotenv
from pathlib import Path


REQUIRED_ENV_KEYS = ["MY_NAME", "MY_AGE", "MY_CITY", "MY_PROFESSION"]

def get_ip_info():
    try:
        response = requests.get("https://httpbin.org/ip", timeout=10)
        response.raise_for_status()
        data = response.json()
        print("IP Information:", data["origin"])
    except requests.exceptions.RequestException as e:
        print("Error fetching IP info:", e)


def load_profile_env():
    candidate_paths = [
        Path(__file__).resolve().parent / ".env",
        Path.cwd() / ".env",
    ]

    env_path = next((path for path in candidate_paths if path.exists()), None)

    if env_path is None:
        print(
            "Warning: .env file not found. Checked: "
            + ", ".join(str(path) for path in candidate_paths)
        )
    else:
        load_dotenv(dotenv_path=env_path, override=True)

    values = {key: os.getenv(key) for key in REQUIRED_ENV_KEYS}
    missing_keys = [key for key, value in values.items() if not value]
    return values, missing_keys

def write_data(data):
    with open("my_log.jsonl", "a") as f:
        f.write(json.dumps(data) + "\n")

if __name__ == "__main__":
    env_values, missing = load_profile_env()

    if missing:
        print(f"Missing env keys: {', '.join(missing)}")

    get_ip_info()
    print(f"Name: {env_values['MY_NAME']}")
    print(f"Age: {env_values['MY_AGE']}")
    print(f"City: {env_values['MY_CITY']}")
    print(f"Profession: {env_values['MY_PROFESSION']}")
    # print(env_values)
    print("start time:", time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))
    for _ in range(5000):
        write_data(env_values)
    print("end time:", time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()))