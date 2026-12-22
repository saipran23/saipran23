from PIL import Image, ImageDraw, ImageFont
import datetime, json, os, urllib.request
from itertools import groupby

def summary(user, days):
    from collections import Counter
    from pathlib import Path
    from html import escape
    stats = user["contributionsCollection"]
    repos = user["repositories"]
    languages = Counter(r["primaryLanguage"]["name"] for r in repos["nodes"] if r["primaryLanguage"])
    active = [d["contributionLevel"]!="NONE" for d in days]
    if not active[-1]:
        active.pop()
    streak = 0
    for day in reversed(active):
        if not day: break
        streak += 1
    items = [(repos["totalCount"],"Public repos"),(stats["totalCommitContributions"],"Commits"),(stats["totalPullRequestContributions"],"Pull requests"),(streak,"Current streak (days)")]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 185" width="1040" height="185" font-family="Arial,sans-serif" fill="#163957"><rect width="1040" height="185" rx="18" fill="#e9f6fa"/>']
    for i,(value,label) in enumerate(items):
        x = 130+260*i
        svg.append(f'<g text-anchor="middle"><text x="{x}" y="54" font-size="37" font-weight="bold">{value}</text><text x="{x}" y="86" font-size="21">{label}</text></g>')
    svg.append('<path d="M30 109 H1010" stroke="#b9d9e7"/><text x="32" y="151" font-size="20">Primary languages by repo</text>')
    for i,(language,count) in enumerate(languages.most_common(4)):
        x = 310+i*181
        color = ["#327aa1","#188a86","#766ab0","#cb7242"][i]
        svg.append(f'<circle cx="{x}" cy="144" r="7" fill="{color}"/><text x="{x+15}" y="151" font-size="19">{escape(language)} · {count}</text>')
    Path("summary.svg").write_text("".join(svg)+"</svg>")

def refresh_readme(collection):
    from pathlib import Path
    import random, re
    rows = []
    for entry in collection["commitContributionsByRepository"]:
        repo = entry["repository"]
        name = repo["nameWithOwner"]
        if repo["isPrivate"] or name.lower() == "saipran23/saipran23":
            continue
        if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", name):
            continue
        nodes = entry["contributions"]["nodes"]
        if nodes:
            day = max(nodes, key=lambda item: item["occurredAt"])
            rows.append((day["occurredAt"][:10], name, day["commitCount"]))
    lines = []
    for date, name, count in sorted(rows, reverse=True)[:3]:
        lines.append(f"- {date} · [{name.split('/')[-1]}](https://github.com/{name}) · {count} commit{'s' if count != 1 else ''}")
    jokes = [
        "Why did the SQL query bring a friend? It wanted to join a table.",
        "I asked the API for a joke. It gave me 204 No Content.",
        "My code and I have trust issues. We both keep checking the logs.",
        "I told my database a secret. It committed it immediately.",
        "Why did the developer take a break? Too many nested loops.",
        "I named my branch final. Git now has three different endings.",
        "My cache remembers everything except what I asked for.",
        "I wrote a joke about recursion. To get it, read this joke again."
    ]
    path = Path("README.md")
    text = path.read_text()
    for key, content in [("recent", "\n".join(lines) or "[Public activity](https://github.com/saipran23)"),
                         ("joke", random.choice([j for j in jokes if j not in text]))]:
        before, tail = text.split(f"<!-- {key}:start -->", 1)
        _, after = tail.split(f"<!-- {key}:end -->", 1)
        text = before + f"<!-- {key}:start -->\n\n{content}\n\n<!-- {key}:end -->" + after
    path.write_text(text)

def update():
    query = """{ user(login:"saipran23") { repositories(first:100, privacy:PUBLIC, ownerAffiliations:[OWNER]) {totalCount nodes {primaryLanguage {name}}} contributionsCollection { totalCommitContributions totalPullRequestContributions
        commitContributionsByRepository(maxRepositories: 50) { repository { nameWithOwner isPrivate } contributions(first: 100) { nodes { occurredAt commitCount } } }
        contributionCalendar { totalContributions weeks {
          contributionDays { date contributionLevel }
        } }
    } } }"""
    request = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query":query}).encode(),
        headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Content-Type":"application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        user = json.load(response)["data"]["user"]
        calendar = user["contributionsCollection"]["contributionCalendar"]
    levels = ["NONE","FIRST_QUARTILE","SECOND_QUARTILE","THIRD_QUARTILE","FOURTH_QUARTILE"]
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
    refresh_readme(user["contributionsCollection"])
    summary(user, days)
    render([levels.index(day["contributionLevel"]) for day in days],calendar["totalContributions"],days[-1]["date"])

def render(data,total,end):
    last = datetime.date.fromisoformat(end)
    start = last-datetime.timedelta(days=len(data)-1)
    offset = (start.weekday()+1)%7
    streak = max([len(list(g)) for active,g in groupby(data,bool) if active] or [0])
    a = Image.new("RGB",(1080,278),"#eff7fd")
    draw = ImageDraw.Draw(a)
    def label(x,y,s,size,color="#163957"):
        draw.text((x,y),s,font=ImageFont.truetype("DejaVuSans.ttf",size),fill=color)
    for i,s in enumerate([f"{total:,} contributions",f"{sum(map(bool,data))} active days",f"{streak} days in a row"]):
        label(36+i*348,21,s,28)
    label(36,65,start.strftime("%d %b %Y")+"   –   "+last.strftime("%d %b %Y"),18,"#45647e")
    label(731,65,"Longest streak",18,"#45647e")
    def cell(d,i,col):
        x=36+19*((i+offset)//7)
        y=110+19*((i+offset)%7)
        d.rounded_rectangle((x,y,x+15,y+15),4,col)
        return x,y
    for i,v in enumerate(data):
        cell(draw,i,["#dce9f4","#99dfda","#47baba","#28849e","#305681"][v])
    path = list(range(0,len(data),7))
    path = [x+((3,3,2,2,3,4,4,3)[(x//7)%8]-offset)%7 for x in path if x+((3,3,2,2,3,4,4,3)[(x//7)%8]-offset)%7<len(data)]
    frames=[]
    for k in range(len(path)+9):
        b=a.copy()
        d=ImageDraw.Draw(b)
        for j in reversed(range(8)):
            if 0<=k-j<len(path):
                x,y=cell(d,path[k-j],["#293455","#394878","#4759a2","#5a69c2","#7280d4","#8896df","#a1aeea","#bdc9f3"][j])
                if j==0:
                    for dy in (3,10):
                        d.rectangle((x+10,y+dy,x+12,y+dy+2),"white")
        frames.append(b)
    frames[-1].save("activity.gif",save_all=True,append_images=frames[:-1],loop=0,duration=[2500]+[120]*(len(frames)-1))

if __name__=="__main__":
    update()
