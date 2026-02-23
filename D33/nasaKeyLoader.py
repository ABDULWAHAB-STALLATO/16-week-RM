# day33_env_setup.py

import os
import sys
from pathlib import Path
from dotenv import load_dotenv


def mask_key(key: str) -> str:
    """
    Masks an API key, showing only first and last 3 characters.
    """
    if not key:
        return None

    if len(key) <= 6:
        return "***"

    return key[:3] + "*" * (len(key) - 6) + key[-3:]


def extract_all_nasa_keys():
    """
    Extracts all environment variables that match NASA_*_KEY pattern.
    """

    nasa_keys = {}

    for var_name, value in os.environ.items():
        # print(os.environ.items())
        # Condition: starts with NASA_ and ends with _KEY
        if var_name.startswith("NASA_") and var_name.endswith("_KEY"):
            nasa_keys[var_name] = value

    return nasa_keys


def main():
    # Load .env from script directory
    env_path = Path(__file__).parent / ".env"
    load_dotenv(dotenv_path=env_path)

    nasa_keys = extract_all_nasa_keys()

    if not nasa_keys:
        print("❌ No NASA keys found in environment.")
        sys.exit(1)

    print("🚀 Found NASA Keys:\n")

    for key_name, key_value in nasa_keys.items():
        masked = mask_key(key_value)

        print(f"🔑 {key_name}")
        print(f"   🔐 Masked: {masked}")
        print(f"   📏 Length: {len(key_value)} characters\n")


if __name__ == "__main__":
    main()