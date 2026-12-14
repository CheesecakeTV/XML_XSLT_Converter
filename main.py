from lxml.etree import XML, XSLT, parse
from pathlib import Path

html_out = Path("test.html")
doc_xml = Path("1.xml")
doc_xslt = Path("NaviTEK-II_Report.xslt")

transform = XSLT(XML(doc_xslt.read_text()))
data = parse(doc_xml.open("r"))
out = transform(data)

print(out)
html_out.write_bytes(out)

