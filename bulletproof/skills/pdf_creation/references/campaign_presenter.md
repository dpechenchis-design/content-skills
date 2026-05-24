# Campaign Presentation Framework

## Purpose

Transform raw marketing data, campaign results, and strategy materials into polished, on-brand presentations and reports. This skill bridges the gap between data analysis and client/internal communication — making the founder's marketing results look as professional as his coaching.

## When to Activate

- the founder asks for a campaign performance report or presentation
- Creating QBR (Quarterly Business Review) materials
- Building marketing strategy decks for internal use
- Preparing Boardroom-facing materials showing methodology
- Monthly recap reports
- Creating case study presentations from client results

## Presentation Types

### 1. Campaign Performance Report
*When: After a campaign period (weekly, monthly, quarterly)*

Structure:
1. **Executive Summary** — 3-5 key numbers, overall verdict
2. **Performance Dashboard** — Visual charts for spend, revenue, ROAS, leads, CPA
3. **Channel Breakdown** — Meta, YouTube, IG, Email side-by-side
4. **Creative Performance** — Top and bottom performing creatives with screenshots
5. **Insights & Learnings** — What worked, what didn't, why
6. **Recommendations** — Prioritized next steps
7. **Appendix** — Raw data tables

### 2. Marketing Strategy Deck
*When: Planning next campaign phase or presenting strategy*

Structure:
1. **Market Context** — Trends, competitor landscape, opportunities
2. **Target Avatar** — Deep profile with pain points and desires
3. **Campaign Objectives** — Clear goals with KPIs
4. **Channel Strategy** — What we're doing on each platform and why
5. **Creative Direction** — Theme, angles, examples
6. **Budget Allocation** — Spend plan by channel
7. **Timeline** — Key milestones and launch dates
8. **Success Criteria** — How we'll measure win/lose

### 3. Monthly Business Recap
*When: Monthly executive-level view*

Structure:
1. **Headline Numbers** — Revenue, profit, new clients, churn
2. **Acquisition Metrics** — Leads, applications, close rate, CPA
3. **Content Performance** — YouTube views, IG engagement, email metrics
4. **Client Results** — Wins, testimonials, retention
5. **Operational Health** — Support volume, satisfaction, team bandwidth
6. **Next Month Focus** — Top 3 priorities

### 4. Case Study / Testimonial Showcase
*When: Turning client results into marketing assets*

Structure:
1. **The Client** — Who they are, where they started
2. **The Challenge** — Specific problem they faced
3. **The Solution** — What the founder/Boardroom provided
4. **The Results** — Hard numbers + timeline
5. **Key Quote** — Direct testimonial
6. **The Method** — Framework that made it work (Protocol reference)

## Brand Guidelines for Presentations

### Colors
- Primary: Black (#000000) and White (#FFFFFF)
- Accent: Match [Your Company Name] brand colors
- Charts: Blue (#2563eb) for positive, Red (#ef4444) for negative, Gray (#6b7280) for neutral

### Typography
- Headlines: Bold, clean sans-serif
- Body: Regular weight, easy to read
- Numbers: Large, prominent — let data be the hero

### Design Principles
- Clean, minimal layouts — the founder's brand is sophisticated, not cluttered
- Data-first — lead with numbers, then explain
- Screenshot-heavy — show don't tell
- White space > decoration
- No stock photos — use actual screenshots, data, and client results

## Technical Implementation

### PDF Reports (Primary)
Use `skills/pdf_creation/SKILL.md` for HTML → PDF:

```python
# Template structure for campaign report
html_template = """
<!DOCTYPE html>
<html>
<head>
    <style>
        body { font-family: 'Inter', sans-serif; color: #1a1a1a; }
        .hero-stat { font-size: 48px; font-weight: 700; }
        .metric-card { 
            background: #f8f9fa; 
            border-radius: 12px; 
            padding: 24px;
            text-align: center;
        }
        .trend-up { color: #16a34a; }
        .trend-down { color: #dc2626; }
        .chart-container { margin: 24px 0; }
        h1 { font-size: 32px; letter-spacing: -0.5px; }
        h2 { font-size: 24px; color: #374151; }
    </style>
</head>
<body>
    <h1>Campaign Performance Report</h1>
    <div class="date-range">{{ date_range }}</div>
    
    <div class="metrics-grid">
        <div class="metric-card">
            <div class="hero-stat">{{ revenue }}</div>
            <div>Revenue</div>
        </div>
        <!-- More metric cards -->
    </div>
    
    <!-- Charts as embedded images -->
    <div class="chart-container">
        <img src="{{ chart_path }}" width="100%">
    </div>
    
    <!-- Insights section -->
    <h2>Key Insights</h2>
    <!-- Content -->
</body>
</html>
"""
```

### Chart Generation
```python
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')

# Performance over time
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Revenue trend
axes[0,0].plot(dates, revenue, color='#2563eb', linewidth=2)
axes[0,0].set_title('Revenue', fontweight='bold')
axes[0,0].fill_between(dates, revenue, alpha=0.1, color='#2563eb')

# CPA trend
axes[0,1].plot(dates, cpa, color='#ef4444', linewidth=2)
axes[0,1].set_title('Cost Per Acquisition', fontweight='bold')

# Leads by channel
axes[1,0].bar(channels, leads, color=['#2563eb', '#10b981', '#f59e0b', '#8b5cf6'])
axes[1,0].set_title('Leads by Channel', fontweight='bold')

# ROAS trend
axes[1,1].plot(dates, roas, color='#16a34a', linewidth=2)
axes[1,1].axhline(y=2.0, color='gray', linestyle='--', alpha=0.5)
axes[1,1].set_title('ROAS', fontweight='bold')

plt.tight_layout()
plt.savefig('[internal reference] dpi=200, bbox_inches='tight')
```

### PowerPoint Decks
Use `skills/pptx_editing/SKILL.md` for slide-based presentations:
- Strategy decks that need to be presented live
- Boardroom member materials
- Case studies for social proof

## Delivery

- **PDF reports**: Upload to Slack or Google Drive
- **Quick summaries**: Deliver as Slack messages with key charts
- **Full decks**: Upload as PDF or PPTX depending on use case
- **Dashboard images**: Generate charts and share in Slack threads

## Quality Checklist

Before delivering any presentation:
- [ ] All numbers verified against source data
- [ ] Date ranges clearly stated
- [ ] Trends shown with context (up/down vs what baseline?)
- [ ] Recommendations are specific and actionable
- [ ] No typos or formatting issues
- [ ] Brand-consistent styling
- [ ] Charts have clear labels and legends
