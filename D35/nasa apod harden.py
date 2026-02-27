import os
import json
import time
import logging
import requests
from urllib.parse import urlparse
from dotenv import load_dotenv

# ======================================================
# CONFIG
# ======================================================

APOD_URL = "https://api.nasa.gov/planetary/apod"
IMAGE_DIR = "apod_images"
LOG_FILE = "apod_log.jsonl"
ERROR_LOG_FILE = "apod_error_log.jsonl"

MAX_RETRIES = 5
TIMEOUT = 1
BACKOFF_BASE = 2  # exponential backoff base

# ======================================================
# LOGGING SETUP
# ======================================================

logging.basicConfig(
    filename="apod_fetcher_v2.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ======================================================
# LOAD ENV
# ======================================================

load_dotenv()
NASA_KEY = os.getenv("NASA_API_KEY")

if not NASA_KEY:
    raise ValueError("NASA_API_KEY not found in .env")

# ======================================================
# CUSTOM EXCEPTIONS
# ======================================================

class APIError(Exception):
    pass


class RateLimitError(APIError):
    pass


class InvalidResponseError(APIError):
    pass


# ======================================================
# STRUCTURED JSON ERROR LOG
# ======================================================

def log_json_error(event: dict):
    with open(ERROR_LOG_FILE, "a", encoding="utf-8") as f:
        json.dump(event, f)
        f.write("\n")


# ======================================================
# EXPONENTIAL BACKOFF REQUEST
# ======================================================

def fetch_with_backoff(url, params):

    for attempt in range(MAX_RETRIES):

        try:
            response = requests.get(url, params=params, timeout=TIMEOUT)

            if response.status_code == 200:
                logging.info("APOD request successful")
                return response

            elif response.status_code == 429:
                raise RateLimitError("Rate limit exceeded")

            elif 500 <= response.status_code < 600:
                logging.warning(f"Server error {response.status_code}")

            else:
                raise APIError(f"HTTP {response.status_code}")

        except (requests.Timeout, requests.ConnectionError) as e:
            logging.warning(f"Network error: {e}")

        except RateLimitError as e:
            logging.warning(str(e))

        sleep_time = BACKOFF_BASE ** attempt
        logging.info(f"Retrying in {sleep_time}s...")
        time.sleep(sleep_time)

    logging.critical("Max retries exceeded")
    raise APIError("Failed after retries")


# ======================================================
# SAFE IMAGE DOWNLOAD WITH RETRY
# ======================================================

def save_image_with_retry(url):

    os.makedirs(IMAGE_DIR, exist_ok=True)
    filename = os.path.basename(urlparse(url).path)
    filepath = os.path.join(IMAGE_DIR, filename)

    for attempt in range(MAX_RETRIES):

        try:
            response = requests.get(url, timeout=TIMEOUT)

            if response.status_code == 200:
                with open(filepath, "wb") as f:
                    f.write(response.content)

                logging.info(f"Image saved: {filepath}")
                return filepath

            else:
                logging.warning(f"Image HTTP {response.status_code}")

        except Exception as e:
            logging.warning(f"Image download failed: {e}")

        sleep_time = BACKOFF_BASE ** attempt
        time.sleep(sleep_time)

    raise APIError("Image download failed after retries")


# ======================================================
# VALIDATE APOD JSON
# ======================================================

def validate_apod_data(data):

    required_keys = ["date", "title", "media_type", "url"]

    for key in required_keys:
        if key not in data:
            raise InvalidResponseError(f"Missing key: {key}")


# ======================================================
# MAIN
# ======================================================

def main():

    params = {"api_key": NASA_KEY}

    try:
        response = fetch_with_backoff(APOD_URL, params)
        apod_data = response.json()

        validate_apod_data(apod_data)

        date = apod_data["date"]
        title = apod_data["title"]
        media_type = apod_data["media_type"]
        url = apod_data["url"]

        print(f"\nDate: {date}")
        print(f"Title: {title}")
        print(f"Media Type: {media_type}")

        saved_path = None

        if media_type == "image":
            saved_path = save_image_with_retry(url)
            print(f"Image saved at: {saved_path}")
        else:
            logging.info("Media is not image — skipped download")

        log_entry = {
            "date": date,
            "title": title,
            "media_type": media_type,
            "url": url,
            "saved_path": saved_path,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }

        with open(LOG_FILE, "a", encoding="utf-8") as f:
            json.dump(log_entry, f)
            f.write("\n")

        logging.info("APOD logged successfully")

    except Exception as e:

        error_event = {
            "error": str(e),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }

        log_json_error(error_event)
        logging.error(str(e))

        print("Error occurred. Check logs.")


if __name__ == "__main__":
    main()