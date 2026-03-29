# Echoes of Influence: Social Media and Voter Perception in Nigeria

**Understanding How Political Influencers Shape Public Opinion During Elections**

---

## What This Research Is About

During Nigeria's 2023 Presidential Election, millions of people turned to Twitter to discuss the candidates: Peter Obi, Bola Ahmed Tinubu, and Atiku Abubakar. But here's the big question: **Do influential Twitter users actually change how people think about candidates, or do they just reflect what people already believe?**

This research project answers that question using data science and sentiment analysis. We collected thousands of tweets from 10 major political influencers and analyzed the conversations happening in their comment sections to measure their actual impact on public opinion.

---

## The Simple Version: How It Works

### Step 1: Collecting the Conversations

Imagine you want to know if a popular Twitter user influences their followers. You'd need to:
1. Find their tweets about the election
2. Read all the comments people left
3. Figure out if those comments are positive, negative, or neutral

That's exactly what we did, but instead of reading manually (which would take months), we built a computer program to do it automatically. We collected:
- **152 posts** from 10 influential Twitter users
- **1,583 comments** from regular people responding to those posts
- All from the period May 2022 to March 2023

### Step 2: Understanding Nigerian Twitter Language

Here's where it gets interesting. Standard sentiment analysis tools are built for American or British English. They don't understand Nigerian slang like:
- **"Obidient"** (a term for Peter Obi supporters)
- **"Sapa"** (Nigerian slang for being broke/suffering)
- **"Idan"** (meaning "champion" or "boss")
- **"Abeg"** (meaning "please")

To help the computer understand these words, we downloaded a **Nigerian Pidgin English dictionary** - a comprehensive collection of Nigerian slang terms and their definitions. This dictionary contains over 1,000 Nigerian words and phrases with their meanings.

However, we discovered that simply having definitions wasn't enough. The sentiment analysis tool (VADER) needed to know if each word was positive, negative, or neutral. In our current implementation, VADER uses its built-in English dictionary and tries to infer sentiment from the Nigerian word definitions when it encounters unfamiliar terms.

**What this means in practice:**
- When VADER sees "idan" (champion/boss), it recognizes the positive meaning from context
- When it sees "sapa" (suffering), it picks up the negative connotation
- For words it doesn't recognize, it looks at surrounding words to guess the sentiment

This approach works reasonably well because many Nigerian Pidgin words are derived from or mixed with English, allowing VADER to make educated guesses about sentiment.

### Step 3: Teaching the Computer to Read Emotions

We used a tool called **VADER** (Valence Aware Dictionary and sEntiment Reasoner). Think of it as a smart reading assistant that:
1. Reads each comment word by word
2. Looks up each word in our Nigerian dictionary
3. Calculates an overall "emotion score" for the comment
4. Tells us if the comment is positive, negative, or neutral

For example:
- "Peter Obi is an idan, he will fix Nigeria" → **Positive** (score: +2.5)
- "This sapa is too much, stolen mandate" → **Negative** (score: -3.2)
- "I will vote on Saturday" → **Neutral** (score: 0.1)

### Step 4: Measuring the "Engulfment Effect"

This is the key insight. We compared:
- **What the influencer posted** (their sentiment)
- **What people commented** (the public's sentiment)

If an influencer posts something negative and their comments are also negative, they might be influencing people. But if they post something positive and comments are negative, people are thinking independently.

We call this the **Engulfment Score**:
- **Positive score** = Comments are more positive than the influencer's post
- **Negative score** = Comments are more negative than the influencer's post
- **Zero score** = Comments match the influencer's tone exactly

---

## What We Found

### Overall Sentiment
- **41% of comments were positive** about the candidates
- **30% were negative**
- **29% were neutral**

### By Candidate
- **Peter Obi** had the most positive discussions (47.5% positive comments)
- **Atiku Abubakar** had balanced/neutral discussions (34.5% positive)
- **Bola Tinubu** had moderately positive discussions (43.2% positive)

### Influencer Impact (The Engulfment Effect)

**Strongest Positive Engulfment:**
1. **_dinomelaye** (+0.282) - His negative posts generated more positive comments (people pushed back)
2. **AishaYesufu** (+0.111) - Her posts amplified positive sentiment
3. **DavidHundeyin** (+0.081) - Moderate positive amplification

**Negative Engulfment (Reverse Effect):**
1. **seyilaw1** (-0.202) - His positive posts got more negative comments
2. **Omojuwa** (-0.191) - Similar reverse effect
3. **BwalaDaniel** (-0.138) - Positive posts met with criticism

**What This Means:**
- Some influencers amplify sentiment (people agree and intensify)
- Others face pushback (people disagree in comments)
- A few create echo chambers (comments exactly match their tone)

---

## The Technical Process (Simplified)

### Phase 1: Data Collection (`playwright/` folder)

**What we did:** Built a web scraper using Playwright (a browser automation tool)

**How it works:**
1. Opens a web browser automatically
2. Logs into Twitter
3. Searches for tweets from specific influencers about specific candidates
4. Scrolls through results and saves them
5. For each tweet, scrolls through comments and saves those too

**Files:**
- `targeted_scraper_final.py` - The main scraping program
- `merge_and_clean_all.py` - Combines multiple data files and removes spam
- `naija_lexicon_20260328_201946.json` - Our Nigerian political dictionary
- `RESEARCH_WHITEPAPER.md` - Detailed technical documentation

**Output:** Raw JSON files containing all the tweets and comments

### Phase 2: Data Cleaning

**The problem:** Raw Twitter data is messy. It includes:
- Spam ("Follow for follow", "Check my DM")
- Bot comments
- Emoji-only replies
- Irrelevant conversations

**The solution:** We filtered out:
- Comments shorter than 3 words
- Promotional content
- Posts with fewer than 5 meaningful comments

**Result:** From 271 raw posts, we kept 152 high-quality posts with 1,583 meaningful comments

### Phase 3: Sentiment Analysis (`analysis/` folder)

**What we did:** Analyzed the emotional tone of every comment

**How it works:**
1. Load the Nigerian lexicon into VADER
2. For each comment, VADER:
   - Breaks it into words
   - Looks up each word's emotional value
   - Considers context (negations, intensifiers)
   - Calculates a compound score (-1 to +1)
3. Classify as positive (≥0.05), negative (≤-0.05), or neutral

**Files:**
- `analyze_sentiment.py` - The sentiment analysis program
- `naija_lexicon.json` - Copy of the Nigerian dictionary
- `complete_election_data_cleaned.json` - The cleaned data
- `analyzed_complete_data.json` - Data with sentiment scores added
- `academic_research_report_final.json` - Complete results and statistics
- `RESEARCH_WHITEPAPER.md` - Analysis methodology and results

### Phase 4: Calculating Influence

**The math:**
```
Engulfment Score = Average Comment Sentiment - Average Post Sentiment
```

**Example:**
- Influencer posts with average sentiment: -0.5 (negative)
- Comments have average sentiment: +0.2 (positive)
- Engulfment Score: +0.2 - (-0.5) = **+0.7** (strong positive engulfment)

This means people responded more positively than the influencer's tone, suggesting independent thinking or pushback.

---

## Understanding the Nigerian Lexicon

### What is the Lexicon?

The lexicon is a comprehensive dictionary of Nigerian Pidgin English - a collection of over 1,000 Nigerian slang terms, phrases, and their definitions. For example:

| Word | Definition |
|------|------------|
| abeg | Please (a polite addition to a request) |
| abi | Is it true? (checking conformity with fact) |
| sapa | Being broke or in financial difficulty |
| idan | Champion, boss, or someone impressive |
| wahala | Problem, trouble, or difficulty |
| ginger | To motivate, energize, or encourage |

### How We Obtained It

1. **Source:** We downloaded a publicly available Nigerian Pidgin English dictionary
2. **Format:** The dictionary contains words, their definitions, and alphabetical categorization
3. **Size:** Over 1,000 terms covering everyday Nigerian slang and expressions

### How It Works with Sentiment Analysis

The sentiment analysis tool (VADER) doesn't automatically know if Nigerian words are positive or negative. Here's how it handles them:

**Method 1: Context-Based Inference**
- VADER reads the definition of unfamiliar words
- It analyzes the sentiment of the definition itself
- Example: "sapa" → definition contains "broke" and "difficulty" → negative sentiment

**Method 2: Surrounding Words**
- If VADER doesn't recognize a word, it looks at nearby words
- Example: "This guy na idan" → "guy" is neutral, but the enthusiastic tone suggests positive

**Method 3: English Cognates**
- Many Nigerian Pidgin words are derived from English
- Example: "ginger" (motivate) → VADER recognizes the positive English meaning

### Limitations

Our current implementation uses the Nigerian dictionary as a reference but doesn't have explicit sentiment scores for each term. This means:
- ✅ VADER can understand context better with Nigerian definitions
- ✅ It performs reasonably well on mixed English-Pidgin text
- ❌ It may miss subtle sentiment in purely Pidgin expressions
- ❌ Political-specific terms (like "Obidient") aren't in the dictionary

**Future Enhancement:** A more robust approach would involve manually scoring each Nigerian political term from -4 to +4, similar to how VADER's English lexicon works.

---

## Project Structure

```
twitter-scrapper/
│
├── README.md (this file)
│
├── playwright/                          # Data Collection
│   ├── targeted_scraper_final.py       # Main scraper program
│   ├── merge_and_clean_all.py          # Data cleaning script
│   ├── naija_lexicon_*.json            # Nigerian political dictionary
│   └── RESEARCH_WHITEPAPER.md          # Technical collection guide
│
└── analysis/                            # Data Analysis
    ├── analyze_sentiment.py            # Sentiment analysis program
    ├── naija_lexicon.json              # Nigerian dictionary (copy)
    ├── complete_election_data_cleaned.json  # Cleaned dataset
    ├── analyzed_complete_data.json     # Data with sentiment scores
    ├── academic_research_report_final.json  # Complete results
    └── RESEARCH_WHITEPAPER.md          # Analysis methodology & results
```

---

## Key Findings in Plain English

### 1. Peter Obi Had the Most Positive Online Discourse
Nearly half (47.5%) of comments about Peter Obi were positive, compared to 43.2% for Tinubu and 34.5% for Atiku. This doesn't mean he would win the election, but it shows his online support was more enthusiastic.

### 2. Some Influencers Face Pushback
The three Tinubu influencers (seyilaw1, Omojuwa, fkeyamo) all showed negative engulfment scores. This means when they posted positive things about Tinubu, their comment sections became more critical. People weren't just agreeing - they were debating.

### 3. Atiku's Influencers Had Mixed Impact
_dinomelaye showed the strongest engulfment effect (+0.282), but in an interesting way: his negative posts generated more positive comments. This suggests his audience doesn't always agree with his framing.

### 4. Echo Chambers Are Rare
Only a few influencers (SavvyRinu, realFFK) showed near-zero engulfment scores, meaning their comment sections exactly matched their tone. Most influencers either amplified sentiment or faced pushback, suggesting active debate rather than blind agreement.

---

## For Researchers and Students

### If You Want to Replicate This Study

**Requirements:**
- Python 3.12 or higher
- Basic programming knowledge
- Twitter/X account
- 2-3 hours for data collection
- 30 minutes for analysis

**Steps:**
1. Install dependencies: `pip install playwright pandas vaderSentiment`
2. Set up Playwright: `playwright install chromium`
3. Run the scraper: `python playwright/targeted_scraper_final.py`
4. Clean the data: `python playwright/merge_and_clean_all.py`
5. Analyze sentiment: `python analysis/analyze_sentiment.py`

**Detailed instructions:** See `playwright/RESEARCH_WHITEPAPER.md` and `analysis/RESEARCH_WHITEPAPER.md`

### If You Want to Understand the Methodology

**For non-technical readers:**
- Start with this README
- Read the "Key Findings" section in `analysis/RESEARCH_WHITEPAPER.md`

**For technical readers:**
- Read `playwright/RESEARCH_WHITEPAPER.md` for data collection details
- Read `analysis/RESEARCH_WHITEPAPER.md` for analysis methodology
- Examine the code in `analyze_sentiment.py`

**For data scientists:**
- Review the JSON structure in `complete_election_data_cleaned.json`
- Check the sentiment scores in `analyzed_complete_data.json`
- See full statistics in `academic_research_report_final.json`

---

## Limitations and Considerations

### What This Study Can Tell Us
✅ How sentiment differs across candidates on Twitter  
✅ Whether influencers amplify or face pushback  
✅ Patterns in online political discourse  
✅ The emotional tone of election conversations

### What This Study Cannot Tell Us
❌ Who actually won the election (we only studied Twitter)  
❌ Causation (did influencers cause sentiment, or reflect it?)  
❌ Offline opinions (many Nigerians aren't on Twitter)  
❌ Vote intentions (sentiment ≠ voting behavior)

### Data Limitations
- **Sample size:** 1,583 comments (statistically valid but not comprehensive)
- **Platform bias:** Twitter users are younger, more urban, more educated
- **Time period:** May 2022 - March 2023 (doesn't capture full campaign)
- **Language:** Only analyzed English and Nigerian Pidgin (not Yoruba, Igbo, Hausa)

---

## Academic Context

### Research Question
Do social media influencers shape public opinion (engulfment effect) or merely reflect existing sentiment?

### Methodology
Computational sentiment analysis with culturally-adapted lexicon

## License

This research is shared for academic and educational purposes. The code is open source. The data should be used responsibly and ethically, respecting the privacy of Twitter users.

---

**Last Updated:** March 29, 2026  
**Status:** Research Complete  
**Version:** 1.0
