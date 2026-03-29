
import json
import re

json_path = "/Users/zhangyunjie/Desktop/博1 26 Spring/EASTD143B/Project_YJ/shajing_events.json"
html_path = "/Users/zhangyunjie/Desktop/博1 26 Spring/EASTD143B/Project_YJ/shajing_lanes_timeline.html"

with open(json_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()

# Replace the block from 'var shajing_data = [' to the next '];' or line before 'const cats ='
data_str = json.dumps(data, ensure_ascii=False, indent=2)
replacement = f"var shajing_data = {data_str};"

# Find current block
# Look for var shajing_data = [ ... ]; before const cats =
new_html = re.sub(r'var\s+shajing_data\s*=\s*\[.*?\n\s*\];', replacement, html, flags=re.DOTALL)

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(new_html)

print("Injected Final Data via Regex Replacement.")
