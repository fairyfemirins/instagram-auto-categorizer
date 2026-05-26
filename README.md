# Instagram Auto-Categorizer

## Overview
A Python tool to auto-categorize Instagram posts by hashtags in their captions. Supports both real Instagram API and mock data for offline testing.

## Use Case
- **Content Creators:** Organize saved/liked posts by topic.
- **Marketers:** Analyze trending hashtags in a niche.
- **Researchers:** Study hashtag usage patterns.

## Features
- Fetches posts from Instagram using the Graph API.
- Categorizes posts by hashtags in their captions.
- Supports mock data for offline testing.
- Saves results to a JSON file.

## Technical Architecture
1. **Input:** Instagram posts (real API or mock data).
2. **Processing:** Extract hashtags from captions and categorize posts.
3. **Output:** JSON file mapping hashtags to post IDs.

## Requirements
- Python 3.8+
- `requests` library (for real API usage)

## Installation
```bash
pip install requests
```

## Usage
### Mock Data (Offline Testing)
```bash
python3 instagram_categorizer.py --mock
```

### Real Instagram API
```bash
python3 instagram_categorizer.py --access_token YOUR_ACCESS_TOKEN --user_id YOUR_USER_ID
```

## Output
The script generates a `categories.json` file with the following structure:
```json
{
    "hashtag1": ["post_id1", "post_id2"],
    "hashtag2": ["post_id3"]
}
```

## Limitations
- Requires Instagram Graph API access for real data.
- Mock data is static and limited.

## Future Improvements
- Add support for pagination (fetch more than 25 posts).
- Integrate with other social media platforms (e.g., Twitter, TikTok).
- Add a frontend for visualizing categories.

## License
MIT