import json
import os

os.makedirs("assets", exist_ok=True)

with open("scripts/icons.json", "r", encoding="utf-8") as f:
    data = json.load(f)

categories = data["categories"]
row_height = 54
header_height = 60
padding = 24
width = 860
height = header_height + len(categories) * row_height + padding

rows_svg = []
for idx, cat in enumerate(categories):
    y = header_height + idx * row_height
    rows_svg.append(
        f'<line x1="24" y1="{y}" x2="{width - 24}" y2="{y}" stroke="#172554" stroke-width="1"/>'
    )
    rows_svg.append(
        f'<text x="32" y="{y + 33}" fill="#64748B" font-family="JetBrains Mono, monospace" '
        f'font-size="11" font-weight="600" letter-spacing="1">{cat["name"]}</text>'
    )
    x_cursor = 230
    for item in cat["items"]:
        label = item["label"]
        color = item["color"]
        pill_w = max(84, len(label) * 9 + 34)
        rows_svg.append(f'''
        <g transform="translate({x_cursor}, {y + 13})">
          <rect width="{pill_w}" height="28" rx="6" fill="#0F172A" stroke="#1E293B" stroke-width="1"/>
          <circle cx="14" cy="14" r="5" fill="{color}"/>
          <text x="26" y="18" fill="#E2E8F0" font-family="Inter, sans-serif" font-size="12" font-weight="600">{label}</text>
        </g>
        ''')
        x_cursor += pill_w + 12

svg = f'''<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="{width}" height="{height}" rx="12" fill="#080E1E" stroke="#172554" stroke-width="1.5"/>
  <text x="32" y="38" fill="#F8FAFC" font-family="Inter, sans-serif" font-size="15" font-weight="800" letter-spacing="1.5">STACK</text>
  <line x1="95" y1="33" x2="145" y2="33" stroke="#247BFF" stroke-width="2.5" stroke-linecap="round"/>
  {"".join(rows_svg)}
</svg>'''

with open("assets/stack.svg", "w", encoding="utf-8") as f:
    f.write(svg)

print("Generated assets/stack.svg")
