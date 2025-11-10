"""
Text Data Collector for Mental Health Analysis
Collects and processes text data from social media and other sources
"""

import pandas as pd
import requests
import json
import os
import sys
import time
from typing import List, Dict
from datetime import datetime

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

try:
    import tweepy
    TWITTER_AVAILABLE = True
except ImportError:
    TWITTER_AVAILABLE = False

from mental_health_ai.config import TEXT_DATA_DIR, TWITTER_API_KEY, TWITTER_API_SECRET

class TextDataCollector:
    """Collects text data for mental health analysis"""
    
    def __init__(self):
        self.text_data_dir = TEXT_DATA_DIR
        os.makedirs(self.text_data_dir, exist_ok=True)
        
    def collect_from_csv(self, csv_path: str, text_column: str = None, label_column: str = None):
        """
        Collect text data from CSV file
        
        Args:
            csv_path: Path to CSV file
            text_column: Name of column containing text (auto-detect if None)
            label_column: Name of column containing labels (auto-detect if None)
        """
        try:
            df = pd.read_csv(csv_path, encoding='utf-8', on_bad_lines='skip')
        except Exception as e:
            print(f"Error reading CSV: {str(e)}")
            return []
        
        # Auto-detect columns if not provided
        if text_column is None:
            for col in ['text', 'Text', 'TEXT', 'content', 'Content', 'post', 'Post']:
                if col in df.columns:
                    text_column = col
                    break
        
        if label_column is None:
            for col in ['target', 'Target', 'TARGET', 'label', 'Label', 'LABEL', 'depression', 'Depression']:
                if col in df.columns:
                    label_column = col
                    break
        
        if text_column is None:
            print(f"Could not find text column. Available columns: {df.columns.tolist()}")
            return []
        
        data = []
        for idx, row in df.iterrows():
            try:
                text = str(row[text_column])
                
                # Skip empty or very short texts
                if len(text.strip()) < 10:
                    continue
                
                # Determine label
                if label_column and label_column in df.columns:
                    target = row[label_column]
                    # Map target: 1 = depression, 0 = normal
                    if pd.notna(target):
                        label = "depression" if int(target) == 1 else "normal"
                    else:
                        label = "depression"  # Default for depression subreddit data
                else:
                    # Default to depression if no label column (since it's from depression subreddit)
                    label = "depression"
                
                data.append({
                    "text": text,
                    "label": label,
                    "source": "csv",
                    "timestamp": datetime.now().isoformat()
                })
            except Exception as e:
                continue  # Skip problematic rows
        
        # Save collected data
        output_path = os.path.join(self.text_data_dir, "collected_text_data.json")
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"Collected {len(data)} text samples from CSV")
        return data
    
    def collect_from_twitter(self, keywords: List[str], max_tweets: int = 1000):
        """
        Collect tweets related to mental health keywords
        
        Args:
            keywords: List of keywords to search for
            max_tweets: Maximum number of tweets to collect
        """
        if not TWITTER_AVAILABLE:
            print("Tweepy not installed. Install with: pip install tweepy")
            return []
        
        if not TWITTER_API_KEY or not TWITTER_API_SECRET:
            print("Twitter API keys not configured. Skipping Twitter collection.")
            return []
        
        try:
            # Initialize Twitter API
            auth = tweepy.OAuthHandler(TWITTER_API_KEY, TWITTER_API_SECRET)
            api = tweepy.API(auth, wait_on_rate_limit=True)
            
            tweets_data = []
            for keyword in keywords:
                query = f"{keyword} -filter:retweets"
                tweets = tweepy.Cursor(api.search_tweets, q=query, lang="en", tweet_mode="extended").items(max_tweets)
                
                for tweet in tweets:
                    tweets_data.append({
                        "text": tweet.full_text,
                        "label": keyword,
                        "source": "twitter",
                        "timestamp": tweet.created_at.isoformat(),
                        "user_id": tweet.user.id,
                        "tweet_id": tweet.id
                    })
                
                time.sleep(1)  # Rate limiting
            
            # Save collected data
            output_path = os.path.join(self.text_data_dir, "twitter_data.json")
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(tweets_data, f, indent=2, ensure_ascii=False)
            
            return tweets_data
            
        except Exception as e:
            print(f"Error collecting Twitter data: {str(e)}")
            return []
    
    def create_sample_dataset(self):
        """Create a sample dataset for testing"""
        sample_texts = [
            ("I feel so hopeless and empty inside. Nothing brings me joy anymore.", "depression"),
            ("I can't stop worrying about everything. My heart is racing constantly.", "anxiety"),
            ("Work is so overwhelming. I can't handle all this pressure.", "stress"),
            ("Had a great day today! Feeling positive and energized.", "normal"),
            ("I don't want to get out of bed. Everything feels meaningless.", "depression"),
            ("I'm constantly on edge, expecting something bad to happen.", "anxiety"),
            ("Too many deadlines, too little time. I'm burning out.", "stress"),
            ("Life is good! Excited about the future.", "normal"),
            ("Crying myself to sleep again. Why does this keep happening?", "depression"),
            ("Can't breathe properly. Panic attacks are getting worse.", "anxiety"),
        ]
        
        data = []
        for text, label in sample_texts:
            data.append({
                "text": text,
                "label": label,
                "source": "sample",
                "timestamp": datetime.now().isoformat()
            })
        
        output_path = os.path.join(self.text_data_dir, "sample_text_data.json")
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        return data

if __name__ == "__main__":
    collector = TextDataCollector()
    # Create sample dataset
    collector.create_sample_dataset()
    print("Sample text dataset created successfully!")

