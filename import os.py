import os
import requests
from urllib.parse import urlparse
from pathlib import Path

def fetch_image():
    url = input("Enter the image URL: ").strip()

    # Create directory if it doesn't exist
    save_dir = Path("Fetched_Images")
    save_dir.mkdir(exist_ok=True)

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raise an error for bad status codes

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"

        # Save image
        image_path = save_dir / filename
        with open(image_path, "wb") as f:
            f.write(response.content)

        print(f"✅ Image saved to: {image_path}")

    except requests.exceptions.MissingSchema:
        print("❌ Invalid URL format. Please include http:// or https://")
    except requests.exceptions.ConnectionError:
        print("❌ Failed to connect. Please check your internet or the URL.")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP error occurred: {e}")
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Try again later.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()