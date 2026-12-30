import re, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
CH={"BBCNews.uk@Europe","CNN.us@SD","CNNHeadlines.us@SD","BloombergTV.us@US","BloombergTV.us@Plus","AlJazeera.qa@English","CNAInternational.sg@SD","France24.fr@English","FoxNewsChannel.us@SD","SkyNews.ie@SD","YahooFinance.us@SD","CBSNews247.us@SD","NBCNewsNOW.us@SD","ABCNewsLive.us@SD","ReutersTV.us@SD","CNBCEurope.uk@SD","NHKWorldJapan.jp@SD","CCTV13.cn@SD"}
xml=urllib.request.urlopen("https://broadcastatlas.com/guide.xml",timeout=60).read().decode()
tz=ZoneInfo("Asia/Yangon")
def conv(s):
    return datetime.strptime(s,"%Y%m%d%H%M%S %z").astimezone(tz).strftime("%Y%m%d%H%M%S %z")
chans=[m.group(0) for m in re.finditer(r'<channel id="([^"]+)"[\s\S]*?</channel>',xml) if m.group(1) in CH]
progs=[]
for m in re.finditer(r'<programme start="([^"]+)" stop="([^"]+)" channel="([^"]+)"[^>]*>[\s\S]*?</programme>',xml):
    if m.group(3) not in CH: continue
    progs.append(m.group(0).replace(f'start="{m.group(1)}"',f'start="{conv(m.group(1))}"').replace(f'stop="{m.group(2)}"',f'stop="{conv(m.group(2))}"'))
assert chans and progs
out='<?xml version="1.0" encoding="UTF-8"?>\n<tv generator-info-name="iptv-epg">\n'+'\n'.join(chans)+'\n'+'\n'.join(progs)+'\n</tv>\n'
open("epg.xml","w").write(out)
print(len(chans),len(progs))
