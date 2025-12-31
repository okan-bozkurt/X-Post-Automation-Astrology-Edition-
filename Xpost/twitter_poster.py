"""
Twitter Poster Module
Handles posting content to X/Twitter using Tweepy
"""

import os
import tweepy
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


def post_to_x_with_tweepy(image_file_path, tweet_text):
    """
    Post to X/Twitter using Tweepy (handles OAuth 1.0a automatically)
    
    Args:
        image_file_path (str): Path to image file to upload
        tweet_text (str): Text content for the tweet
        
    Returns:
        tweepy.Response: API response object, or None if failed
    """
    try:
        # Get credentials from environment
        api_key = os.getenv("TWITTER_API_KEY") 
        api_secret = os.getenv("TWITTER_API_SECRET")
        access_token = os.getenv("TWITTER_ACCESS_TOKEN")
        access_token_secret = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")
        
        # Verify credentials are loaded
        if not all([api_key, api_secret, access_token, access_token_secret]):
            print("❌ Missing Twitter credentials in .env file!")
            return None
        
        print(f"🔑 Using API Key: {api_key[:10]}...")
        
        # Create API v1.1 client (for media upload)
        auth = tweepy.OAuth1UserHandler(api_key, api_secret, access_token, access_token_secret)
        api = tweepy.API(auth)
        
        # Verify credentials work
        me = api.verify_credentials()
        print(f"✅ Authenticated as: @{me.screen_name}")
        
        # Upload media
        print("📤 Uploading image...")
        media = api.media_upload(filename=image_file_path)
        print(f"✅ Image uploaded! Media ID: {media.media_id_string}")
        
        # Create v2 client for posting tweet
        client = tweepy.Client(
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_token_secret
        )
        
        # Post tweet with media
        print("🐦 Posting tweet...")
        response = client.create_tweet(
            text=tweet_text,
            media_ids=[media.media_id_string]
        )
        
        print(f"✅ Successfully posted to X! Tweet ID: {response.data['id']}")
        print(f"View at: https://twitter.com/{me.screen_name}/status/{response.data['id']}")
        return response
        
    except Exception as e:
        print(f"❌ Error posting to X: {e}")
        import traceback
        traceback.print_exc()
        return None
