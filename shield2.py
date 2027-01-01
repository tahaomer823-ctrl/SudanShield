from urllib.parse import unquote
import re
from datetime import datetime
print("=== درع الروابط ===")
print("افحص اي رابط قبل ما تفتحو")
while (url := input("الصق الرابط او الرسالة هنا (h للسجل، s للإحصائية، q للخروج): ")) != "q":
    if url=="h":
        print("".join(open("history.txt").readlines()[-10:]))
        continue
    if url=="s":
        lines=open("history.txt").readlines()
        print("فحصت",len(lines),"رابط")
        print("منها خطير",sum(1 for l in lines if int(l.split()[-1])>=50))
        continue
    msg=url
    url=next((w for w in url.split() if "http" in w or "www." in w),url)
    url = url.strip().lower()
    while unquote(url) != url:
        url = unquote(url)
    score = 0
    words = ["bankak", "free", "prize", "login", "verify", ".xyz", ".top","مجانا","اربح","جائزة","هدية","gift","bonus","claim"]

    for word in words:
        if word in msg:
            score = score + 25
            print("لقينا:",end=" ")
            print(word)
    if "@" in url:
        score = score + 50
        print("لقينا: حيلة @")
    if not url.strip().lower().startswith("https://"):
       score = score + 25
       print("لقينا: ما فيهو https")
    if re.search(r"[0-9]+[.][0-9]+[.][0-9]+[.][0-9]+", url):
        score = score + 50
        print("لقينا: رابط برقم IP")
    m = re.search(r"://([^/]+)", url)
    host = m.group(1) if m else ""
    trusted = ["facebook.com","google.com","youtube.com","whatsapp.com","instagram.com","paypal.com","microsoft.com","apple.com","amazon.com","bankofkhartoum.com","bok-sd.com","starlink.com"]
    if any(host == d or host.endswith("."+d) for d in trusted):
        score = max(0, score - 50)
        print("موقع موثوق:", host)
    norm = host.replace('rn','m').replace('vv','w').replace('q','g').translate(str.maketrans("01354","olesa"))
    brands = ["facebook","google","youtube","whatsapp","instagram","bankak","paypal","microsoft","apple","amazon","netflix","starlink"]
    if (norm != host and any(b in norm for b in brands)) or any(b in norm.replace('i','l') and b not in host for b in brands):
        score = score + 50
        print("لقينا: اسم مقلد", host)
    for b in brands:
        if b in host and host != b + ".com" and not host.endswith("." + b + ".com"):
            score = score + 50
            print("لقينا: اسم شركة في موقع مزيف", b)
            break
    if "xn--" in host:
        score = score + 50
        print("لقينا: hidden foreign letters (xn--)")
    if host.count(".") >= 4:
        score = score + 25
        print("لقينا: too many dots in domain")
    if url.lower().split("?")[0].endswith((".apk",".exe",".msi",".scr")):
        score = score + 50
        print("لقينا: direct app download")
    if host in ("bit.ly","tinyurl.com","t.co","rb.gy","cutt.ly","is.gd"):
        score = score + 25
        print("لقينا: رابط مختصر، وجهتو مخفية")
    if host.count("-") >= 3:
        score = score + 25
        print("لقينا: too many hyphens in domain")
    if ":" in host:
        score = score + 25
        print("لقينا: unusual port number")
    if sum(c.isdigit() for c in host) >= 4:
        score = score + 25
        print("لقينا: أرقام كتيرة في الاسم")
    if len(url) > 75:
        score = score + 25
        print("لقينا: very long link")
    if url.count("%") >= 3:
        score = score + 25
        print("لقينا: hidden encoded text")
    if url.lower().split(chr(63))[0].endswith((".zip",".rar",".exe",".scr",".bat",".msi",".jar",".iso")):
        score = score + 25
        print("لقينا: risky file download")
    if url.strip().lower().startswith(("javascript:","data:","file:","vbscript:")):
        score = score + 50
        print("لقينا: dangerous link type")
    score=min(score,100)
    open("history.txt","a").write(datetime.now().strftime("%Y-%m-%d %H:%M")+" | "+url+" | "+str(score)+chr(10))
    print("درجة الخطر:",end=" ")
    print(score)
    if score >= 50:
        print("النتيجة: خطير، ما تفتحو")
    elif score >= 25:
        print("النتيجة: خلي بالك، شكلو مشبوه")
    else:
        print("النتيجة: ما في علامات خطر واضحة")
