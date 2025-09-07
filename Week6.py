import requests
import os
from urllib.parse import urlparse

def download_image():
    """
    Prompts the user for an image URL, downloads the image, and saves it
    to a directory named 'Fetched_Images'.
    """
    try:
        # Prompt the user for a URL
        image_url = input("Please enter the URL of the image you want to download: ").strip()
        if not image_url:
            print("❌ Error: No URL was provided.")
            return

        print(f"⌛ Attempting to download image from: {image_url}")

        # Send a GET request to the URL
        response = requests.get(image_url, stream=True)
        response.raise_for_status()  # This will raise an HTTPError for bad responses (4xx or 5xx)

        # Create the directory if it doesn't exist
        save_dir = "Fetched_Images"
        os.makedirs(save_dir, exist_ok=True)
        print(f"📁 Directory '{save_dir}' is ready.")

        # Extract or generate a filename
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)
        if not filename or '.' not in filename:
            # Generate a generic filename if the URL path doesn't have one
            # The URL's path might not end in a filename (e.g., 'https://example.com/image/')
            ext = response.headers.get('content-type', '').split('/')[-1]
            if ext in ['jpeg', 'jpg', 'png', 'gif', 'bmp']:
                filename = f"image_{os.path.basename(os.path.dirname(parsed_url.path))}.{ext}"
            else:
                filename = "downloaded_image.jpg"
                
        # Handle cases where the path is empty, which can happen with certain URLs
        if not filename:
            filename = "downloaded_image.jpg"

        save_path = os.path.join(save_dir, filename)

        # Save the image in binary write mode
        with open(save_path, 'wb') as file:
            for chunk in response.iter_content(1024):
                file.write(chunk)
        
        print(f"✅ Success! Image downloaded and saved to: {save_path}")

    except requests.exceptions.RequestException as e:
        print(f"❌ Error: Could not download the image. Reason: {e}")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    download_image()