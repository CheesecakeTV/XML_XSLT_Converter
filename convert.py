from lxml.etree import XML, XSLT, parse
from pathlib import Path
from io import StringIO

def xml_to_html(
        xml_text: str,
        xslt_text: str,
) -> bytes:
    transform = XSLT(XML(xslt_text))
    data = parse(StringIO(xml_text))
    return transform(data)

def xml_file_to_html_file(
        xml_path: Path,
        xslt_path: Path,
        html_path: Path,
) -> bytes:
    result = xml_to_html(xml_text=xml_path.read_text(), xslt_text=xslt_path.read_text())
    html_path.write_bytes(result)
    return result

# html_out = Path("test.html")
# doc_xml = Path("1.xml")
# doc_xslt = Path("NaviTEK-II_Report.xslt")
#
# xml_file_to_html_file(doc_xml, doc_xslt, html_out)

