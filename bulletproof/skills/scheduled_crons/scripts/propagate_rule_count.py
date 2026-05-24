"""
Propagate rule count to all downstream references.

Run after adding/removing a rule from company/SKILL.md.
Scans all cron task.json, LEARNINGS.md, and skill files
for stale rule count references and updates them.

Usage: uv run python skills/scheduled_crons/scripts/propagate_rule_count.py
"""
import re
import glob

def get_current_rule_count():
    """Read company/SKILL.md and find the highest rule number."""
    with open("/work/company/SKILL.md") as f:
        content = f.read()
    numbers = re.findall(r'^(\d+)\.\s+\*\*', content, re.MULTILINE)
    if numbers:
        return max(int(n) for n in numbers)
    return 0

def update_files():
    current = get_current_rule_count()
    print(f"Current highest rule: {current}")
    
    pattern = re.compile(r'rules 0-\d+')
    replacement = f'rules 0-{current}'
    
    desc_pattern = re.compile(r'Rules 0-\d+')
    desc_replacement = f'Rules 0-{current}'
    
    files_to_scan = []
    files_to_scan.extend(glob.glob("/work/crons/**/task.json", recursive=True))
    files_to_scan.extend(glob.glob("/work/crons/**/LEARNINGS.md", recursive=True))
    files_to_scan.extend(glob.glob("[skill-reference] recursive=True))
    files_to_scan.append("/work/company/SKILL.md")
    
    updated = 0
    for fp in files_to_scan:
        try:
            with open(fp) as f:
                content = f.read()
            
            new_content = pattern.sub(replacement, content)
            new_content = desc_pattern.sub(desc_replacement, new_content)
            
            if new_content != content:
                with open(fp, "w") as f:
                    f.write(new_content)
                print(f"  Updated: {fp.replace('/work/', '')}")
                updated += 1
        except Exception as e:
            print(f"  Error on {fp}: {e}")
    
    print(f"\nDone. {updated} files updated to rules 0-{current}")

if __name__ == "__main__":
    update_files()
