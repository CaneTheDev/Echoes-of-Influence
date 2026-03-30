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
**Enhancement:** Definition-based sentiment scoring with Nigerian Pidgin English lexicon from **[NaijaLingo.com](http://naijalingo.com/)**

**Custom Python Implementation:**

The analysis uses a fully custom Python script (`analyze_sentiment.py`) with the following libraries:
- `json` - For loading and parsing Nigerian lexicon and election data
- `pandas` - For organizing and analyzing engulfment metrics
- `vaderSentiment` - Base sentiment analysis engine (enhanced with Nigerian lexicon)
- `pathlib` - For file path management

**Lexicon Integration Method:**
1. Load 1,852 Nigerian Pidgin terms with definitions from NaijaLingo.com
2. Analyze each definition's sentiment using VADER
3. Extract sentiment scores from definitions (844 non-neutral terms)
4. Add scored Nigerian words to VADER's internal lexicon
5. Analyze all comments with enhanced lexicon

**Why This Works:**
- Nigerian word definitions contain English sentiment-bearing words
- Example: "sapa" → "Being broke or in financial difficulty" → negative sentiment
- Example: "idan" → "Champion, boss, or someone impressive" → positive sentiment
- Definition sentiment accurately reflects the Nigerian word's cultural meaning

**Sentiment Classification:**
- Positive: compound score ≥ 0.05
- Negative: compound score ≤ -0.05
- Neutral: -0.05 < compound score < 0.05

**Technical Implementation:**
```python
# For each Nigerian word in lexicon
for word, definition in naija_dictionary.items():
    # Analyze the definition's sentiment
    definition_sentiment = vader.polarity_scores(definition)
    valence = definition_sentiment['compound']
    
    # Add to VADER if non-neutral
    if abs(valence) > 0.05:
        vader.lexicon[word] = valence
```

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
- Positive: 667 comments (42.1%)
- Neutral: 426 comments (26.9%)
- Negative: 490 comments (31.0%)

**Mean Sentiment Score:** +0.064 (slightly positive overall)

### 4.2 Sentiment by Candidate

| Candidate | Comments | Mean Sentiment | Positive % | Neutral % | Negative % |
|-----------|----------|----------------|------------|-----------|------------|
| Obi       | 335      | +0.149         | 54.3%      | 20.0%     | 25.7%      |
| Tinubu    | 694      | +0.077         | 44.4%      | 26.1%     | 29.5%      |
| Atiku     | 554      | -0.006         | 33.8%      | 29.4%     | 36.8%      |

**Finding:** Obi discourse most positive, Atiku discourse neutral/balanced, Tinubu discourse moderately positive.

### 4.3 Engulfment Analysis

**Top 5 Influencers by Engulfment Score:**

| Rank | Influencer    | Candidate | Posts | Comments | Post Sentiment | Comment Sentiment | Engulfment Score |
|------|---------------|-----------|-------|----------|----------------|-------------------|------------------|
| 1    | _dinomelaye   | Atiku     | 8     | 62       | -0.285         | -0.036            | +0.248           |
| 2    | AishaYesufu   | Obi       | 8     | 69       | +0.019         | +0.161            | +0.142           |
| 3    | DavidHundeyin | Obi       | 11    | 107      | +0.111         | +0.212            | +0.101           |
| 4    | SavvyRinu     | Obi       | 11    | 111      | +0.074         | +0.125            | +0.051           |
| 5    | realFFK       | Atiku     | 16    | 131      | -0.104         | -0.067            | +0.037           |

**Bottom 3 (Negative Engulfment):**

| Rank | Influencer  | Candidate | Posts | Comments | Post Sentiment | Comment Sentiment | Engulfment Score |
|------|-------------|-----------|-------|----------|----------------|-------------------|------------------|
| 8    | fkeyamo     | Tinubu    | 7     | 55       | +0.170         | +0.087            | -0.083           |
| 9    | BwalaDaniel | Atiku     | 29    | 361      | +0.137         | +0.022            | -0.115           |
| 10   | Omojuwa     | Tinubu    | 23    | 240      | +0.244         | +0.054            | -0.189           |
| 11   | seyilaw1    | Tinubu    | 34    | 399      | +0.278         | +0.090            | -0.188           |

### 4.4 Key Observations

**Positive Engulfment (Comments more positive than posts):**
- _dinomelaye shows strongest effect (+0.248): negative posts generate more positive comments
- Obi influencers (AishaYesufu, DavidHundeyin) show moderate positive engulfment
- Suggests audience pushback or independent positive sentiment

**Negative Engulfment (Comments more negative than posts):**
- Tinubu influencers (Omojuwa, seyilaw1) show strong negative engulfment
- BwalaDaniel (Atiku) shows moderate negative engulfment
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
- `naija_lexicon.json` - Nigerian Pidgin English dictionary from [NaijaLingo.com](http://naijalingo.com/)

**Processing Script:**
- `analyze_sentiment.py` - Custom sentiment analysis pipeline with Nigerian lexicon integration
- `generate_academic_report.py` - Report generation script

**Custom Implementation Features:**
- Custom `NigerianSentimentAnalyzer` class extending VADER
- Definition-based sentiment scoring for Nigerian Pidgin words
- Nested JSON traversal (Influencer → Posts → Comments)
- Engulfment score calculation algorithm
- Statistical aggregation and reporting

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
