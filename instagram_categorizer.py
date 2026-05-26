#!/usr/bin/env python3
"""
Instagram Auto-Categorizer

Fetches Instagram posts and categorizes them by hashtags in their captions.
Supports both real Instagram API and mock data for offline testing.

Usage:
    python3 instagram_categorizer.py --mock  # Use mock data
    python3 instagram_categorizer.py --access_token YOUR_TOKEN --user_id YOUR_USER_ID  # Use real API
"""

import argparse
import json
import os
from collections import defaultdict
import requests


def fetch_instagram_posts(access_token, user_id):
    """Fetch Instagram posts using the Graph API."""
    url = f"https://graph.instagram.com/{user_id}/media"
    params = {
        "fields": "caption,id",
        "access_token": access_token
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()


def fetch_mock_posts():
    """Return mock Instagram posts for offline testing."""
    return {
        "data": [
            {
                "id": "1",
                "caption": "Just posted a new recipe! #food #cooking #recipe"
            },
            {
                "id": "2",
                "caption": "Check out my new photography setup. #photography #camera #gear"
            },
            {
                "id": "3",
                "caption": "Throwback to last summer! #travel #summer #vacation"
            },
            {
                "id": "4",
                "caption": "Working on a new project. Stay tuned! #coding #programming #tech"
            }
        ]
    }


def extract_hashtags(posts_data):
    """Extract hashtags from Instagram posts and categorize them."""
    hashtag_categories = defaultdict(list)
    
    for post in posts_data["data"]:
        if "caption" not in post:
            continue
        
        caption = post["caption"]
        words = caption.split()
        hashtags = [word.strip("#").lower() for word in words if word.startswith("#")]
        
        for hashtag in hashtags:
            hashtag_categories[hashtag].append(post["id"])
    
    return hashtag_categories


def save_categories(hashtag_categories, output_file="categories.json"):
    """Save categorized hashtags to a JSON file."""
    with open(output_file, "w") as f:
        json.dump(hashtag_categories, f, indent=4)
    print(f"Categories saved to {output_file}")


def main():
    parser = argparse.ArgumentParser(description="Instagram Auto-Categorizer")
    parser.add_argument("--mock", action="store_true", help="Use mock data instead of real API")
    parser.add_argument("--access_token", type=str, help="Instagram Graph API access token")
    parser.add_argument("--user_id", type=str, help="Instagram user ID")
    args = parser.parse_args()
    
    if args.mock:
        print("Using mock data...")
        posts_data = fetch_mock_posts()
    else:
        if not args.access_token or not args.user_id:
            print("Error: --access_token and --user_id are required for real API usage.")
            return
        print("Fetching posts from Instagram API...")
        posts_data = fetch_instagram_posts(args.access_token, args.user_id)
    
    hashtag_categories = extract_hashtags(posts_data)
    save_categories(hashtag_categories)


if __name__ == "__main__":
    main()