"""
Merge all collected data and clean into unified JSON
Combines: original 6 + missing 4 = complete 10 influencers
"""

import json
import re
from pathlib import Path

class UnifiedDataProcessor:
    def __init__(self):
        self.spam_patterns = [
            r'follow\s+for\s+follow',
            r'check\s+my\s+dm',
            r'awoof',
            r'whatsapp',
            r'betting',
            r'dm\s+me',
            r'click\s+link',
            r'http[s]?://(?!twitter\.com|x\.com)',
        ]
        
    def is_spam(self, text):
        """Check if comment is spam"""
        if not text or not isinstance(text, str):
            return True
        
        text_lower = text.lower()
        for pattern in self.spam_patterns:
            if re.search(pattern, text_lower):
                return True
        return False
    
    def is_too_short(self, text):
        """Check if comment is too short"""
        if not text or not isinstance(text, str):
            return True
        
        words = text.split()
        return len(words) < 3
    
    def is_media_only(self, text):
        """Check if comment is only emojis/media"""
        if not text or not isinstance(text, str):
            return True
        
        text_clean = re.sub(r'[^\w\s]', '', text)
        return len(text_clean.strip()) < 3
    
    def load_all_files(self):
        """Load all three JSON files"""
        files = [
            "targeted_election_data_20260329_160904.json",  # Original 6
            "missing_four_data_20260329_170138.json",       # 3 of missing 4
            "seyilaw1_data_20260329_173228.json"            # seyilaw1
        ]
        
        all_data = []
        
        for file in files:
            if Path(file).exists():
                print(f"Loading {file}...")
                with open(file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    all_data.extend(data)
                    print(f"  Loaded {len(data)} posts")
            else:
                print(f"⚠️  {file} not found, skipping")
        
        print(f"\nTotal raw posts: {len(all_data)}")
        return all_data
    
    def clean_and_structure(self, raw_data):
        """Clean data with proper nesting: Influencer → Posts → Comments"""
        print("\nCleaning and structuring data...")
        
        # Group by influencer
        influencer_data = {}
        
        for post in raw_data:
            influencer = post.get('target_username', '')
            candidate = post.get('candidate', '')
            main_post_text = post.get('main_post', {}).get('text', '')
            
            # Skip posts with empty main text
            if not main_post_text:
                continue
            
            comments = post.get('comments', [])
            
            # Clean comments
            cleaned_comments = []
            for comment in comments:
                comment_text = comment.get('text', '')
                
                # Apply filters
                if self.is_spam(comment_text):
                    continue
                if self.is_too_short(comment_text):
                    continue
                if self.is_media_only(comment_text):
                    continue
                
                cleaned_comments.append(comment_text)
            
            # Skip posts with too few valid comments (< 5 as per research framework)
            if len(cleaned_comments) < 5:
                continue
            
            # Initialize influencer if not exists
            if influencer not in influencer_data:
                influencer_data[influencer] = {
                    'name': influencer,
                    'candidate': candidate,
                    'posts': []
                }
            
            # Add post with its comments
            influencer_data[influencer]['posts'].append({
                'post': main_post_text,
                'comments': cleaned_comments
            })
        
        # Convert to list format
        cleaned_data = list(influencer_data.values())
        
        # Calculate statistics
        total_posts = sum(len(inf['posts']) for inf in cleaned_data)
        total_comments = sum(
            len(comment) 
            for inf in cleaned_data 
            for post in inf['posts'] 
            for comment in post['comments']
        )
        
        print(f"Cleaned data: {len(cleaned_data)} influencers, {total_posts} posts, {total_comments} comments")
        return cleaned_data
    
    def save_json(self, cleaned_data, output_path):
        """Save cleaned data as structured JSON"""
        print(f"\nSaving to {output_path}...")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(cleaned_data, f, indent=2, ensure_ascii=False)
        print(f"Saved {len(cleaned_data)} influencers")
    
    def generate_statistics(self, cleaned_data):
        """Generate summary statistics"""
        total_posts = 0
        total_comments = 0
        candidate_stats = {}
        influencer_stats = {}
        
        for influencer in cleaned_data:
            name = influencer['name']
            candidate = influencer['candidate']
            posts = influencer['posts']
            
            num_posts = len(posts)
            num_comments = sum(len(post['comments']) for post in posts)
            
            total_posts += num_posts
            total_comments += num_comments
            
            candidate_stats[candidate] = candidate_stats.get(candidate, 0) + num_comments
            influencer_stats[name] = num_comments
        
        print("\n" + "="*70)
        print("UNIFIED DATA SUMMARY")
        print("="*70)
        print(f"Total influencers: {len(cleaned_data)}")
        print(f"Total posts after cleaning: {total_posts}")
        print(f"Total comments after cleaning: {total_comments}")
        print(f"\nComments by candidate:")
        for candidate, count in sorted(candidate_stats.items()):
            print(f"  {candidate}: {count}")
        print(f"\nComments by influencer:")
        for influencer, count in sorted(influencer_stats.items(), key=lambda x: x[1], reverse=True):
            print(f"  {influencer}: {count}")
        print(f"\nAverage comments per post: {total_comments / total_posts:.1f}")
        print("="*70)
    
    def process(self):
        """Run the complete processing pipeline"""
        print("="*70)
        print("MERGE & CLEAN ALL DATA - 10 Influencers")
        print("="*70)
        
        # Load all files
        raw_data = self.load_all_files()
        
        # Clean and structure
        cleaned_data = self.clean_and_structure(raw_data)
        
        # Save
        output_file = "complete_election_data_cleaned.json"
        self.save_json(cleaned_data, output_file)
        
        # Statistics
        self.generate_statistics(cleaned_data)
        
        print(f"\n✓ Complete! Output: {output_file}")
        return cleaned_data


if __name__ == "__main__":
    processor = UnifiedDataProcessor()
    cleaned_data = processor.process()
