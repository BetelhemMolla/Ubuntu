# Ubuntu Image Fetcher 🖼️

## Overview
The **Ubuntu Image Fetcher** is a Python tool for mindfully collecting images from the web.  
It allows users to fetch multiple images at once, ensures safe downloads, and prevents duplicates—while respecting Ubuntu principles of community and connection.

---

## Features & Enhancements

### 1. Multiple URL Handling
- Users can input several image URLs at once, separated by commas.
- The program fetches each image individually and saves it.

### 2. Duplicate Prevention
- Tracks downloaded filenames using a set.
- Skips saving an image if a file with the same name already exists, preventing accidental overwrites.

### 3. Safety Precautions
- Checks the HTTP `Content-Type` header to ensure the URL points to an image.
- Checks the `Content-Length` header to avoid downloading very large files (default limit: 10 MB).
- Uses a custom `User-Agent` header to mimic a browser request and reduce connection errors.

### 4. HTTP Header Awareness
- **Content-Type**: Ensures only image files are saved.  
- **Content-Length**: Optional precaution to avoid downloading excessively large files.

### 5. Error Handling
- Gracefully handles network issues (`requests.exceptions.RequestException`).  
- Handles other unexpected errors (`Exception`).  
- Provides clear terminal messages for success, errors, or skipped URLs.

---

## How to Use
1. Clone the repository:
```bash
git clone https://github.com/BetelhemMolla/ubuntu-image-fetcher.git

cd ubuntu-image-fetcher

python ubuntu_image_fetcher.py

https://example.com/ubuntu-wallpaper.jpg, https://example.com/logo.png

