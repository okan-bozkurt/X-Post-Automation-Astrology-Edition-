from dotenv import load_dotenv
import os
import tweepy
from main_tweepy import postPrompt, createİmg, download_image 
from google import genai
load_dotenv()

# Test script to verify Tweepy authentication works
print("Testing Tweepy authentication...")

api_key = os.getenv("TWITTER_API_KEY") 
api_secret = os.getenv("TWITTER_API_SECRET")
access_token = os.getenv("TWITTER_ACCESS_TOKEN")
access_token_secret = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")

print(f"API Key: {api_key[:10]}...")
print(f"Access Token: {access_token[:10]}...")
load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

try:
    prmpt = postPrompt()
    
    
    # Create API v1.1 client (for media upload)
    auth = tweepy.OAuth1UserHandler(api_key, api_secret, access_token, access_token_secret)
    api = tweepy.API(auth)
    
    # Verify credentials
    me = api.verify_credentials()
    print(f"\n✅ Authentication successful!")
    print(f"Logged in as: @{me.screen_name}")
    print(f"Account name: {me.name}")
    
    # Test media upload with existing image
    if os.path.exists("astrology_post.png"):
        print("\n📤 Testing media upload...")
        media = api.media_upload(filename="astrology_post.png")
        print(f"✅ Image uploaded! Media ID: {media.media_id_string}")
        
        # Create v2 client for posting tweet
        client = tweepy.Client(
            consumer_key=api_key,
            consumer_secret=api_secret,
            access_token=access_token,
            access_token_secret=access_token_secret
        )
        
        print("\n🐦 Posting test tweet...")
        response = client.create_tweet(
            text=prmpt,
            media_ids=[media.media_id_string]
        )
        print(f"✅ Tweet posted! ID: {response.data['id']}")
        print(f"View at: https://twitter.com/{me.screen_name}/status/{response.data['id']}")
    else:
        print("\n⚠️ No astrology_post.png found - skipping media upload test")
        
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
