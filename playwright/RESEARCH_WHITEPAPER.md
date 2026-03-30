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
- `naija_lexicon_20260328_201946.json` - Nigerian Pidgin English dictionary from [NaijaLingo.com](http://naijalingo.com/)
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