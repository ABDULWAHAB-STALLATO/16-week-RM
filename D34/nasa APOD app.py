import os
import json
import time
import requests
from urllib.parse import urlparse
from dotenv import load_dotenv


APOD_URL = "https://api.nasa.gov/planetary/apod"
IMAGE_DIR = "apod_images"
LOG_FILE = "apod_log.jsonl"
RETRIES = 3
TIMEOUT = 10


# ==============================
# LOAD ENV
# ==============================

load_dotenv()
NASA_KEY = os.getenv("NASA_API_KEY")

if not NASA_KEY:
    raise ValueError("NASA_API_KEY not found in .env")


# ==============================
# HELPERS
# ==============================

def fetch_with_retry(url, params):
    for attempt in range(RETRIES):
        try:
            response = requests.get(url, params=params, timeout=TIMEOUT)
            response.raise_for_status()
            return response
        except requests.RequestException as e:
            print(f"Attempt {attempt+1} failed: {e}")
            time.sleep(2)

    raise Exception("All retries failed.")


def get_filename_from_url(url):
    parsed = urlparse(url)
    return os.path.basename(parsed.path)


def save_image(url):
    os.makedirs(IMAGE_DIR, exist_ok=True)
    filename = get_filename_from_url(url)
    filepath = os.path.join(IMAGE_DIR, filename)

    response = requests.get(url, timeout=TIMEOUT)
    response.raise_for_status()

    with open(filepath, "wb") as f:
        f.write(response.content)

    return filepath


def append_to_log(data):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        json.dump(data, f)
        f.write("\n")


# ==============================
# MAIN LOGIC
# ==============================

def main():

    params = {
        "api_key": NASA_KEY
    }

    response = fetch_with_retry(APOD_URL, params)
    apod_data = response.json()

    date = apod_data.get("date")
    title = apod_data.get("title")
    media_type = apod_data.get("media_type")
    url = apod_data.get("url")

    print(f"Date: {date}")
    print(f"Title: {title}")
    print(f"Media Type: {media_type}")

    saved_path = None

    if media_type == "image":
        saved_path = save_image(url)
        print(f"Image saved at: {saved_path}")
    else:
        print("Media is not an image. Skipping download.")

    log_entry = {
        "date": date,
        "title": title,
        "media_type": media_type,
        "url": url,
        "saved_path": saved_path,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    append_to_log(log_entry)
    print("Logged to apod_log.jsonl")


if __name__ == "__main__":
    main()