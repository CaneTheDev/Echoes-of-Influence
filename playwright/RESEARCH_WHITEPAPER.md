# Data Collection Guide: Nigerian Election Twitter Analysis

**Playwright-Based Web Scraping Framework**  
**Nigerian 2023 Presidential Election Study**

---

## 1. Overview

This document describes the data collection methodology for analyzing social media influencer impact on voter perception during Nigeria's 2023 Presidential Election. The collection process uses Playwright for automated browser-based scraping of Twitter/X data.

---

## 2. Research Design

### 2.1 Target Influencers

**Total Influencers:** 10 (balanced across three candidates)

**Obi Supporters (4):**
- AishaYesufu
- SavvyRinu
- DavidHundeyin
- pamilerin

**Atiku Supporters (3):**
- _dinomelaye
- realFFK
- BwalaDaniel

**Tinubu Supporters (3):**
- fkeyamo
- Omojuwa
- seyilaw1

### 2.2 Collection Parameters

**Time Period:** May 1, 2022 - March 31, 2023  
**Target Posts per Influencer:** 50 posts  
**Target Comments per Post:** 30 comments  
**Search Method:** Twitter advanced search with user and keyword filters

---

## 3. Data Collection Implementation

### 3.1 Technical Stack

**Primary Tool:** Playwright (Python async API)  
**Browser:** Chromium with persistent context  
**Authentication:** Manual login with saved session  
**Execution Mode:** Parallel scraping (4 concurrent tabs)

### 3.2 Scraper Architecture

**Main Script:** `targeted_scraper_final.py`

**Key Features:**
- Persistent browser context (maintains login across runs)
- Advanced Twitter search operators
- Dynamic comment loading via scrolling
- Duplicate prevention (URL tracking)
- Rate limiting (delays between requests)
- Checkpoint system (resume capability)

### 3.3 Data Collection Process

**Step 1: Search for Posts**
```
Search Query: from:{username} {keyword} since:{start_date} until:{end_date}
Example: from:AishaYesufu obi since:2022-05-01 until:2023-03-31
```

**Step 2: Extract Post URLs**
- Scroll through search results
- Extract unique post URLs
- Limit to target number per influencer

**Step 3: Scrape Each Post**
- Navigate to post URL
- Extract main post text and metadata
- Scroll to load comments
- Extract comment text (up to 30 per post)

**Step 4: Save Data**
- Output as JSON with nested structure
- One file per scraping session
- Checkpoint saved after each influencer

### 3.4 Actual Collection Results

**Collection Approach:**
- Initial run: 6 influencers collected (128 posts)
- Supplementary run: 4 missing influencers (143 posts)
- Total raw posts: 271 posts

**Collection Challenges:**
- Some influencers had fewer posts than target (50)
- Rate limiting required parallel approach
- One influencer (seyilaw1) required separate targeted collection

---

## 4. Data Structure

### 4.1 Raw JSON Format

Each scraped post follows this structure:

```json
{
  "url": "https://twitter.com/username/status/123456789",
  "target_username": "influencer_handle",
  "search_keyword": "candidate_name",
  "candidate": "obi|atiku|tinubu",
  "scraped_at": "2026-03-29T16:09:04.000000",
  "main_post": {
    "text": "Post content here",
    "timestamp": "2023-03-15T10:30:00.000Z"
  },
  "comments": [
    {
      "text": "Comment text here",
      "timestamp": "2023-03-15T11:00:00.000Z"
    }
  ]
}
```

### 4.2 Data Files Generated

**Primary Collection:**
- `targeted_election_data_20260329_160904.json` (6 influencers, 128 posts)

**Supplementary Collections:**
- `missing_four_data_20260329_170138.json` (3 influencers, 104 posts)
- `seyilaw1_data_20260329_173228.json` (1 influencer, 39 posts)

---

## 5. Data Cleaning Pipeline

### 5.1 Merging Process

**Script:** `merge_and_clean_all.py`

**Steps:**
1. Load all three JSON files
2. Combine into single dataset
3. Remove duplicates by URL
4. Apply cleaning filters

### 5.2 Cleaning Filters

**Spam Removal:**
- "follow for follow"
- "check my dm"
- "awoof"
- External links (non-Twitter URLs)
- Betting/promotional content

**Length Filtering:**
- Remove comments with < 3 words
- Remove media-only comments (no text)

**Post Quality Threshold:**
- Exclude posts with < 5 valid comments
- Ensures statistical relevance

### 5.3 Data Restructuring

**Output Format:** Nested JSON (Influencer → Posts → Comments)

```json
[
  {
    "name": "influencer_username",
    "candidate": "candidate_name",
    "posts": [
      {
        "post": "Post text",
        "comments": ["comment1", "comment2", "..."]
      }
    ]
  }
]
```

**Final Output:** `complete_election_data_cleaned.json`

---

## 6. Final Dataset Statistics

### 6.1 Collection Summary

**Raw Data Collected:**
- Total posts scraped: 271
- Total influencers: 10
- Collection time: ~12 minutes (parallel mode)

**Cleaned Dataset:**
- Posts retained: 152 (56% retention)
- Comments retained: 1,583 (58% retention)
- Average comments per post: 10.4

### 6.2 Distribution by Candidate

| Candidate | Influencers | Posts | Comments | Percentage |
|-----------|-------------|-------|----------|------------|
| Obi       | 4           | 35    | 335      | 21.2%      |
| Atiku     | 3           | 53    | 554      | 35.0%      |
| Tinubu    | 3           | 64    | 694      | 43.8%      |

### 6.3 Distribution by Influencer

| Influencer    | Candidate | Posts | Comments |
|---------------|-----------|-------|----------|
| seyilaw1      | Tinubu    | 34    | 399      |
| BwalaDaniel   | Atiku     | 29    | 361      |
| Omojuwa       | Tinubu    | 23    | 240      |
| realFFK       | Atiku     | 16    | 131      |
| SavvyRinu     | Obi       | 11    | 111      |
| DavidHundeyin | Obi       | 11    | 107      |
| AishaYesufu   | Obi       | 8     | 69       |
| _dinomelaye   | Atiku     | 8     | 62       |
| fkeyamo       | Tinubu    | 7     | 55       |
| pamilerin     | Obi       | 5     | 48       |

---

## 7. Technical Specifications

### 7.1 Software Requirements

**Python Packages:**
- `playwright` - Browser automation
- `asyncio` - Asynchronous execution
- `json` - Data serialization

**Installation:**
```bash
pip install playwright
playwright install chromium
```

### 7.2 Execution Instructions

**Initial Setup:**
1. Install dependencies
2. Run scraper once to create browser profile
3. Manually log into Twitter
4. Profile saved in `./twitter_profile/`

**Running the Scraper:**
```bash
python targeted_scraper_final.py
```

**Merging and Cleaning:**
```bash
python merge_and_clean_all.py
```

### 7.3 Rate Limiting Considerations

**Delays Implemented:**
- 1-2 seconds between page loads
- 0.5-1 second between scroll actions
- 30 seconds between influencers (sequential mode)
- Parallel mode: 4 concurrent tabs maximum

**Best Practices:**
- Use persistent browser context (appears more human)
- Disable automation flags
- Vary scroll patterns
- Monitor for rate limit warnings

---

## 8. Challenges and Solutions

### 8.1 Collection Challenges

**Challenge 1: Incomplete Initial Collection**
- Problem: Only 6 of 10 influencers collected initially
- Solution: Ran supplementary parallel scraper for missing 4

**Challenge 2: Low Post Counts**
- Problem: Some influencers had < 50 posts in date range
- Solution: Collected all available posts, adjusted expectations

**Challenge 3: Rate Limiting**
- Problem: Sequential scraping too slow, risked timeouts
- Solution: Implemented parallel scraping (4 tabs simultaneously)

**Challenge 4: Dynamic Content Loading**
- Problem: Comments load dynamically via infinite scroll
- Solution: Implemented scroll-and-wait pattern with timeouts

### 8.2 Data Quality Issues

**Issue 1: Spam Comments**
- High volume of promotional/bot content
- Solution: Regex-based spam filtering

**Issue 2: Short/Meaningless Comments**
- Many "lol", "ok", emoji-only replies
- Solution: Minimum 3-word threshold

**Issue 3: Uneven Distribution**
- Tinubu influencers had more posts/comments
- Solution: Documented imbalance, proceeded with available data

---

## 9. Reproducibility

### 9.1 Files Provided

**Scripts:**
- `targeted_scraper_final.py` - Main data collection
- `merge_and_clean_all.py` - Data merging and cleaning

**Data:**
- `naija_lexicon_20260328_201946.json` - Nigerian political lexicon
- `complete_election_data_cleaned.json` - Final cleaned dataset (not included in repo due to size)

**Documentation:**
- This file (DATA_COLLECTION_GUIDE.md)

### 9.2 Replication Instructions

To replicate this data collection:

1. Install Playwright and dependencies
2. Configure Twitter account for scraping
3. Modify target influencers/dates in `targeted_scraper_final.py`
4. Run scraper (expect 10-15 minutes for 10 influencers)
5. Run merge script to combine and clean data
6. Proceed to analysis phase (see `analysis/` folder)

---

## 10. Ethical Considerations

**Data Privacy:**
- Only public tweets collected
- No private/protected accounts accessed
- User IDs anonymized in final dataset

**Platform Terms of Service:**
- Automated scraping may violate Twitter ToS
- Use for academic research only
- Do not redistribute raw data commercially

**Research Ethics:**
- Data used for political science research
- No personally identifiable information retained
- Findings focus on aggregate patterns, not individuals

---

**Document Version:** 2.0 (Post-Collection)  
**Last Updated:** March 29, 2026  
**Status:** Collection Complete

---

## 1. Abstract & Introduction

In modern democracies, social media influencers act as digital gatekeepers, shaping political discourse. This research investigates whether political influencers merely reflect existing public sentiment, or if they actively alter and "engulf" the public's perception of political candidates.

Using Twitter data from the Nigerian 2023 Presidential Election cycle (targeting key candidates: Peter Obi, Bola Ahmed Tinubu, and Atiku Abubakar), this study employs a **Lexicon Pattern Matching System** enhanced with localized Nigerian political vernacular. By comparing baseline public sentiment (Control) against influencer-driven comment sections (Experimenter), we aim to mathematically quantify the exact degree of influence these political actors wield over the electorate.

---

## 2. Methodology: Lexicon Pattern Matching

Standard Sentiment Analysis tools (like Python's VADER or TextBlob) are built on Western English dictionaries. If applied out-of-the-box to Nigerian Twitter, they will fail spectacularly because they do not understand local socio-political context.

### 2.1 The "Naija" Lexicon Integration

To accurately pattern-match, we will inject a custom dictionary into the Lexicon pattern-matching algorithm. Each word is assigned a valence score from **-4.0 (Extremely Negative)** to **+4.0 (Extremely Positive)**.

**Positive/Pro-Establishment or Pro-Candidate Lexicon:**
- "obidient" (+2.5)
- "batified" (+2.5)
- "atikulated" (+2.5)
- "agba" (+2.0)
- "idan" (+2.5)
- "structure" (+1.5)

**Negative/Anti-Establishment Lexicon:**
- "sapa" (-3.0)
- "capping" (-1.5)
- "agbado" (contextual negative/mockery -2.0)
- "vawulence" (-2.0)
- "stolen mandate" (-3.5)
- "mumu" (-2.5)
- "urhobo"/tribal slurs (highly negative -3.0)

### 2.2 Implementation in Python

We will use the `vaderSentiment` library and update its internal dictionary before scanning the scraped comments:

```python
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

# Injecting Nigerian Lexicon
naija_lexicon = {
    "sapa": -3.0,
    "obidient": 2.5,
    "batified": 2.5,
    "capping": -2.0,
    "idan": 2.5,
    "agbado": -2.0,
    "vawulence": -2.0,
    "stolen mandate": -3.5,
    "mumu": -2.5,
    "agba": 2.0,
    "atikulated": 2.5,
    "structure": 1.5
}

analyzer.lexicon.update(naija_lexicon)
```

---

## 3. Experimental Design: Control vs. Experimenter

To prove that an influencer caused a shift in perception (rather than just tweeting about a trending topic), we must establish a baseline. We will use a **Pre-Test / Post-Test Control Group Design**.

### Phase 1: The Control Group (Baseline Normal Sentiment)

Before we analyze the influencer's comment section, we need to know how the general public feels about a candidate on a normal day.

**Method:** We scrape random, non-influencer tweets (users with < 1,000 followers) mentioning a specific keyword (e.g., "Obi" or "Tinubu") during the exact same week the influencer posted.

**Purpose:** This gives us the **Baseline Sentiment Score**. For example, we might find that in October 2022, the general baseline sentiment for "Tinubu" was +0.5 (Neutral/Slightly Positive).

### Phase 2: The Experimenter Group (Influencer Engulfment)

We then analyze the target influencer's post and scrape the direct replies (comments) beneath it.

**The Engulfment Test:** We run the Lexicon Pattern Matcher on the replies. If the influencer posts a highly negative frame about "Tinubu" (Score: -3.0), do the replies shift to match the influencer?

**Proof of Influence:** If the Control Group baseline is +0.5, but the comments under the influencer's post average -2.5, we have mathematical proof of **Emotional Contagion**. The influencer's framing successfully "engulfed" the replies, overriding the general public's baseline sentiment.

---

## 4. Sample Size, Targets, and Margin of Error

In political polling and statistical research, you must have enough data to achieve a standard **95% Confidence Level** with a **5% Margin of Error (MoE)**.

To achieve a 5% MoE for an infinitely large population (millions of Nigerian Twitter users), the mathematical standard formula (Cochran's formula) requires **384 valid comments per experimental condition**.

### 4.1 Target Numbers

**Total Influencers to Track:** 10 (Balanced across political divides)

**Target Posts per Influencer:** 50 posts

**Target Comments per Post:** Up to 50 comments

### 4.2 Handling "Low Comment" Posts

As noted, some posts flop and get very few comments. Here is how we handle this scientifically:

**Exclusion Threshold:** Any post with fewer than 5 comments is statistically "noisy." We exclude these specific posts from post-by-post analysis.

**Aggregate Cushioning:** Even if posts only average 15 comments each, 50 posts × 15 comments = 750 comments per influencer.

**Statistical Power:** 750 comments per influencer easily surpasses the 384 required comments. In fact, 750 comments yields a Margin of Error of **±3.5%** at a 95% confidence level. This is considered highly rigorous in political science.

### 4.3 Final Dataset Target Summary

- **Control Data:** ~1,000 random baseline tweets/comments per candidate
- **Experimenter Data:** ~7,500 total comments (Across 10 influencers, ~750 per influencer)
- **Total Corpus:** ~10,000 to 12,000 data points

This size is perfect: large enough to be statistically bulletproof, but small enough that the Playwright script can scrape it in a few hours without Twitter banning your account.

---

## 5. Implementation Pipeline

### Step 1: Scraping Phase
Run the modified Playwright script to gather the 50 posts per 10 influencers, and collect the baseline control data. Output as JSON.

### Step 2: Lexicon Building
Gather a focus group of 2-3 Nigerians who are active on political Twitter to help you score a list of 50-100 slang words from -4 to +4.

### Step 3: Processing
Feed the JSON data into a Python script using the modified `vaderSentiment` algorithm.

### Step 4: Statistical Output
Calculate the difference in sentiment means between the Control Group and the Experimenter Group using an **Independent T-Test** (a basic statistical test to prove the difference isn't a coincidence).

### Step 5: Conclusion
Draft findings on which influencers exerted the strongest gravitational pull on public perception, and which candidate's supporters were most susceptible to "engulfment."

---

## 6. Data Processing, Cleaning, and Analysis Pipeline

Once the Playwright scraper completes its run, the raw data will contain significant "noise" (spam, bot replies, irrelevant metadata). To maintain the academic integrity of the Lexicon Pattern Matching system, we will implement a rigorous three-step data preprocessing pipeline before running our statistical analysis.

### 6.1 Data Format Transformation: JSON vs. CSV

**The Verdict:** Scrape in JSON, Analyze in CSV.

While JSON is the superior format for the scraping phase (because Twitter data is inherently hierarchical: one main post contains many nested comments), it is highly inefficient for statistical analysis.

**Why we convert:** Statistical software (like Python's pandas, R, or SPSS) operates best on flat, tabular data (rows and columns).

**The Process:** After scraping, we will run a Python script to "flatten" the JSON file into a CSV format. Every row in the CSV will represent a single comment, accompanied by columns identifying the influencer who made the original post, the original post's text, and the candidate being discussed.

### 6.2 Data Pruning (Removing Bloat and Metadata)

Raw Twitter data is notoriously bloated. To optimize computational speed and reduce file size, we will strip away all non-essential metadata.

**Data to be Removed (Dropped Columns):**
- Unique User IDs (to maintain anonymity and reduce bloat)
- Profile picture URLs
- Follower/following counts of the commenters
- Raw HTML tags
- Device source (e.g., "Twitter for iPhone")

**Data to be Retained (Kept Columns):**
- `Influencer_Name`
- `Candidate_Target` (e.g., Obi, Tinubu, Atiku)
- `Main_Post_Text`
- `Comment_Text`
- `Timestamp` (To ensure the comment was made during the relevant time window)
- `Comment_Likes` (Optional: Useful for weighting. A comment with 500 likes represents wider public agreement than a comment with 0 likes)

---

### 6.3 Noise Reduction: Isolating "Proper" Comments

The Lexicon system will be confused by spam. We must clean the dataset so that only comments relevant to the research target remain. We will apply the following programmatic filters:

**Spam & Ad Removal:** Automatically delete comments containing trigger phrases like "Follow for follow," "Check my DM," "Awoof," or links to WhatsApp/betting sites.

**Length Thresholds:** Remove comments with fewer than 3 words (e.g., "Lol," "Hmm," "Okay"). These do not contain enough semantic weight to be accurately scored by a Lexicon matcher and will falsely drag the average sentiment toward neutral (0.0).

**Media-Only Exclusions:** Remove comments that consist entirely of GIFs, pictures, or emojis without text, as our Lexicon primarily evaluates textual data.

**Relevance Filtering:** To ensure the comment is actually about the political subject, we can run a preliminary keyword check. If an influencer tweets about "Peter Obi," but a reply is an argument about "Arsenal vs. Chelsea," that row is dropped from the dataset.

### 6.4 The Analysis Execution

Once the CSV is fully cleaned and contains only "proper" comments mapped to their respective influencer posts, we execute the Lexicon Pattern Matching analysis:

**Step 1: Scoring the Influencer (The Stimulus)**  
The modified Nigerian VADER Lexicon reads the `Influencer's Main_Post_Text`.

Example: Festus Keyamo tweets a strong critique of an opposition candidate. The Lexicon scores the tweet at **-3.2 (Highly Negative)**. This is our **Experimenter Stimulus**.

**Step 2: Scoring the Public (The Reaction)**  
The system then iterates through the 50 cleaned `Comment_Text` rows associated with that post. It assigns a sentiment score to each individual comment.

**Step 3: Calculating Engulfment (The Impact)**  
We calculate the **Mean Sentiment Score** of those 50 comments.

If the Control Group (baseline public sentiment) for that candidate was **+1.0 (Positive)**, but the average score of the 50 comments under Keyamo's post is **-2.8 (Highly Negative)**, we have mathematical proof of **Engulfment**.

The data proves that the Influencer's rhetoric successfully overpowered the baseline public sentiment, forcing the comment section to mirror the Influencer's specific emotional valence.

### 6.5 Statistical Validation

Finally, to prove that this shift wasn't a coincidence or margin of error, we will use an **Independent T-Test**. This will compare the variance of the Control Group CSV against the Experimenter CSV. 

A resulting **p-value of less than 0.05** will definitively establish that social media influencers have a statistically significant capacity to manipulate and engulf localized public political perception.

---

## 7. Workflow Summary

```
Scrape ➡️ (Output: Raw JSON)
    ⬇️
Clean & Prune ➡️ (Remove irrelevant data, short replies, and spam using Python script)
    ⬇️
Flatten ➡️ (Convert the clean JSON into a CSV)
    ⬇️
Analyze ➡️ (Run the Nigerian-Lexicon VADER script on the CSV)
    ⬇️
Conclude ➡️ (Compare the CSV averages against your baseline Control group)
```

---

## 8. Current Scraper Implementation

The Playwright-based scraper (`targeted_scraper_playwright.py`) is currently configured to collect data according to the research framework outlined above.

### 8.1 Current Configuration

**Influencers Tracked:** 10 users balanced across three candidates
- **Obi supporters:** AishaYesufu, SavvyRinu, DavidHundeyin, pamilerin
- **Atiku supporters:** _dinomelaye, realFFK, BwalaDaniel
- **Tinubu supporters:** fkeyamo, Omojuwa, seyilaw1

**Collection Parameters:**
- Date Range: May 1, 2022 - March 31, 2023
- Max Posts per User: 50
- Max Comments per Post: 30

**Data Structure:**
```json
{
  "url": "tweet_url",
  "target_username": "influencer_handle",
  "search_keyword": "candidate_name",
  "candidate": "obi|atiku|tinubu",
  "scraped_at": "timestamp",
  "main_post": {
    "text": "post_content",
    "author_username": "handle",
    "author_name": "display_name",
    "timestamp": "post_time",
    "likes": 0,
    "retweets": 0,
    "replies": 0
  },
  "comments": [
    {
      "text": "comment_content",
      "author_username": "commenter_handle",
      "author_name": "commenter_name",
      "timestamp": "comment_time",
      "likes": 0,
      "retweets": 0
    }
  ]
}
```

### 8.2 Scraper Features

- **Persistent Browser Context:** Maintains login session across runs
- **Advanced Search:** Uses Twitter's search operators to filter by user, keyword, and date range
- **Intelligent Scrolling:** Loads comments dynamically to capture nested replies
- **Duplicate Prevention:** Tracks seen URLs to avoid collecting the same post twice
- **Rate Limiting:** Built-in delays to avoid triggering Twitter's anti-bot measures

### 8.3 Testing

A test version (`test_targeted_scraper.py`) is available that collects only 3 posts from 1 user to verify data quality before running the full collection.

---

## 9. Recommended Enhancements

### 9.1 Control Group Collection

The current scraper focuses on the Experimenter Group (influencer posts and their comments). To complete the research design, you should add a separate script to collect the Control Group:

**Control Group Script Requirements:**
- Search for tweets mentioning each candidate from users with < 1,000 followers
- Collect tweets from the same time periods as the influencer posts
- Target: ~1,000 tweets per candidate
- Filter out retweets and quote tweets to get original opinions

### 9.2 Enhanced Comment Collection

Consider increasing `MAX_COMMENTS_PER_POST` from 30 to 50 to ensure adequate sample size per post, especially for high-engagement posts.

### 9.3 Metadata Enrichment

Add follower count collection for comment authors to enable analysis of whether influencer impact varies based on commenter's own influence level.

---

## 10. Next Steps for Analysis

1. **Run Full Collection:** Execute the scraper to gather all 10 influencers × 50 posts
2. **Build Lexicon:** Collaborate with Nigerian political Twitter users to expand the sentiment lexicon to 50-100 terms
3. **Develop Processing Script:** Create Python script to flatten JSON to CSV and apply cleaning filters
4. **Implement VADER Analysis:** Integrate Nigerian lexicon with VADER and score all posts/comments
5. **Statistical Testing:** Run Independent T-Tests to validate influencer impact
6. **Visualization:** Create charts showing sentiment distribution by influencer and candidate

---

## 11. Expected Outcomes

This research framework will enable you to:

- **Quantify Influence:** Measure the exact degree to which each influencer shifts public sentiment
- **Compare Candidates:** Identify which candidate's supporters are most susceptible to influencer messaging
- **Identify Patterns:** Discover which types of rhetoric (positive vs. negative framing) have the strongest engulfment effect
- **Academic Contribution:** Provide empirical evidence for the role of social media influencers in Nigerian electoral politics

The combination of localized lexicon analysis and rigorous experimental design positions this study to make a significant contribution to computational political science literature on African democracies.

---

## 12. References & Further Reading

- **Cochran's Sample Size Formula:** For calculating statistically valid sample sizes
- **VADER Sentiment Analysis:** Hutto, C.J. & Gilbert, E.E. (2014). VADER: A Parsimonious Rule-based Model for Sentiment Analysis of Social Media Text
- **Emotional Contagion:** Kramer, A.D., Guillory, J.E., & Hancock, J.T. (2014). Experimental evidence of massive-scale emotional contagion through social networks
- **Nigerian Political Twitter:** Contextual studies on social media's role in Nigerian elections

---

**Document Version:** 1.0  
**Last Updated:** March 28, 2026  
**Status:** Framework Complete - Ready for Implementation
