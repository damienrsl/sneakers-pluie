import sys,json,urllib.parse,urllib.request,os,re,html,time
UA={"User-Agent":"damien-artefact/1.0 (sneakers-pluie; github damienrsl)"}
def api(params):
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(params)
    return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30))
def info(title):
    d=api({"action":"query","format":"json","titles":"File:"+title,"prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":1000})
    p=list(d["query"]["pages"].values())[0]
    if "imageinfo" not in p:
        d=api({"action":"query","format":"json","generator":"search","gsrnamespace":6,"gsrsearch":'"'+title+'"',"gsrlimit":1,"prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":1000})
        pages=d.get("query",{}).get("pages",{})
        if not pages: return None
        p=list(pages.values())[0]
    i=p["imageinfo"][0]; m=i.get("extmetadata",{})
    lic=m.get("LicenseShortName",{}).get("value","?"); art=re.sub("<[^>]+>","",html.unescape(m.get("Artist",{}).get("value","?"))).strip()[:50]
    return i["thumburl"],lic,art,p["title"]
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
for a in sys.argv[2:]:
    title,name=a.split("=",1)
    r=info(title)
    if not r: print("ABSENT",title); continue
    url,lic,art,full=r
    data=urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=60).read()
    p=os.path.join(out,name); open(p,"wb").write(data)
    print(name,"|",len(data)//1024,"Ko |",lic,"|",art,"|",full); time.sleep(2)
