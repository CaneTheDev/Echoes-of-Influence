# Quantitative Analysis: Social Media Influence and Voter Perception

## 1. Project Overview

This document serves as an intermediate representation for a PDF report detailing social media engagement during the Nigerian 2023 Presidential Election. The objective is to collect data and analyze it purely from a numerical and statistical perspective, avoiding subjective valuation or emotional interpretation of the narratives.

The methodology involves automated data collection of Twitter conversations across 10 influencers, analyzing 152 original posts and 1,583 corresponding comments. Using sentiment analysis (VADER) enhanced with a Nigerian Pidgin English lexicon (1,852 terms with 844 sentiment-scored words), each comment and post was assigned a numerical polarity score to measure the deviation between the original post sentiment and the audience response sentiment (the Engulfment Score).

## 2. Quantitative Results

The total corpus comprises 1,583 analyzed comments with an average of 10.41 comments per post. Across all collected data, the numerical sentiment distribution was:

- **Positive:** 42.14% (667 comments)
- **Negative:** 30.95% (490 comments)
- **Neutral:** 26.91% (426 comments)

### 2.1 Candidate Aggregate Data

The table below describes the numerical sentiment distribution across the three primary presidential candidates based strictly on the aggregated comments.

| Candidate | Total Comments | Mean Sentiment Score | Positive (%) | Negative (%) | Neutral (%) |
|-----------|----------------|----------------------|--------------|--------------|-------------|
| Obi       | 335            | 0.1493               | 54.33%       | 25.67%       | 20.00%      |
| Tinubu    | 694            | 0.0773               | 44.38%       | 29.54%       | 26.08%      |
| Atiku     | 554            | -0.0056              | 33.75%       | 36.82%       | 29.42%      |

### 2.2 Influencer Engulfment Metrics

The engulfment score quantifies the numerical deviation between the mean sentiment of an influencer's posts and the mean sentiment of the corresponding comments (calculated as `Comment Score - Post Score`).

| Influencer    | Candidate | Posts Analyzed | Comments Analyzed | Post Mean | Comment Mean | Engulfment Score |
|---------------|-----------|----------------|-------------------|-----------|--------------|------------------|
| _dinomelaye   | Atiku     | 8              | 62                | -0.2850   | -0.0366      | +0.2484          |
| AishaYesufu   | Obi       | 8              | 69                | 0.0190    | 0.1606       | +0.1416          |
| DavidHundeyin | Obi       | 11             | 107               | 0.1110    | 0.2115       | +0.1005          |
| SavvyRinu     | Obi       | 11             | 111               | 0.0740    | 0.1249       | +0.0509          |
| realFFK       | Atiku     | 16             | 131               | -0.1040   | -0.0673      | +0.0367          |
| pamilerin     | Obi       | 5              | 48                | 0.0790    | 0.0489       | -0.0301          |
| fkeyamo       | Tinubu    | 7              | 55                | 0.1700    | 0.0867       | -0.0833          |
| BwalaDaniel   | Atiku     | 29             | 361               | 0.1370    | 0.0218       | -0.1152          |
| seyilaw1      | Tinubu    | 34             | 399               | 0.2780    | 0.0897       | -0.1883          |
| Omojuwa       | Tinubu    | 23             | 240               | 0.2440    | 0.0536       | -0.1904          |

## 3. Data Analysis

The data presents the following numerical correlations and patterns:

### 3.1 Volume Variations

The data points collected are distributed unevenly across candidates:
- **Tinubu** accounts for the highest volume of comments at 43.8% (694 of 1,583)
- **Atiku** follows at 35.0% (554 comments)
- **Obi** represents 21.2% (335 comments)

### 3.2 Sentiment Scoring Metrics

- **Obi's data set** exhibited the highest mean average sentiment score at **0.1493**, mapping to the highest ratio of positive distribution (54.33%) and the lowest negative parameter (25.67%).

- **Atiku's data output** showed the lowest mean sentiment at **-0.0056** (slightly negative). This value results from a distribution of 33.75% positive, 29.42% neutral, and 36.82% negative.

- **Tinubu's data** places numerically between the two with a **0.0773** mean sentiment and a distribution of 44.38% positive and 29.54% negative.

### 3.3 Engulfment Score Deviations

**Numerical positive deviations** (where the comment polarity values are higher than post polarity values):
- Most significant for `_dinomelaye` (variance of **+0.2484**) and `AishaYesufu` (**+0.1416**)
- This denotes a mathematical increase in positive polarity from the origin point
- Also observed in `DavidHundeyin` (+0.1005), `SavvyRinu` (+0.0509), and `realFFK` (+0.0367)

**Numerical negative deviations** (where comment polarity values are lower than post polarity values):
- Most pronounced for `Omojuwa` (**-0.1904**), `seyilaw1` (**-0.1883**), and `BwalaDaniel` (**-0.1152**)
- This data indicates a mathematical decrease in polarity compared to the original post metrics
- Also observed in `fkeyamo` (-0.0833) and `pamilerin` (-0.0301)

**Minimal variance** (stabilization between origin and endpoint):
- Measured in `pamilerin` (-0.0301), `realFFK` (+0.0367), and `SavvyRinu` (+0.0509)
- Shows a direct statistical correlation between post and comment sentiment

## 4. Methodology Notes

### 4.1 Lexicon Integration

The sentiment analysis was enhanced with a Nigerian Pidgin English lexicon downloaded from **[NaijaLingo.com](http://naijalingo.com/)**, a comprehensive online resource for learning Nigerian Pidgin English. The lexicon contains:
- **1,852 total Nigerian Pidgin terms** with definitions
- **844 terms with sentiment scores** (non-neutral terms)
- Sentiment scores derived by analyzing the definitions themselves using VADER

### 4.2 Technical Implementation

**Custom Python Analysis Pipeline:**

The entire sentiment analysis is implemented using a custom Python script (`analyze_sentiment.py`) with the following libraries:
- `json` - For loading and parsing Nigerian lexicon and election data
- `pandas` - For organizing and analyzing engulfment metrics
- `vaderSentiment` - Base sentiment analysis engine (enhanced with Nigerian lexicon)
- `pathlib` - For file path management

The definition-based scoring method works as follows:
1. Each Nigerian word's definition is analyzed for sentiment
2. Example: "sapa" → "Being broke or in financial difficulty" → negative score
3. Example: "idan" → "Champion, boss, or someone impressive" → positive score
4. The definition's sentiment score is assigned to the Nigerian word
5. These scored words are added to VADER's internal lexicon

### 4.3 Data Quality

- **Total posts collected:** 271 (raw)
- **Posts retained after cleaning:** 152 (56% retention rate)
- **Total comments collected:** ~2,700 (raw)
- **Comments retained after cleaning:** 1,583 (58% retention rate)
- **Filtering criteria:** Spam removal, minimum 3 words, media-only content excluded

## 5. Limitations

This analysis is strictly based on the mathematical outputs generated by the sentiment application. It is limited to dataset quantification and abstains from:
- Inferring psychological motivations
- Predicting offline behavior
- Making political value judgments
- Establishing causation (only correlation is measured)

The data represents Twitter discourse only and does not capture:
- Offline voter sentiment
- Non-English/Non-Pidgin language discussions
- Private conversations
- Sentiment from other social media platforms

---

**Data Collection Period:** May 2022 - March 2023  
**Analysis Completed:** March 29, 2026  
**Methodology:** VADER Sentiment Analysis with Nigerian Pidgin Lexicon Enhancement  
**Total Data Points:** 1,583 comments across 152 posts from 10 influencers
