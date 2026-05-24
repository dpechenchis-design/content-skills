# Cross-Platform Marketing Data Analysis Framework

## Purpose

Beyond PM-specific ad analysis, this framework enables Viktor to pull, analyze, and visualize marketing data across ALL of the founder's platforms — combining Hyros revenue data, Meta ad metrics, YouTube analytics, Instagram engagement, and ActiveCampaign email performance into unified dashboards and actionable reports.

## When to Activate

- the founder asks "how's marketing looking overall?"
- Analyzing performance across multiple channels (not just PM ads)
- Monthly or weekly marketing review
- Comparing channel effectiveness (paid vs organic, YouTube vs IG vs email)
- ROI analysis across the full funnel (ad spend → revenue)
- Identifying which channels drive the most Boardroom applications

## Data Sources & How to Pull

### 1. Hyros (Revenue Attribution)
```python
# Use Hyros integration for revenue data
# See skills/integrations/hyros/SKILL.md for API details
# Key metrics: revenue, LTV, attribution by source
```

### 2. Meta Ads (Paid Traffic)
```python
# Use Facebook integration for ad performance
# See skills/integrations/facebook/SKILL.md
# Key metrics: spend, CPM, CTR, CPA, ROAS, frequency
# Already tracked in propaganda_machine for PM funnel
```

### 3. YouTube Analytics
```python
# Use YouTube Analytics API integration
# See skills/integrations/youtube_analytics_api/SKILL.md
# Key metrics: views, watch time, CTR, subs gained, top videos
```

### 4. Instagram
```python
# Use Instagram integration
# See skills/integrations/instagram/SKILL.md
# Key metrics: reach, engagement rate, follower growth, top posts
```

### 5. ActiveCampaign (Email)
```python
# Use ActiveCampaign integration
# See skills/integrations/activecampaign/SKILL.md
# Key metrics: open rate, click rate, list growth, campaign performance
```

### 6. Looker Studio Dashboard
```python
# Use looker_studio skill for TEDi Enterprise data
# See skills/looker_studio/SKILL.md
```

## Analysis Frameworks

### Framework 1: Channel Performance Matrix
Compare all channels side-by-side:

```
CHANNEL          | COST    | LEADS | CLIENTS | REV    | ROI
─────────────────|─────────|────---|---------|--------|────
Meta Ads (PM)    | $X,XXX  | XX    | X       | $X,XXX | X.Xx
YouTube Organic  | $0      | XX    | X       | $X,XXX | ∞
Instagram Organic| $0      | XX    | X       | $X,XXX | ∞
Email Campaigns  | ~$XXX   | XX    | X       | $X,XXX | X.Xx
```

### Framework 2: Funnel Flow Analysis
Map the full journey from impression to revenue:

```
STAGE              | META    | YOUTUBE | IG      | EMAIL
───────────────────|─────────|─────────|─────────|──────
Impressions/Views  | XXX,XXX | XX,XXX  | XX,XXX  | X,XXX
Clicks/Engagement  | X,XXX   | X,XXX   | X,XXX   | XXX
Leads/Opt-ins      | XXX     | XX      | XX      | XX
Applications       | XX      | XX      | XX      | XX
Closes             | X       | X       | X       | X
Revenue            | $X,XXX  | $X,XXX  | $X,XXX  | $X,XXX
```

### Framework 3: Trend Analysis
Track key metrics over time (7-day, 30-day, 90-day windows):
- Is CPA trending up or down?
- Is organic reach growing or shrinking?
- Which content types are accelerating?
- Where is the highest-quality traffic coming from?

### Framework 4: Creative Fatigue Detection
For Meta ads specifically:
- Flag ads with declining CTR over 7/14/30-day windows
- Identify when frequency exceeds optimal thresholds (3+ frequency = fatigue risk)
- Compare active creative performance to historical benchmarks
- Recommend refresh timing

### Framework 5: Spend Efficiency Audit
Where is money being wasted?
- Ad sets burning budget with zero conversions
- Audience overlap inflating CPMs
- Budget pacing issues (over/under-spending vs targets)
- Day/time optimization opportunities

## Dashboard Output Formats

### Quick Summary (Slack Message)
```
📊 *Weekly Marketing Pulse — [Date Range]*

*Paid (Meta):* $X spent → X leads → $X rev (X.Xx ROAS)
*YouTube:* X,XXX views → X leads → X calls booked
*Instagram:* X,XXX reach → X DMs → X calls
*Email:* X,XXX sent → XX% open → X clicks → X calls

*Winner:* [Best performing channel/campaign]
*Alert:* [Anything concerning — rising CPA, declining engagement]
*Action:* [Top priority optimization]
```

### Detailed Report (PDF/Presentation)
Use `skills/pdf_creation` or `skills/pptx_editing` to create:
1. Executive summary with KPIs and trends
2. Channel-by-channel breakdown with visualizations
3. Creative performance ranking
4. Recommendations prioritized by impact

### Data Dashboard (Matplotlib/Plotly)
```python
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')

# Example: Channel comparison bar chart
channels = ['Meta Ads', 'YouTube', 'Instagram', 'Email']
revenue = [5000, 3000, 1500, 2000]
cost = [2000, 0, 0, 100]

fig, ax = plt.subplots(figsize=(10, 6))
x = range(len(channels))
ax.bar(x, revenue, width=0.4, label='Revenue', color='#2563eb')
ax.bar([i+0.4 for i in x], cost, width=0.4, label='Cost', color='#ef4444')
ax.set_xticks([i+0.2 for i in x])
ax.set_xticklabels(channels)
ax.legend()
ax.set_title('Channel Performance Comparison')
plt.tight_layout()
plt.savefig('[internal reference] dpi=150)
```

## Diagnostic Skills (Meta Ads Specific)

### CPA Spike Diagnosis
When CPA suddenly jumps:
1. Check if it's a creative fatigue issue (CTR declining)
2. Check if it's an audience saturation issue (frequency climbing)
3. Check if it's a market timing issue (seasonality, competition)
4. Check if landing page conversion dropped
5. Recommend fix for the root cause

### Wasted Spend Audit
Regularly check for:
- Ad sets spending with 0 conversions in 7+ days
- Audiences with CPMs 2x+ above account average
- Campaigns over/under-pacing vs daily budget
- Placements with high spend but low conversion rate

### Anomaly Detection
Flag unusual patterns vs 30-day baselines:
- Spend jumps/drops > 20%
- CTR changes > 30%
- Conversion rate shifts > 25%
- CPM spikes indicating competition changes

## Integration with PM Skill

This analytics framework extends (does not replace) the core `propaganda_machine` skill:
- PM skill = tactical PM funnel optimization with benchmark data
- This framework = cross-platform strategic analysis
- When PM numbers come up → use PM skill benchmarks
- When overall marketing review → use this framework
