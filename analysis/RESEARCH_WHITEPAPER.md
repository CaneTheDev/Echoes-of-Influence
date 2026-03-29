# Echoes of Influence: Measuring Social Media Influencer Impact on Voter Perception

**Nigerian 2023 Presidential Election Twitter Analysis**  
**Research Framework & Results**

---

## 1. Research Objective

This study quantifies the influence of political social media influencers on public sentiment during Nigeria's 2023 Presidential Election. Using sentiment analysis enhanced with Nigerian political vernacular, we measure whether influencers merely reflect public opinion or actively shape it through an "engulfment effect."

---

## 2. Methodology

### 2.1 Data Collection

**Platform:** Twitter/X  
**Period:** May 1, 2022 - March 31, 2023  
**Collection Method:** Playwright-based web scraping with authenticated browser sessions

**Target Influencers (n=10):**
- **Obi Supporters (4):** AishaYesufu, SavvyRinu, DavidHundeyin, pamilerin
- **Atiku Supporters (3):** _dinomelaye, realFFK, BwalaDaniel
- **Tinubu Supporters (3):** fkeyamo, Omojuwa, seyilaw1

**Collection Parameters:**
- Maximum 50 posts per influencer
- Maximum 30 comments per post
- Posts filtered by candidate name keywords
- Comments filtered for spam, length (<3 words), and media-only content

### 2.2 Sentiment Analysis

**Tool:** VADER (Valence Aware Dictionary and sEntiment Reasoner)  
**Enhancement:** Custom Nigerian political lexicon integrated into VADER's scoring system

**Sentiment Classification:**
- Positive: compound score ≥ 0.05
- Negative: compound score ≤ -0.05
- Neutral: -0.05 < compound score < 0.05

### 2.3 Engulfment Metric

**Definition:** Engulfment Score = Average Comment Sentiment - Average Post Sentiment

**Interpretation:**
- Positive score: Comments more positive than influencer's posts
- Negative score: Comments more negative than influencer's posts
- Score near zero: Comments align with influencer's sentiment

---

## 3. Dataset Statistics

### 3.1 Corpus Size

**Total Data Points:**
- Influencers: 10
- Posts analyzed: 152
- Comments analyzed: 1,583
- Average comments per post: 10.4

**Data by Candidate:**
- Obi: 335 comments (21.2%)
- Atiku: 554 comments (35.0%)
- Tinubu: 694 comments (43.8%)

### 3.2 Data Quality

**Filtering Applied:**
- Spam removal (promotional content, external links)
- Short comment removal (<3 words)
- Media-only content removal
- Posts with <5 valid comments excluded

**Retention Rate:** ~58% of raw comments retained after filtering

---

## 4. Results

### 4.1 Overall Sentiment Distribution

**Aggregate (n=1,583):**
- Positive: 650 comments (41.1%)
- Neutral: 462 comments (29.2%)
- Negative: 471 comments (29.8%)

**Mean Sentiment Score:** +0.067 (slightly positive overall)

### 4.2 Sentiment by Candidate

| Candidate | Comments | Mean Sentiment | Positive % | Neutral % | Negative % |
|-----------|----------|----------------|------------|-----------|------------|
| Obi       | 335      | +0.149         | 47.5%      | 26.6%     | 26.0%      |
| Tinubu    | 694      | +0.078         | 43.2%      | 27.5%     | 29.3%      |
| Atiku     | 554      | +0.003         | 34.5%      | 32.9%     | 32.7%      |

**Finding:** Obi discourse most positive, Atiku discourse neutral/balanced, Tinubu discourse moderately positive.

### 4.3 Engulfment Analysis

**Top 5 Influencers by Engulfment Score:**

| Rank | Influencer    | Candidate | Posts | Comments | Post Sentiment | Comment Sentiment | Engulfment Score |
|------|---------------|-----------|-------|----------|----------------|-------------------|------------------|
| 1    | _dinomelaye   | Atiku     | 8     | 62       | -0.289         | -0.007            | +0.282           |
| 2    | AishaYesufu   | Obi       | 8     | 69       | +0.047         | +0.158            | +0.111           |
| 3    | DavidHundeyin | Obi       | 11    | 107      | +0.133         | +0.213            | +0.081           |
| 4    | realFFK       | Atiku     | 16    | 131      | -0.100         | -0.066            | +0.034           |
| 5    | SavvyRinu     | Obi       | 11    | 111      | +0.114         | +0.121            | +0.007           |

**Bottom 3 (Negative Engulfment):**

| Rank | Influencer  | Candidate | Posts | Comments | Post Sentiment | Comment Sentiment | Engulfment Score |
|------|-------------|-----------|-------|----------|----------------|-------------------|------------------|
| 8    | BwalaDaniel | Atiku     | 29    | 361      | +0.167         | +0.030            | -0.138           |
| 9    | Omojuwa     | Tinubu    | 23    | 240      | +0.254         | +0.063            | -0.191           |
| 10   | seyilaw1    | Tinubu    | 34    | 399      | +0.288         | +0.086            | -0.202           |

### 4.4 Key Observations

**Positive Engulfment (Comments more positive than posts):**
- _dinomelaye shows strongest effect (+0.282): negative posts generate more positive comments
- Obi influencers (AishaYesufu, DavidHundeyin) show moderate positive engulfment
- Suggests audience pushback or independent positive sentiment

**Negative Engulfment (Comments more negative than posts):**
- Tinubu influencers (seyilaw1, Omojuwa) show negative engulfment
- BwalaDaniel (Atiku) shows negative engulfment
- Positive posts generate less positive or more critical comments

**Minimal Engulfment:**
- SavvyRinu, realFFK, fkeyamo show alignment between post and comment sentiment
- Suggests audience agreement or echo chamber effect

---

## 5. Technical Implementation

### 5.1 Data Processing Pipeline

```
Raw Data Collection (Playwright)
    ↓
Merge Multiple Sources (3 JSON files)
    ↓
Data Cleaning (spam/short/media-only removal)
    ↓
Structured Nesting (Influencer → Posts → Comments)
    ↓
Sentiment Analysis (VADER + Nigerian Lexicon)
    ↓
Engulfment Calculation
    ↓
Academic Report Generation (JSON)
```

### 5.2 File Structure

**Input Files:**
- `complete_election_data_cleaned.json` - Cleaned nested data structure
- `naija_lexicon.json` - Nigerian political sentiment lexicon

**Processing Script:**
- `analyze_sentiment.py` - Main analysis pipeline

**Output Files:**
- `analyzed_complete_data.json` - Data with sentiment scores
- `academic_research_report_final.json` - Comprehensive results

---

## 6. Data Availability

**Research Data:**
- Complete dataset: `complete_election_data_cleaned.json`
- Analyzed results: `analyzed_complete_data.json`
- Academic report: `academic_research_report_final.json`

**Reproducibility:**
- Analysis script: `analyze_sentiment.py`
- Lexicon: `naija_lexicon.json`
- Methodology: This document

---

**Document Version:** 2.0 (Final Results)  
**Last Updated:** March 29, 2026  
**Status:** Analysis Complete
