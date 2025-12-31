"""
Prompt Generator Module
Handles AI prompt generation for posts and images using Google Gemini
"""

import os
from google import genai
from dotenv import load_dotenv
from .content_creator import contentCreator

# Load environment variables
load_dotenv()

# Initialize Gemini client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))


def postPrompt():
    """
    Generate a post text about a random astrology topic
    
    Returns:
        str: Generated post text (20 words)
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Give me a post about {contentCreator()} for sharing on x with 20 words just one post"
    )
    prompt = response.text
    return prompt


def imgPrompt():
    """
    Generate an image prompt for astrology visualization
    
    Returns:
        str: Generated image prompt for AI image generation
    """
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"A surreal, highly detailed fantasy art illustration visually interpreting the concept of {contentCreator()}. Cosmic and arcane elements, swirling deep colors, ethereal glowing light, dreamlike atmosphere, symbolic imagery, magical realism style. max 350 words"
    )
    prompt = response.text
    return prompt
