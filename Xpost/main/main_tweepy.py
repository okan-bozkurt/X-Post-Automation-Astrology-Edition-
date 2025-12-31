from google import genai
import random
import os
import tweepy
from dotenv import load_dotenv
import fal_client
import requests

def contentCreator():
    contents = [
        "Retrograde Mercury",
        "Full Moon energy",
        "Scorpio mystery",
        "Hidden talents of Pisces",
        "Saturn return",
        "Leo confidence",
        "Aquarius innovation"
    ]
    selection = random.choice(contents)
    return selection

load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def postPrompt():
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Give me a post about "+contentCreator()+" for sharing on x with 50 words just one post"
    )
    prompt = response.text
    return prompt

def imgPrompt():
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="A surreal, highly detailed fantasy art illustration visually interpreting the concept of " +contentCreator()+". Cosmic and arcane elements, swirling deep colors, ethereal glowing light, dreamlike atmosphere, symbolic imagery, magical realism style."
    )
    prompt = response.text
    return prompt

def download_image(image_url, save_path="generated_image.png"):
    """Download image from URL and save it locally"""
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

def createİmg():
    """Generate image using fal.ai nano-banana"""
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


def post_to_x_with_tweepy(image_file_path, tweet_text):
    """Post to X/Twitter using Tweepy (handles OAuth 1.0a automatically)"""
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


def create_and_post_astrology_content():
    """
    Complete workflow:
    1. Generate astrology post text
    2. Generate image with fal.ai
    3. Download the image
    4. Post to X/Twitter
    """
    try:
        print("\n🌟 Starting Astrology Post Creation...")
        
        # 1. Generate post text
        print("\n📝 Step 1: Generating post text...")
        tweet_text = postPrompt()
        print(f"Generated text: {tweet_text}\n")
        
        # 2. Generate image with fal.ai
        print("🎨 Step 2: Generating image with fal.ai...")
        fal_result = createİmg()
        
        # Extract image URL from fal.ai response
        if 'images' in fal_result and len(fal_result['images']) > 0:
            image_url = fal_result['images'][0]['url']
            print(f"Image generated: {image_url}")
        else:
            print("❌ No image generated by fal.ai")
            return
        
        # 3. Download the image
        print("\n⬇️ Step 3: Downloading image...")
        local_image_path = download_image(image_url, "astrology_post.png")
        
        if not local_image_path:
            print("❌ Failed to download image")
            return
        
        # 4. Post to X/Twitter
        print("\n🐦 Step 4: Posting to X/Twitter...")
        post_to_x_with_tweepy(local_image_path, tweet_text)
        
        print("\n✨ Astrology post creation complete!")
        
    except Exception as e:
        print(f"\n❌ Error in workflow: {e}")


# Run the complete workflow
if __name__ == "__main__":
    create_and_post_astrology_content()
