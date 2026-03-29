"""
Sentiment Analysis using Nigerian Political Lexicon
Implements VADER with custom Naija slang for election data

Structure: Analyzes nested JSON (Influencer → Posts → Comments)
"""

import json
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from pathlib import Path

class NigerianSentimentAnalyzer:
    def __init__(self, lexicon_path, data_json_path):
        self.lexicon_path = lexicon_path
        self.data_path = data_json_path
        self.analyzer = SentimentIntensityAnalyzer()
        
    def load_lexicon(self):
        """Load and apply Nigerian political lexicon to VADER by analyzing definitions"""
        print(f"Loading Nigerian lexicon from {self.lexicon_path}...")
        with open(self.lexicon_path, 'r', encoding='utf-8') as f:
            lexicon_data = json.load(f)
        
        # Store the raw lexicon for lookup during analysis
        self.naija_dictionary = {}
        for entry in lexicon_data:
            word = entry.get('word', '').lower()
            definition = entry.get('definition', '')
            if word and definition:
                self.naija_dictionary[word] = definition
        
        # Generate sentiment scores by analyzing the definitions themselves
        naija_lexicon = {}
        for word, definition in self.naija_dictionary.items():
            # Use VADER to analyze the sentiment of the definition
            definition_sentiment = self.analyzer.polarity_scores(definition)
            valence = definition_sentiment['compound']
            
            # Only add words with non-neutral sentiment to avoid diluting the lexicon
            if abs(valence) > 0.05:  # threshold for non-neutral
                naija_lexicon[word] = valence
        
        # Update VADER's internal lexicon with Nigerian words
        self.analyzer.lexicon.update(naija_lexicon)
        print(f"Loaded {len(self.naija_dictionary)} Nigerian terms")
        print(f"Added {len(naija_lexicon)} terms with sentiment scores to VADER")
        
    def load_data(self):
        """Load cleaned nested JSON data"""
        print(f"Loading data from {self.data_path}...")
        with open(self.data_path, 'r', encoding='utf-8') as f:
            self.data = json.load(f)
        
        # Count totals
        total_posts = sum(len(inf['posts']) for inf in self.data)
        total_comments = sum(len(post['comments']) for inf in self.data for post in inf['posts'])
        print(f"Loaded {len(self.data)} influencers, {total_posts} posts, {total_comments} comments")
        
    def analyze_sentiment(self, text):
        """Analyze sentiment of a single text"""
        if not text or not isinstance(text, str):
            return {
                'neg': 0.0,
                'neu': 1.0,
                'pos': 0.0,
                'compound': 0.0
            }
        return self.analyzer.polarity_scores(text)
    
    def analyze_all(self):
        """Analyze sentiment for all posts and comments"""
        print("Analyzing sentiment for all posts and comments...")
        
        for influencer in self.data:
            for post in influencer['posts']:
                # Analyze post sentiment
                post['sentiment'] = self.analyze_sentiment(post['post'])['compound']
                
                # Analyze each comment
                post['comment_sentiments'] = [
                    self.analyze_sentiment(comment)['compound'] 
                    for comment in post['comments']
                ]
                
                # Calculate average comment sentiment for this post
                post['avg_comment_sentiment'] = sum(post['comment_sentiments']) / len(post['comment_sentiments'])
        
        print("Sentiment analysis complete!")
        
    def calculate_engulfment(self):
        """Calculate engulfment effect per influencer"""
        print("\nCalculating engulfment metrics...")
        
        engulfment_data = []
        
        for influencer in self.data:
            name = influencer['name']
            candidate = influencer['candidate']
            posts = influencer['posts']
            
            # Calculate averages
            avg_post_sentiment = sum(post['sentiment'] for post in posts) / len(posts)
            
            all_comment_sentiments = [
                sentiment 
                for post in posts 
                for sentiment in post['comment_sentiments']
            ]
            avg_comment_sentiment = sum(all_comment_sentiments) / len(all_comment_sentiments)
            
            # Count sentiment distribution
            positive = sum(1 for s in all_comment_sentiments if s >= 0.05)
            negative = sum(1 for s in all_comment_sentiments if s <= -0.05)
            neutral = len(all_comment_sentiments) - positive - negative
            
            engulfment_data.append({
                'influencer': name,
                'candidate': candidate,
                'num_posts': len(posts),
                'num_comments': len(all_comment_sentiments),
                'avg_post_sentiment': round(avg_post_sentiment, 3),
                'avg_comment_sentiment': round(avg_comment_sentiment, 3),
                'positive_comments': positive,
                'neutral_comments': neutral,
                'negative_comments': negative,
                'engulfment_score': round(avg_comment_sentiment - avg_post_sentiment, 3)
            })
        
        self.engulfment_df = pd.DataFrame(engulfment_data)
        return self.engulfment_df
    
    def save_results(self, output_path):
        """Save analyzed data with sentiment scores to JSON"""
        print(f"\nSaving results to {output_path}...")
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, indent=2, ensure_ascii=False)
        
        total_posts = sum(len(inf['posts']) for inf in self.data)
        print(f"Saved {len(self.data)} influencers with {total_posts} analyzed posts")
        
    def save_engulfment_report(self, output_path):
        """Save engulfment analysis report"""
        print(f"Saving engulfment report to {output_path}...")
        self.engulfment_df.to_csv(output_path, index=False)
        
    def print_summary(self):
        """Print analysis summary"""
        print("\n" + "="*70)
        print("SENTIMENT ANALYSIS SUMMARY")
        print("="*70)
        
        # Calculate overall statistics
        all_comment_sentiments = []
        for influencer in self.data:
            for post in influencer['posts']:
                all_comment_sentiments.extend(post['comment_sentiments'])
        
        positive = sum(1 for s in all_comment_sentiments if s >= 0.05)
        negative = sum(1 for s in all_comment_sentiments if s <= -0.05)
        neutral = len(all_comment_sentiments) - positive - negative
        
        print(f"\nOverall Sentiment Distribution:")
        print(f"  Positive: {positive} ({positive/len(all_comment_sentiments)*100:.1f}%)")
        print(f"  Neutral:  {neutral} ({neutral/len(all_comment_sentiments)*100:.1f}%)")
        print(f"  Negative: {negative} ({negative/len(all_comment_sentiments)*100:.1f}%)")
        
        print(f"\nAverage Sentiment by Candidate:")
        candidate_sentiments = {}
        for influencer in self.data:
            candidate = influencer['candidate']
            if candidate not in candidate_sentiments:
                candidate_sentiments[candidate] = []
            for post in influencer['posts']:
                candidate_sentiments[candidate].extend(post['comment_sentiments'])
        
        for candidate, sentiments in candidate_sentiments.items():
            avg = sum(sentiments) / len(sentiments)
            print(f"  {candidate.capitalize()}: {avg:.3f}")
        
        print(f"\n" + "-"*70)
        print("ENGULFMENT ANALYSIS (Influencer Impact)")
        print("-"*70)
        print(self.engulfment_df.to_string(index=False))
        
        print("\n" + "="*70)
        print("Note: Engulfment Score = Comment Sentiment - Post Sentiment")
        print("Positive score = Comments more positive than post")
        print("Negative score = Comments more negative than post")
        print("="*70)
    
    def run_analysis(self):
        """Run complete analysis pipeline"""
        self.load_lexicon()
        self.load_data()
        self.analyze_all()
        self.calculate_engulfment()
        
        # Save results
        self.save_results('analyzed_complete_data.json')
        self.save_engulfment_report('engulfment_report_complete.csv')
        
        # Print summary
        self.print_summary()


if __name__ == "__main__":
    lexicon_file = "naija_lexicon.json"
    data_file = "complete_election_data_cleaned.json"
    
    analyzer = NigerianSentimentAnalyzer(lexicon_file, data_file)
    analyzer.run_analysis()
    
    print("\n✓ Analysis complete!")
    print("  - analyzed_complete_data.json: Full data with sentiment scores")
    print("  - engulfment_report_complete.csv: Influencer impact summary")
