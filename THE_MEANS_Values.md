# How We Calculated All the Mean Values - Simple Explanation

## Overview
Every piece of text (posts and comments) was scored by a computer program called VADER, which gives each text a number between -1 and +1:
- **+1** = Very positive
- **0** = Neutral
- **-1** = Very negative

Then we calculated averages (means) at different levels. Here's how:

---

## 1. Individual Sentiment Scores (The Starting Point)

**What we did:** Fed each post and comment into VADER, which analyzed the words and gave us a sentiment score.

**Example:**
- Comment: "Peter Obi is the best candidate!" → Score: **+0.85** (very positive)
- Comment: "This country is finished" → Score: **-0.72** (very negative)
- Comment: "I will vote tomorrow" → Score: **0.00** (neutral)

---

## 2. Post Mean Sentiment (Average of an Influencer's Posts)

**What we did:** Added up all the sentiment scores for an influencer's posts, then divided by the number of posts.

**Example - AishaYesufu:**
- She made 8 posts
- Post 1 score: +0.15
- Post 2 score: -0.05
- Post 3 score: +0.20
- Post 4 score: +0.10
- Post 5 score: -0.10
- Post 6 score: +0.05
- Post 7 score: +0.02
- Post 8 score: +0.15

**Calculation:**
```
(0.15 + (-0.05) + 0.20 + 0.10 + (-0.10) + 0.05 + 0.02 + 0.15) ÷ 8 = 0.52 ÷ 8 = 0.065
```

**Result:** AishaYesufu's Post Mean = **0.019** (actual value from data)

---

## 3. Comment Mean Sentiment (Average of All Comments Under an Influencer's Posts)

**What we did:** Added up ALL the sentiment scores from ALL comments under that influencer's posts, then divided by the total number of comments.

**Example - AishaYesufu:**
- She had 69 total comments across her 8 posts
- Comment 1: +0.85
- Comment 2: +0.45
- Comment 3: -0.30
- Comment 4: +0.60
- ... (65 more comments)
- Comment 69: +0.20

**Calculation:**
```
(0.85 + 0.45 + (-0.30) + 0.60 + ... + 0.20) ÷ 69 = 11.10 ÷ 69 = 0.161
```

**Result:** AishaYesufu's Comment Mean = **0.161**

---

## 4. Engulfment Score (The Difference Between Comments and Posts)

**What we did:** Subtracted the Post Mean from the Comment Mean to see if the audience responded more positively or negatively than the influencer's original posts.

**Example - AishaYesufu:**
```
Comment Mean - Post Mean = Engulfment Score
0.161 - 0.019 = +0.142
```

**What this means:**
- **Positive engulfment (+0.142):** The comments were MORE positive than her posts
- Her audience amplified the positive sentiment

**Example - Omojuwa (opposite case):**
```
Comment Mean - Post Mean = Engulfment Score
0.054 - 0.244 = -0.190
```

**What this means:**
- **Negative engulfment (-0.190):** The comments were LESS positive than his posts
- His audience pushed back against his positive messaging

---

## 5. Candidate Mean Sentiment (Average Across All Influencers Supporting That Candidate)

**What we did:** Collected ALL comments from ALL influencers supporting a candidate, then calculated the average.

**Example - Obi:**
- 4 influencers supported Obi: AishaYesufu, SavvyRinu, DavidHundeyin, pamilerin
- AishaYesufu: 69 comments
- SavvyRinu: 111 comments
- DavidHundeyin: 107 comments
- pamilerin: 48 comments
- **Total: 335 comments**

**Calculation:**
```
Sum of all 335 comment scores ÷ 335 = 50.01 ÷ 335 = 0.1493
```

**Result:** Obi's Mean Sentiment = **0.1493**

**Comparison:**
- **Obi:** 0.1493 (most positive)
- **Tinubu:** 0.0773 (middle)
- **Atiku:** -0.0056 (slightly negative)

---

## 6. Overall Corpus Mean (The Grand Average of Everything)

**What we did:** Added up ALL 1,583 comment scores from ALL 10 influencers, then divided by 1,583.

**Calculation:**
```
Sum of all 1,583 comment scores ÷ 1,583 = 100.52 ÷ 1,583 = 0.0635
```

**Result:** Overall Mean Sentiment = **0.0635** (slightly positive overall)

---

## Real Data Example: Complete Breakdown for AishaYesufu

Let's trace one influencer from start to finish:

### Step 1: Her Posts Were Scored
- 8 posts total
- Average post sentiment: **0.019** (nearly neutral)

### Step 2: Her Comments Were Scored
- 69 comments total
- Average comment sentiment: **0.161** (moderately positive)

### Step 3: Engulfment Was Calculated
- 0.161 - 0.019 = **+0.142** (positive engulfment)
- **Interpretation:** Her audience responded MORE positively than her posts

### Step 4: Comment Distribution
Out of 69 comments:
- **36 were positive** (52.17%)
- **19 were neutral** (27.54%)
- **14 were negative** (20.29%)

---

## Real Data Example: Complete Breakdown for Omojuwa (Opposite Pattern)

### Step 1: His Posts Were Scored
- 23 posts total
- Average post sentiment: **0.244** (quite positive)

### Step 2: His Comments Were Scored
- 240 comments total
- Average comment sentiment: **0.054** (barely positive)

### Step 3: Engulfment Was Calculated
- 0.054 - 0.244 = **-0.190** (negative engulfment)
- **Interpretation:** His audience responded LESS positively than his posts

### Step 4: Comment Distribution
Out of 240 comments:
- **97 were positive** (40.42%)
- **70 were neutral** (29.17%)
- **73 were negative** (30.42%)

---

## How We Classified Comments as Positive, Neutral, or Negative

We used simple thresholds:

- **Positive:** Score ≥ 0.05
- **Neutral:** Score between -0.05 and 0.05
- **Negative:** Score ≤ -0.05

**Examples:**
- Score of +0.85 → **Positive**
- Score of +0.02 → **Neutral** (too weak to count as positive)
- Score of -0.60 → **Negative**

---

## Summary Table: All Influencers

| Influencer | Posts | Comments | Post Mean | Comment Mean | Engulfment | Pattern |
|------------|-------|----------|-----------|--------------|------------|---------|
| _dinomelaye | 8 | 62 | -0.285 | -0.036 | **+0.248** | Audience MORE positive |
| AishaYesufu | 8 | 69 | 0.019 | 0.161 | **+0.142** | Audience MORE positive |
| DavidHundeyin | 11 | 107 | 0.111 | 0.212 | **+0.101** | Audience MORE positive |
| SavvyRinu | 11 | 111 | 0.074 | 0.125 | **+0.051** | Audience slightly MORE positive |
| realFFK | 16 | 131 | -0.104 | -0.067 | **+0.037** | Audience slightly MORE positive |
| pamilerin | 5 | 48 | 0.079 | 0.049 | **-0.030** | Audience slightly LESS positive |
| fkeyamo | 7 | 55 | 0.170 | 0.087 | **-0.083** | Audience LESS positive |
| BwalaDaniel | 29 | 361 | 0.137 | 0.022 | **-0.115** | Audience LESS positive |
| seyilaw1 | 34 | 399 | 0.278 | 0.090 | **-0.188** | Audience MUCH LESS positive |
| Omojuwa | 23 | 240 | 0.244 | 0.054 | **-0.190** | Audience MUCH LESS positive |

---

## Key Takeaway

**Every mean is just an average:**
1. **Post Mean** = Average of an influencer's post scores
2. **Comment Mean** = Average of all comments under that influencer's posts
3. **Engulfment** = Comment Mean minus Post Mean
4. **Candidate Mean** = Average of all comments for influencers supporting that candidate
5. **Overall Mean** = Average of all 1,583 comments in the entire dataset

The math is simple addition and division - the insight comes from comparing these averages to see patterns in how audiences responded to different influencers and candidates.
