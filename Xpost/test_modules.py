"""
Test Module for Xpost Package
Tests individual functions from each module
"""

import sys
import os

# Add parent directory to path so we can import Xpost
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Xpost.content_creator import contentCreator
from Xpost.prompt_generator import postPrompt, imgPrompt
from Xpost.image_handler import createImage, download_image
from Xpost.twitter_poster import post_to_x_with_tweepy


def test_content_creator():
    """Test content creator function"""
    print("\n" + "="*60)
    print("🧪 Testing Content Creator")
    print("="*60)
    
    topic = contentCreator()
    print(f"✅ Random topic selected: {topic}")
    return topic


def test_prompt_generator():
    """Test prompt generation functions"""
    print("\n" + "="*60)
    print("🧪 Testing Prompt Generator")
    print("="*60)
    
    print("\n📝 Generating post prompt...")
    post = postPrompt()
    print(f"✅ Post generated:\n{post}\n")
    
    print("🎨 Generating image prompt...")
    img = imgPrompt()
    print(f"✅ Image prompt generated:\n{img}\n")
    
    return post, img


def test_image_generation():
    """Test image generation with fal.ai"""
    print("\n" + "="*60)
    print("🧪 Testing Image Generation (fal.ai)")
    print("="*60)
    
    print("\n🎨 Generating image...")
    result = createImage()
    
    if 'images' in result and len(result['images']) > 0:
        image_url = result['images'][0]['url']
        print(f"✅ Image generated: {image_url}")
        
        # Test download
        print("\n⬇️ Downloading image...")
        local_path = download_image(image_url, "test_image.png")
        
        if local_path:
            print(f"✅ Image downloaded to: {local_path}")
            return local_path
        else:
            print("❌ Failed to download image")
            return None
    else:
        print("❌ No image generated")
        return None


def test_twitter_auth():
    """Test Twitter authentication only (no posting)"""
    print("\n" + "="*60)
    print("🧪 Testing Twitter Authentication")
    print("="*60)
    
    import tweepy
    from dotenv import load_dotenv
    
    load_dotenv()
    
    api_key = os.getenv("TWITTER_API_KEY")
    api_secret = os.getenv("TWITTER_API_SECRET")
    access_token = os.getenv("TWITTER_ACCESS_TOKEN")
    access_token_secret = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")
    
    if not all([api_key, api_secret, access_token, access_token_secret]):
        print("❌ Missing Twitter credentials in .env file!")
        return False
    
    try:
        auth = tweepy.OAuth1UserHandler(api_key, api_secret, access_token, access_token_secret)
        api = tweepy.API(auth)
        me = api.verify_credentials()
        
        print(f"✅ Authentication successful!")
        print(f"   Logged in as: @{me.screen_name}")
        print(f"   Account name: {me.name}")
        return True
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return False


def run_all_tests(skip_image=False, skip_twitter=False):
    """
    Run all tests
    
    Args:
        skip_image (bool): Skip image generation test (saves time/credits)
        skip_twitter (bool): Skip Twitter posting test
    """
    print("\n" + "="*60)
    print("🚀 STARTING XPOST MODULE TESTS")
    print("="*60)
    
    # Test 1: Content Creator
    test_content_creator()
    
    # Test 2: Prompt Generator
    test_prompt_generator()
    
    # Test 3: Image Generation (optional)
    if not skip_image:
        test_image_generation()
    else:
        print("\n⏭️ Skipping image generation test")
    
    # Test 4: Twitter Auth (optional)
    if not skip_twitter:
        test_twitter_auth()
    else:
        print("\n⏭️ Skipping Twitter authentication test")
    
    print("\n" + "="*60)
    print("✨ ALL TESTS COMPLETED")
    print("="*60)


if __name__ == "__main__":
    # Run tests
    # Set skip_image=True to save fal.ai credits
    # Set skip_twitter=False to test Twitter auth
    run_all_tests(skip_image=False, skip_twitter=False)
