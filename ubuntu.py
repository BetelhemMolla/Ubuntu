import requests
import os
from urllib.parse import urlparse

# Directory to save fetched images
SAVE_DIR = "Fetched_Images"

def fetch_image(url, downloaded_files):
    """
    Fetches an image from a URL and saves it if not a duplicate.
    """
    try:
        # Send GET request with a user-agent to mimic a browser
        headers = {'User-Agent': 'Ubuntu-Image-Fetcher/1.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise exception for bad status codes
        
        # Check content type to ensure it's an image
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image'):
            print(f"✗ Skipping URL (not an image): {url}")
            return
        
        # Check content length (optional precaution, skip huge files)
        content_length = response.headers.get('Content-Length')
        if content_length and int(content_length) > 10_000_000:  # 10 MB limit
            print(f"✗ Skipping URL (file too large): {url}")
            return
        
        # Extract filename
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename:
            filename = "downloaded_image.jpg"
        
        # Prevent duplicates
        if filename in downloaded_files:
            print(f"✗ Duplicate detected, skipping: {filename}")
            return
        
        # Save the image
        filepath = os.path.join(SAVE_DIR, filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)
        
        downloaded_files.add(filename)
        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}\n")
        
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for URL {url}: {e}")
    except Exception as e:
        print(f"✗ An error occurred for URL {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Ensure save directory exists
    os.makedirs(SAVE_DIR, exist_ok=True)
    
    # Ask user for URLs (comma-separated)
    urls_input = input("Please enter image URLs (separate multiple URLs with commas): ")
    urls = [url.strip() for url in urls_input.split(",") if url.strip()]
    
    downloaded_files = set()  # Track downloaded filenames to avoid duplicates
    
    for url in urls:
        fetch_image(url, downloaded_files)
    
    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
