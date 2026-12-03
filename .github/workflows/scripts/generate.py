import base64
import os
import requests

os.makedirs("assets", exist_ok=True)

USERNAME = os.getenv("GITHUB_USER", "NayanPimpale")
TOKEN = os.getenv("GITHUB_TOKEN", "")
HEADERS = {"Authorization": f"token {TOKEN}"} if TOKEN else {}


def fetch_github_data(user):
    u_resp = requests.get(f"https://api.github.com/users/{user}", headers=HEADERS, timeout=15)
    u_data = u_resp.json() if u_resp.status_code == 200 else {}

    r_resp = requests.get(
        f"https://api.github.com/users/{user}/repos?per_page=100&type=owner",
        headers=HEADERS,
        timeout=15,
    )
    repos = r_resp.json() if r_resp.status_code == 200 and isinstance(r_resp.json(), list) else []
    total_stars = sum(r.get("stargazers_count", 0) for r in repos)

    return {
        "followers": u_data.get("followers", 0),
        "following": u_data.get("following", 0),
        "public_repos": u_data.get("public_repos", len(repos)),
        "stars": total_stars,
    }


def get_avatar_data_uri():
    for path in ["assets/avatar.png", "assets/avatar.jpg", "assets/avatar.jpeg"]:
        if os.path.exists(path):
            ext = path.split(".")[-1]
            mime = "image/png" if ext == "png" else "image/jpeg"
            with open(path, "rb") as img:
                b64 = base64.b64encode(img.read()).decode("utf-8")
            return f"data:{mime};base64,{b64}"
    return None


def make_section_header(filename, num, title):
    svg = f'''<svg width="860" height="44" viewBox="0 0 860 44" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="860" height="44" rx="8" fill="#080E1E" stroke="#172554" stroke-width="1.2"/>
  <rect x="0" y="0" width="5" height="44" rx="2" fill="#247BFF"/>
  <text x="20" y="27" fill="#247BFF" font-family="JetBrains Mono, monospace" font-size="13" font-weight="700">// {num}</text>
  <text x="72" y="27" fill="#F8FAFC" font-family="Inter, sans-serif" font-size="15" font-weight="800" letter-spacing="1.5">{title}</text>
</svg>'''
    with open(f"assets/{filename}", "w", encoding="utf-8") as f:
        f.write(svg)


def make_hero():
    avatar_uri = get_avatar_data_uri()
    if avatar_uri:
        left_visual = f'''
        <defs>
          <clipPath id="avatarClip">
            <rect x="28" y="22" width="186" height="186" rx="16"/>
          </clipPath>
        </defs>
        <circle cx="121" cy="115" r="98" fill="#247BFF" opacity="0.22"/>
        <image href="{avatar_uri}" x="28" y="22" width="186" height="186" preserveAspectRatio="xMidYMid slice" clip-path="url(#avatarClip)"/>
        <rect x="28" y="22" width="186" height="186" rx="16" stroke="#247BFF" stroke-width="2" fill="none"/>
        '''
    else:
        left_visual = '''
        <circle cx="121" cy="115" r="82" fill="#0F172A" stroke="#247BFF" stroke-width="2.5"/>
        <circle cx="121" cy="115" r="96" stroke="#38BDF8" stroke-width="1" stroke-dasharray="6 6" opacity="0.5"/>
        <text x="121" y="128" text-anchor="middle" fill="#38BDF8" font-family="Inter, sans-serif" font-size="44" font-weight="800">NP</text>
        '''

    svg = f'''<svg width="860" height="230" viewBox="0 0 860 230" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="heroBg" x1="0" y1="0" x2="860" y2="230" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#050A18"/>
      <stop offset="55%" stop-color="#0A1633"/>
      <stop offset="100%" stop-color="#0D2554"/>
    </linearGradient>
  </defs>
  <rect width="860" height="230" rx="14" fill="url(#heroBg)" stroke="#172554" stroke-width="1.5"/>
  {left_visual}
  <text x="250" y="54" fill="#38BDF8" font-family="JetBrains Mono, monospace" font-size="13">&gt; Hello, world. I am</text>
  <text x="250" y="98" fill="#FFFFFF" font-family="Inter, sans-serif" font-size="42" font-weight="800" letter-spacing="1">NAYAN <tspan fill="#247BFF">PIMPALE</tspan></text>
  <text x="250" y="126" fill="#CBD5E1" font-family="JetBrains Mono, monospace" font-size="15">Aspiring DevOps &amp; Cloud Engineer</text>

  <g transform="translate(250, 140)">
    <rect width="68" height="22" rx="4" fill="#0F172A" stroke="#1E3A8A"/>
    <text x="34" y="15" text-anchor="middle" fill="#60A5FA" font-family="JetBrains Mono, monospace" font-size="10">DEVOPS</text>
    <rect x="76" width="64" height="22" rx="4" fill="#0F172A" stroke="#1E3A8A"/>
    <text x="108" y="15" text-anchor="middle" fill="#60A5FA" font-family="JetBrains Mono, monospace" font-size="10">CLOUD</text>
    <rect x="148" width="96" height="22" rx="4" fill="#0F172A" stroke="#1E3A8A"/>
    <text x="196" y="15" text-anchor="middle" fill="#60A5FA" font-family="JetBrains Mono, monospace" font-size="10">AUTOMATION</text>
  </g>

  <text x="250" y="188" fill="#94A3B8" font-family="Inter, sans-serif" font-size="13">Building cloud infrastructure &amp; automating CI/CD workflows.</text>
  <text x="250" y="210" fill="#64748B" font-family="JetBrains Mono, monospace" font-size="11">📍 Wardha, Maharashtra, India  |  B.Tech Computer Engineering</text>
</svg>'''
    with open("assets/hero.svg", "w", encoding="utf-8") as f:
        f.write(svg)


def make_about():
    svg = '''<svg width="860" height="215" viewBox="0 0 860 215" fill="none" xmlns="http://www.w3.org/2000/svg">
  <!-- Left Terminal Card -->
  <rect x="0" y="0" width="540" height="215" rx="12" fill="#080E1E" stroke="#172554" stroke-width="1.5"/>
  <circle cx="22" cy="20" r="5" fill="#EF4444"/>
  <circle cx="38" cy="20" r="5" fill="#F59E0B"/>
  <circle cx="54" cy="20" r="5" fill="#10B981"/>
  <text x="480" y="24" fill="#475569" font-family="JetBrains Mono, monospace" font-size="11">nayan@devops</text>
  <line x1="0" y1="36" x2="540" y2="36" stroke="#172554" stroke-width="1"/>

  <text x="22" y="62" fill="#38BDF8" font-family="JetBrains Mono, monospace" font-size="12">$ whoami</text>
  <text x="22" y="80" fill="#E2E8F0" font-family="JetBrains Mono, monospace" font-size="12">Nayan Pimpale · Aspiring DevOps &amp; Cloud Engineer</text>

  <text x="22" y="108" fill="#38BDF8" font-family="JetBrains Mono, monospace" font-size="12">$ cat focus.txt</text>
  <text x="22" y="126" fill="#E2E8F0" font-family="JetBrains Mono, monospace" font-size="12">AWS · EC2 · Linux · Ubuntu · Git · GitHub</text>
  <text x="22" y="144" fill="#E2E8F0" font-family="JetBrains Mono, monospace" font-size="12">Jenkins · Maven · Docker · Java · Python · MySQL</text>

  <text x="22" y="172" fill="#38BDF8" font-family="JetBrains Mono, monospace" font-size="12">$ echo $LOCATION</text>
  <text x="22" y="190" fill="#94A3B8" font-family="JetBrains Mono, monospace" font-size="12">Wardha, Maharashtra, India · Fresher (B.Tech CSE)</text>

  <!-- Right Card: Beyond the Terminal -->
  <rect x="556" y="0" width="304" height="215" rx="12" fill="#080E1E" stroke="#172554" stroke-width="1.5"/>
  <text x="578" y="30" fill="#F8FAFC" font-family="Inter, sans-serif" font-size="13" font-weight="800" letter-spacing="1">BEYOND THE TERMINAL</text>
  <line x1="578" y1="42" x2="838" y2="42" stroke="#172554" stroke-width="1"/>

  <text x="578" y="74" fill="#38BDF8" font-family="Inter, sans-serif" font-size="13" font-weight="700">☁️  Cloud Labs</text>
  <text x="602" y="92" fill="#94A3B8" font-family="Inter, sans-serif" font-size="11">AWS EC2 provisioning &amp; SSH</text>

  <text x="578" y="124" fill="#38BDF8" font-family="Inter, sans-serif" font-size="13" font-weight="700">⚙️  CI/CD Pipelines</text>
  <text x="602" y="142" fill="#94A3B8" font-family="Inter, sans-serif" font-size="11">Jenkins &amp; Maven build automation</text>

  <text x="578" y="174" fill="#38BDF8" font-family="Inter, sans-serif" font-size="13" font-weight="700">🐧  Linux Administration</text>
  <text x="602" y="192" fill="#94A3B8" font-family="Inter, sans-serif" font-size="11">Ubuntu servers &amp; shell workflows</text>
</svg>'''
    with open("assets/about.svg", "w", encoding="utf-8") as f:
        f.write(svg)


def make_stats(stats):
    cards = [
        ("FOLLOWERS", stats["followers"]),
        ("FOLLOWING", stats["following"]),
        ("REPOSITORIES", stats["public_repos"]),
        ("TOTAL STARS", stats["stars"]),
    ]
    boxes = []
    for i, (label, val) in enumerate(cards):
        x = 20 + i * 208
        boxes.append(f'''
        <rect x="{x}" y="20" width="196" height="86" rx="10" fill="#0B132B" stroke="#1E3A8A" stroke-width="1.2"/>
        <text x="{x + 18}" y="58" fill="#247BFF" font-family="Inter, sans-serif" font-size="28" font-weight="800">{val}</text>
        <text x="{x + 18}" y="82" fill="#94A3B8" font-family="JetBrains Mono, monospace" font-size="11" font-weight="600">{label}</text>
        ''')

    svg = f'''<svg width="860" height="126" viewBox="0 0 860 126" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="860" height="126" rx="12" fill="#080E1E" stroke="#172554" stroke-width="1.5"/>
  {"".join(boxes)}
</svg>'''
    with open("assets/stats.svg", "w", encoding="utf-8") as f:
        f.write(svg)


def make_trophies(stats):
    items = [
        ("REPOS", f'{stats["public_repos"]}', "Builder"),
        ("STARS", f'{stats["stars"]}', "Explorer"),
        ("FOLLOWERS", f'{stats["followers"]}', "Network"),
        ("CLOUD", "AWS", "Practitioner"),
        ("CI/CD", "Jenkins", "Automator"),
        ("LINUX", "Ubuntu", "Admin"),
    ]
    cards = []
    for i, (title, val, rank) in enumerate(items):
        x = 18 + i * 139
        cards.append(f'''
        <rect x="{x}" y="20" width="129" height="106" rx="10" fill="#0B132B" stroke="#1E3A8A" stroke-width="1.2"/>
        <text x="{x + 64}" y="44" text-anchor="middle" fill="#64748B" font-family="JetBrains Mono, monospace" font-size="10" font-weight="700">{title}</text>
        <text x="{x + 64}" y="76" text-anchor="middle" fill="#38BDF8" font-family="Inter, sans-serif" font-size="20" font-weight="800">{val}</text>
        <rect x="{x + 22}" y="92" width="85" height="20" rx="4" fill="#172554"/>
        <text x="{x + 64}" y="105" text-anchor="middle" fill="#93C5FD" font-family="JetBrains Mono, monospace" font-size="10">{rank}</text>
        ''')

    svg = f'''<svg width="860" height="146" viewBox="0 0 860 146" fill="none" xmlns="http://www.w3.org/2000/svg">
  <rect width="860" height="146" rx="12" fill="#080E1E" stroke="#172554" stroke-width="1.5"/>
  {"".join(cards)}
</svg>'''
    with open("assets/trophies.svg", "w", encoding="utf-8") as f:
        f.write(svg)


if __name__ == "__main__":
    gh_stats = fetch_github_data(USERNAME)
    make_hero()
    make_about()
    make_stats(gh_stats)
    make_trophies(gh_stats)
    make_section_header("h-about.svg", "01", "ABOUT ME")
    make_section_header("h-stack.svg", "02", "TECH STACK")
    make_section_header("h-github.svg", "03", "GITHUB ANALYTICS")
    make_section_header("h-trophies.svg", "04", "TROPHIES & ACHIEVEMENTS")
    make_section_header("h-projects.svg", "05", "FEATURED PROJECTS")
    make_section_header("h-connect.svg", "06", "LET'S CONNECT")
    print("Generated all profile SVGs successfully.")
