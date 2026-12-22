from PIL import Image, ImageDraw, ImageFont
import datetime, json, os, urllib.request
from itertools import groupby

def update():
    query = """{ user(login:"saipran23") { contributionsCollection {
        contributionCalendar { totalContributions weeks {
          contributionDays { date contributionLevel }
        } }
    } } }"""
    request = urllib.request.Request("https://api.github.com/graphql",
        data=json.dumps({"query":query}).encode(),
        headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Content-Type":"application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        calendar = json.load(response)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    levels = ["NONE","FIRST_QUARTILE","SECOND_QUARTILE","THIRD_QUARTILE","FOURTH_QUARTILE"]
    days = [day for week in calendar["weeks"] for day in week["contributionDays"]]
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
    frames[-1].save("assets/activity.gif",save_all=True,append_images=frames[:-1],loop=0,duration=[2500]+[120]*(len(frames)-1))

if __name__=="__main__":
    update()
