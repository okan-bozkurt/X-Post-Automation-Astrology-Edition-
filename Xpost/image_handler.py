"""
Image Handler Module
Handles image generation with fal.ai and downloading images
"""

import requests
import fal_client
from .prompt_generator import imgPrompt


def download_image(image_url, save_path="generated_image.png"):
    """
    Download image from URL and save it locally
    
    Args:
        image_url (str): URL of the image to download
        save_path (str): Local path to save the image
        
    Returns:
        str: Path to saved image file, or None if failed
    """
    try:
        print(f"Downloading image from: {image_url}")
        response = requests.get(image_url, stream=True)
        response.raise_for_status()
        
        with open(save_path, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
        
        print(f"✅ Image saved to: {save_path}")
        return save_path
    except Exception as e:
        print(f"❌ Error downloading image: {e}")
        return None


def createImage():
    """
    Generate image using fal.ai nano-banana model
    
    Returns:
        dict: fal.ai API response containing generated image data
    """
    def on_queue_update(update):
        if isinstance(update, fal_client.InProgress):
            for log in update.logs:
                print(log["message"])

    result = fal_client.subscribe(
        "fal-ai/nano-banana",
        arguments={
            "prompt": imgPrompt()
        },
        with_logs=True,
        on_queue_update=on_queue_update,
    )
    return result
