import requests
import webbrowser
from datetime import datetime
from time import sleep

# ==============================
# CONFIG
# ==============================

NASA_API_KEY = "yKzoEQxbFYQJ8hIEN9ITMmvZL9UFLUHzt027yP0w"  # ⚠ Replace with new key
BASE_APOD_URL = "https://api.nasa.gov/planetary/apod"
ASTRO_URL = "http://api.open-notify.org/astros.json"
MARS_BASE_URL = "https://api.nasa.gov/mars-photos/api/v1"

ROVER_NAME = "Curiosity"  # Must be capitalized

# ==============================
# SAFE REQUEST FUNCTION
# ==============================

def safe_get(url, params=None, timeout=10):
    try:
        response = requests.get(url, params=params, timeout=timeout)

        print("\n--- REQUEST INFO ---")
        print("URL:", response.url)
        print("Status Code:", response.status_code)

        if response.status_code != 200:
            print("❌ Request failed!")
            return None

        return response.json()

    except requests.exceptions.Timeout:
        print("⏳ Request timed out!")
    except requests.exceptions.ConnectionError:
        print("🌐 Connection error!")
    except requests.exceptions.RequestException as e:
        print("⚠ General request error:", e)

    return None


# ==============================
# 1️⃣ APOD – 10 DIFFERENT YEARS
# ==============================

print("\n==============================")
print("APOD – 10 Different Years")
print("==============================")

today = datetime.today()
month_day = today.strftime("%m-%d")

years = list(range(2015, 2025))

for year in years:
    date_string = f"{year}-{month_day}"

    params = {
        "api_key": NASA_API_KEY,
        "date": date_string
    }

    data = safe_get(BASE_APOD_URL, params=params)

    if data:
        print(f"\n📅 Date: {date_string}")
        print("Title:", data.get("title"))
        print("Media Type:", data.get("media_type"))

        if data.get("media_type") == "image":
            webbrowser.open(data.get("url"))
            sleep(1)
        else:
            print("🎥 Skipping video.")


# ==============================
# 2️⃣ ASTRONAUTS IN SPACE
# ==============================

print("\n==============================")
print("Astronauts Currently in Space")
print("==============================")

astro_data = safe_get(ASTRO_URL)

if astro_data:
    print(f"\n👨‍🚀 Total Astronauts: {astro_data.get('number')}")
    for person in astro_data.get("people", []):
        print("-", person.get("name"))


# ==============================
# 3️⃣ MARS ROVER PHOTOS (SOL BASED)
# ==============================

print("\n==============================")
print("Mars Rover Photos (SOL Based)")
print("==============================")

def get_latest_sol(rover):
    manifest_url = f"{MARS_BASE_URL}/manifests/{rover}"
    params = {"api_key": NASA_API_KEY}

    data = safe_get(manifest_url, params=params)

    if data:
        return data.get("photo_manifest", {}).get("max_sol")

    return None


def fetch_photos_by_sol(rover, sol):
    photos_url = f"{MARS_BASE_URL}/rovers/{rover.lower()}/photos"

    params = {
        "api_key": NASA_API_KEY,
        "sol": sol
    }

    data = safe_get(photos_url, params=params)

    if data:
        return data.get("photos", [])

    return []


latest_sol = get_latest_sol(ROVER_NAME)

if not latest_sol:
    print("❌ Could not retrieve latest sol.")
else:
    print(f"✔ Latest SOL: {latest_sol}")

    photos = fetch_photos_by_sol(ROVER_NAME, latest_sol)

    # If no photos, try previous sols
    attempts = 0
    sol_to_try = latest_sol

    while not photos and attempts < 5:
        sol_to_try -= 1
        print(f"⚠ No photos for SOL {sol_to_try+1}. Trying SOL {sol_to_try}...")
        photos = fetch_photos_by_sol(ROVER_NAME, sol_to_try)
        attempts += 1

    if photos:
        print(f"\n📸 Total Photos Found: {len(photos)}")
        print("Opening first 10 photos...\n")

        for index, photo in enumerate(photos[:10]):
            print(f"{index+1}. Rover:", photo.get("rover", {}).get("name"))
            print("   Camera:", photo.get("camera", {}).get("full_name"))
            print("   SOL:", photo.get("sol"))
            print("   Opening in browser...\n")

            webbrowser.open(photo.get("img_src"))
            sleep(1)
    else:
        print("❌ No photos found in recent sols.")


print("\n==============================")
print("Mini Project Completed Successfully")
print("==============================")
