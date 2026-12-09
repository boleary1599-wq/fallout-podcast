import pathlib, re, xml.etree.ElementTree as ET
from urllib.parse import urlsplit, unquote
root=pathlib.Path.cwd()
base="https://boleary1599-wq.github.io/fallout-podcast/"
urls=[x.text for x in ET.parse("sitemap.xml").getroot().iter() if x.tag.split("}")[-1]=="loc"]
assert len(urls)==len(set(urls))
pending=[]
for url in urls:
    assert url.startswith(base), url
    rel=unquote(url[len(base):])
    assert not urlsplit(rel).query and not urlsplit(rel).fragment
    p=root/(rel+"index.html" if not rel or rel.endswith("/") else rel)
    assert p.resolve().is_relative_to(root) and p.is_file(), str(p)
    raw=p.read_bytes()
    tags=re.findall(rb'<link\b[^>]*\brel\s*=\s*["\']canonical["\'][^>]*>',raw,re.I)
    expected=url.encode()
    if tags:
        assert len(tags)==1 and re.search(rb'\bhref\s*=\s*["\']'+re.escape(expected)+rb'["\']',tags[0]), str(p)
        continue
    tag=b'<link rel="canonical" href="'+expected+b'"/>\n'
    new,count=re.subn(rb'</head\s*>',lambda m:tag+m.group(),raw,flags=re.I)
    assert count==1,str(p)
    pending.append((p,raw,new))
for p,raw,new in pending:
    p.write_bytes(new)
    assert p.read_bytes()==new
print(f"Verified {len(urls)} sitemap URLs; changed {len(pending)}")
