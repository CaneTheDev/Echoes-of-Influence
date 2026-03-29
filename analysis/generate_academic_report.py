"""
Generate Academic Research Report from Analyzed Data
Creates comprehensive JSON report with statistics and findings
"""

import json
from datetime import datetime
from pathlib import Path

class AcademicReportGenerator:
    def __init__(self, analyzed_data_path, output_path):
        self.analyzed_data_path = analyzed_data_path
        self.output_path = output_path
        self.data = None
        
    def load_data(self):
        """Load analyzed data with sentiment scores"""
        print(f"Loading analyzed data from {self.analyzed_data_path}...")
        with open(self.analyzed_data_path, 'r', encoding='utf-8') as f:
            self.data = json.load(f)
        print(f"Loaded {len(self.data)} influencers")
        
    def calculate_corpus_statistics(self):
        """Calculate overall corpus statistics"""
        total_posts = sum(len(inf['posts']) for inf in self.data)
        
        # Collect all comment sentiments
        all_comment_sentiments = []
        all_post_sentiments = []
        
        for influencer in self.data:
            for post in influencer['posts']:
                all_post_sentiments.append(post['sentiment'])
                all_comment_sentiments.extend(post['comment_sentiments'])
        
        # Count sentiment distribution
        positive = sum(1 for s in all_comment_sentiments if s >= 0.05)
        negative = sum(1 for s in all_comment_sentiments if s <= -0.05)
        neutral = len(all_comment_sentiments) - positive - negative
        
        return {
            "total_influencers": len(self.data),
            "total_posts": total_posts,
            "total_comments": len(all_comment_sentiments),
            "average_comments_per_post": round(len(all_comment_sentiments) / total_posts, 2),
            "overall_sentiment": {
                "mean": round(sum(all_comment_sentiments) / len(all_comment_sentiments), 4),
                "positive_count": positive,
                "neutral_count": neutral,
                "negative_count": negative,
                "positive_percentage": round(positive / len(all_comment_sentiments) * 100, 2),
                "neutral_percentage": round(neutral / len(all_comment_sentiments) * 100, 2),
                "negative_percentage": round(negative / len(all_comment_sentiments) * 100, 2)
            },
            "post_sentiment": {
                "mean": round(sum(all_post_sentiments) / len(all_post_sentiments), 4)
            }
        }
    
    def calculate_candidate_analysis(self):
        """Calculate statistics per candidate"""
        candidates = {}
        
        for influencer in self.data:
            candidate = influencer['candidate']
            
            if candidate not in candidates:
                candidates[candidate] = {
                    "influencers": [],
                    "comment_sentiments": [],
                    "post_sentiments": []
                }
            
            candidates[candidate]["influencers"].append(influencer['name'])
            
            for post in influencer['posts']:
                candidates[candidate]["post_sentiments"].append(post['sentiment'])
                candidates[candidate]["comment_sentiments"].extend(post['comment_sentiments'])
        
        # Build analysis for each candidate
        analysis = {}
        for candidate, data in candidates.items():
            sentiments = data["comment_sentiments"]
            positive = sum(1 for s in sentiments if s >= 0.05)
            negative = sum(1 for s in sentiments if s <= -0.05)
            neutral = len(sentiments) - positive - negative
            
            analysis[candidate] = {
                "influencers": data["influencers"],
                "influencer_count": len(data["influencers"]),
                "total_comments": len(sentiments),
                "mean_sentiment": round(sum(sentiments) / len(sentiments), 4),
                "mean_post_sentiment": round(sum(data["post_sentiments"]) / len(data["post_sentiments"]), 4),
                "sentiment_distribution": {
                    "positive": positive,
                    "neutral": neutral,
                    "negative": negative,
                    "positive_percentage": round(positive / len(sentiments) * 100, 2),
                    "neutral_percentage": round(neutral / len(sentiments) * 100, 2),
                    "negative_percentage": round(negative / len(sentiments) * 100, 2)
                }
            }
        
        return analysis
    
    def calculate_influencer_analysis(self):
        """Calculate detailed statistics per influencer"""
        influencer_stats = []
        
        for influencer in self.data:
            name = influencer['name']
            candidate = influencer['candidate']
            posts = influencer['posts']
            
            # Collect sentiments
            post_sentiments = [post['sentiment'] for post in posts]
            all_comment_sentiments = []
            for post in posts:
                all_comment_sentiments.extend(post['comment_sentiments'])
            
            # Calculate averages
            avg_post_sentiment = sum(post_sentiments) / len(post_sentiments)
            avg_comment_sentiment = sum(all_comment_sentiments) / len(all_comment_sentiments)
            
            # Count distribution
            positive = sum(1 for s in all_comment_sentiments if s >= 0.05)
            negative = sum(1 for s in all_comment_sentiments if s <= -0.05)
            neutral = len(all_comment_sentiments) - positive - negative
            
            # Calculate engulfment
            engulfment_score = avg_comment_sentiment - avg_post_sentiment
            
            # Interpret engulfment
            if engulfment_score > 0.1:
                interpretation = "Strong positive engulfment - comments significantly more positive than posts"
            elif engulfment_score > 0.05:
                interpretation = "Moderate positive engulfment - comments somewhat more positive than posts"
            elif engulfment_score > -0.05:
                interpretation = "Minimal engulfment - comments align with post sentiment"
            elif engulfment_score > -0.1:
                interpretation = "Moderate negative engulfment - comments somewhat more negative than posts"
            else:
                interpretation = "Strong negative engulfment - comments significantly more negative than posts"
            
            influencer_stats.append({
                "name": name,
                "candidate": candidate,
                "posts_analyzed": len(posts),
                "comments_analyzed": len(all_comment_sentiments),
                "average_comments_per_post": round(len(all_comment_sentiments) / len(posts), 2),
                "post_sentiment": {
                    "mean": round(avg_post_sentiment, 4)
                },
                "comment_sentiment": {
                    "mean": round(avg_comment_sentiment, 4),
                    "positive_count": positive,
                    "neutral_count": neutral,
                    "negative_count": negative,
                    "positive_percentage": round(positive / len(all_comment_sentiments) * 100, 2),
                    "neutral_percentage": round(neutral / len(all_comment_sentiments) * 100, 2),
                    "negative_percentage": round(negative / len(all_comment_sentiments) * 100, 2)
                },
                "engulfment_score": round(engulfment_score, 4),
                "engulfment_interpretation": interpretation
            })
        
        return influencer_stats
    
    def generate_research_findings(self, corpus_stats, candidate_analysis, influencer_analysis):
        """Generate key insights and rankings"""
        
        # Sort candidates by sentiment
        candidate_sentiments = [(c, data["mean_sentiment"]) for c, data in candidate_analysis.items()]
        candidate_sentiments.sort(key=lambda x: x[1], reverse=True)
        
        # Sort influencers by engulfment score
        engulfment_ranking = sorted(influencer_analysis, key=lambda x: x["engulfment_score"], reverse=True)
        
        key_insights = [
            f"Most positive discourse: {candidate_sentiments[0][0].capitalize()} (mean sentiment: {candidate_sentiments[0][1]})",
            f"Most negative discourse: {candidate_sentiments[-1][0].capitalize()} (mean sentiment: {candidate_sentiments[-1][1]})",
            f"Total data points analyzed: {corpus_stats['total_comments']} comments across {corpus_stats['total_posts']} posts",
            f"Overall sentiment polarity: {corpus_stats['overall_sentiment']['mean']}"
        ]
        
        # Format engulfment ranking
        ranking = []
        for rank, inf in enumerate(engulfment_ranking, 1):
            ranking.append({
                "rank": rank,
                "influencer": inf["name"],
                "candidate": inf["candidate"],
                "engulfment_score": inf["engulfment_score"],
                "interpretation": inf["engulfment_interpretation"]
            })
        
        return {
            "key_insights": key_insights,
            "engulfment_ranking": ranking
        }
    
    def generate_report(self):
        """Generate complete academic research report"""
        print("\nGenerating academic research report...")
        
        # Calculate all statistics
        corpus_stats = self.calculate_corpus_statistics()
        candidate_analysis = self.calculate_candidate_analysis()
        influencer_analysis = self.calculate_influencer_analysis()
        research_findings = self.generate_research_findings(corpus_stats, candidate_analysis, influencer_analysis)
        
        # Build complete report
        report = {
            "metadata": {
                "title": "Echoes of Influence: Measuring Social Media Influencer Impact on Voter Perception",
                "subtitle": "Nigerian 2023 Presidential Election Twitter Analysis",
                "generated_at": datetime.now().isoformat(),
                "methodology": "Definition-Based Sentiment Scoring with Nigerian Pidgin Lexicon",
                "sentiment_tool": "VADER (Valence Aware Dictionary and sEntiment Reasoner)",
                "lexicon_integration": "1,852 Nigerian Pidgin terms with 844 sentiment-scored words",
                "data_source": "Twitter/X Platform",
                "election_period": "May 2022 - March 2023"
            },
            "corpus_statistics": corpus_stats,
            "candidate_analysis": candidate_analysis,
            "influencer_analysis": influencer_analysis,
            "research_findings": research_findings
        }
        
        return report
    
    def save_report(self, report):
        """Save report to JSON file"""
        print(f"\nSaving report to {self.output_path}...")
        with open(self.output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        print(f"✓ Report saved successfully!")
        
    def print_summary(self, report):
        """Print report summary"""
        print("\n" + "="*70)
        print("ACADEMIC RESEARCH REPORT SUMMARY")
        print("="*70)
        
        corpus = report["corpus_statistics"]
        print(f"\nCorpus Statistics:")
        print(f"  Total Influencers: {corpus['total_influencers']}")
        print(f"  Total Posts: {corpus['total_posts']}")
        print(f"  Total Comments: {corpus['total_comments']}")
        print(f"  Overall Sentiment: {corpus['overall_sentiment']['mean']}")
        
        print(f"\nSentiment Distribution:")
        print(f"  Positive: {corpus['overall_sentiment']['positive_percentage']}%")
        print(f"  Neutral:  {corpus['overall_sentiment']['neutral_percentage']}%")
        print(f"  Negative: {corpus['overall_sentiment']['negative_percentage']}%")
        
        print(f"\nCandidate Analysis:")
        for candidate, data in report["candidate_analysis"].items():
            print(f"  {candidate.capitalize()}: {data['mean_sentiment']} (from {data['total_comments']} comments)")
        
        print(f"\nTop 3 Engulfment Scores:")
        for i in range(3):
            inf = report["research_findings"]["engulfment_ranking"][i]
            print(f"  {i+1}. {inf['influencer']} ({inf['candidate']}): {inf['engulfment_score']}")
        
        print("="*70)
    
    def run(self):
        """Run complete report generation"""
        self.load_data()
        report = self.generate_report()
        self.save_report(report)
        self.print_summary(report)


if __name__ == "__main__":
    generator = AcademicReportGenerator(
        analyzed_data_path="analyzed_complete_data.json",
        output_path="academic_research_report_final.json"
    )
    generator.run()
    
    print("\n✓ Academic research report generation complete!")
