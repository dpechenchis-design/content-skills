"""
Survey Analysis Script — the founder's Standard Format
Usage: Modify CSV_PATH and TEXT_COLS, then run with `uv run python skills/survey_analysis/scripts/analyze_survey.py`
"""

import csv
import re
from collections import Counter

# ── CONFIG ──────────────────────────────────────────────────────────────
CSV_PATH = "[internal reference]

# Columns containing open-ended text responses to analyze
TEXT_COLS = [
    "What are 3 things you'd like to learn at the event?",
    "What is your #1 outcome for the event?",
    "What did you like best that you want to do/see/learn MORE of?",
    "What did you dislike that you want to do/see/learn LESS of?",
    "Is there anything else you'd like us to know?"
]

# Responses to skip (placeholder/empty answers)
SKIP_VALUES = {'x', 'no', 'nope', 'n/a', 'not sure yet', 'not really.', 'not sure', ''}

# ── STOP WORDS ──────────────────────────────────────────────────────────
STOP_WORDS = {
    # Articles, prepositions, conjunctions
    'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with',
    'is', 'it', 'that', 'this', 'was', 'are', 'be', 'been', 'being', 'have', 'has', 'had',
    # Modals
    'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might', 'can',
    # Pronouns
    'i', 'me', 'my', 'we', 'our', 'you', 'your', 'they', 'them', 'their', 'he', 'she',
    'his', 'her', 'its', 'what', 'how', 'when', 'where', 'who', 'which', 'why',
    # Common verbs
    'not', 'no', 'so', 'if', 'from', 'by', 'as', 'up', 'out', 'about', 'into',
    'more', 'just', 'also', 'like', 'want', 'really', 'think', 'know', 'get',
    'im', 'ive', 'dont', 'thats', 'thing', 'things', 'looking', 'need', 'going',
    'make', 'sure', 'well', 'much', 'even', 'still', 'right', 'some', 'all',
    'am', 'than', 'too', 'very', 'own', 'back', 'around', 'here', 'there',
    'one', 'able', 'lot', 'use', 'new', 'good', 'great', 'better', 'best',
    'after', 'before', 'over', 'most', 'other', 'any', 'each', 'few',
    # Exclude 'the founder' per instructions
    'the founder', 'johns',
    # Filler
    'x', 'etc', 'lol', 'currently', 'based', 'without',
    'something', 'everything', 'anything', 'someone', 'nothing',
    'come', 'came', 'away', 'down', 'whether', 'already',
    'feel', 'help', 'done', 'doing', 'take', 'took', 'went',
    'way', 'ways', 'day', 'days', 'time', 'first', 'last', 'next',
    're', 've', 'll', 'didn', 'doesn', 'wouldn', 'couldn', 'shouldn',
    'probably', 'honestly', 'definitely', 'literally', 'basically',
    'wanted', 'learn', 'leave', 'keep', 'start', 'love', 'see',
    'understand', 'understanding', 'build', 'kind', 'yeah', 'yes',
    'looking', 'forward', 'getting', 'working', 'running', 'making',
    'using', 'including', 'during', 'long', 'ever', 'now', 'then',
    'same', 'many', 'two', 'three', 'part', 'put', 'give', 'set',
    'trying', 'ensure', 'top', 'run', 'enough', 'let',
    'because', 'since', 'while', 'both', 'between', 'through',
    'specific', 'actually', 'information', 'experience', 'possible',
    # Meta-event words (adjust per survey context)
    'event', 'mastermind', 'excited', 'trip', 'attend', 'attending',
    'survey', 'group', 'room', 'told', 'said',
    # General filler
    'people', 'person', 'idea', 'ideas', 'focus', 'given', 'found',
    'goes', 'call', 'side', 'place', 'guy', 'stuff',
}

# ── MAIN ────────────────────────────────────────────────────────────────
def analyze():
    with open(CSV_PATH, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    print(f"Total responses: {len(rows)}")
    print()

    # Collect all open-ended text
    all_text = []
    for r in rows:
        for col in TEXT_COLS:
            val = r.get(col, '').strip()
            if val.lower() not in SKIP_VALUES:
                all_text.append(val)

    full_text = " ".join(all_text).lower()
    words = re.findall(r'\b[a-z]+\b', full_text)

    # Word frequency
    filtered = [w for w in words if w not in STOP_WORDS and len(w) > 2]
    word_counts = Counter(filtered)

    print("=" * 60)
    print("TOP 10 MOST USED WORDS (excluding filler + 'the founder'):")
    print("=" * 60)
    for i, (word, count) in enumerate(word_counts.most_common(10), 1):
        print(f"  {i}. {word} ({count})")

    # Print all responses for manual challenge/goal extraction
    print("\n\n" + "=" * 60)
    print("ALL RESPONSES (for challenge/goal extraction):")
    print("=" * 60)
    for r in rows:
        fn = r.get('First Name', r.get('Name', 'Unknown'))
        for col in TEXT_COLS:
            val = r.get(col, '').strip()
            if val.lower() not in SKIP_VALUES:
                print(f"\n[{fn}] ({col[:40]}...)")
                print(f"  {val[:500]}")

if __name__ == "__main__":
    analyze()
