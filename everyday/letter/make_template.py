"""Builds letterhead.docx: Pandoc's reference document with a letterhead.

Page 1: the letterhead picture in the header, the contact line in the footer.
Later pages: the name and page number in a small header, nothing below.
(Word's "Different First Page", w:titlePg.)
"""
import re
import subprocess
import sys
import zipfile
from pathlib import Path

here = Path(sys.argv[1])
W = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"'

# Pandoc's reference document, and a picture as Pandoc's Word writer draws it.
subprocess.run(['pandoc', '-o', str(here / 'pandoc-reference.docx'), '--print-default-data-file', 'reference.docx'], check=True)
(here / 'pic.md').write_text('![](letterhead.png){width=6.5in height=1in}\n', encoding='utf-8')
subprocess.run(['pandoc', 'pic.md', '-o', 'pic.docx'], check=True, cwd=here)
with zipfile.ZipFile(here / 'pic.docx') as pic:
    xml = pic.read('word/document.xml').decode('utf-8')
drawing = re.search(r'<w:drawing>.*?</w:drawing>', xml, re.S).group(0)
drawing = re.sub(r'r:embed="[^"]+"', 'r:embed="rIdLetterhead"', drawing)

def para(runs, align='left', size=None, colour='5A5A5A'):
    rpr = f'<w:rPr><w:color w:val="{colour}"/>' + (f'<w:sz w:val="{size}"/>' if size else '') + '</w:rPr>'
    body = ''.join(r if r.startswith('<w:') else f'<w:r>{rpr}<w:t xml:space="preserve">{r}</w:t></w:r>' for r in runs)
    return f'<w:p><w:pPr><w:jc w:val="{align}"/><w:spacing w:after="0"/></w:pPr>{body}</w:p>'

page_field = ('<w:r><w:rPr><w:color w:val="5A5A5A"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
              '<w:r><w:rPr><w:color w:val="5A5A5A"/><w:sz w:val="16"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
              '<w:r><w:rPr><w:color w:val="5A5A5A"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r>'
              '<w:r><w:rPr><w:color w:val="5A5A5A"/><w:sz w:val="16"/></w:rPr><w:t>2</w:t></w:r>'
              '<w:r><w:rPr><w:color w:val="5A5A5A"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>')

parts = {
    'word/header1.xml': f'<w:hdr {W}><w:p><w:pPr><w:spacing w:after="0"/></w:pPr><w:r>{drawing}</w:r></w:p></w:hdr>',
    'word/header2.xml': f'<w:hdr {W}>' + para(['Harbor &amp; Pine Design Co. · page ', page_field], 'right', 16) + '</w:hdr>',
    'word/footer1.xml': f'<w:ftr {W}>' + para(['harborandpine.example · (207) 555-0100 · Printed on recycled paper'], 'center', 16, '1F5C4A') + '</w:ftr>',
    'word/footer2.xml': f'<w:ftr {W}><w:p/></w:ftr>',
    'word/_rels/header1.xml.rels': '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rIdLetterhead" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/letterhead.png"/></Relationships>',
}
sect = ('<w:sectPr>'
        '<w:headerReference w:type="first" r:id="rIdHdrFirst"/><w:headerReference w:type="default" r:id="rIdHdrDefault"/>'
        '<w:footerReference w:type="first" r:id="rIdFtrFirst"/><w:footerReference w:type="default" r:id="rIdFtrDefault"/>'
        '<w:pgSz w:w="12240" w:h="15840"/>'
        '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="576" w:footer="576" w:gutter="0"/>'
        '<w:titlePg/></w:sectPr>')
rels_add = ''.join(
    f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/{kind}" Target="{target}"/>'
    for rid, kind, target in [('rIdHdrFirst', 'header', 'header1.xml'), ('rIdHdrDefault', 'header', 'header2.xml'),
                              ('rIdFtrFirst', 'footer', 'footer1.xml'), ('rIdFtrDefault', 'footer', 'footer2.xml')])
types_add = (''.join(f'<Override PartName="/word/{n}.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.{k}+xml"/>'
                     for n, k in [('header1', 'header'), ('header2', 'header'), ('footer1', 'footer'), ('footer2', 'footer')]))

def letter_styles(xml):
    """Georgia text; green Arial headings; and no title block: Pandoc writes
    the document's title, author and date at the top, which a letter doesn't
    want, so those styles are hidden text (w:vanish)."""
    xml = re.sub(r'(<w:rPrDefault>\s*<w:rPr>\s*)<w:rFonts [^>]*/>', r'\1<w:rFonts w:ascii="Georgia" w:hAnsi="Georgia" w:eastAsiaTheme="minorEastAsia" w:cstheme="minorBidi" />', xml, count=1)
    xml = re.sub(r'(<w:rPrDefault>.*?)<w:sz w:val="24" />\s*<w:szCs w:val="24" />', r'\1<w:sz w:val="22" /><w:szCs w:val="22" />', xml, count=1, flags=re.S)

    def style(style_id, change):
        nonlocal xml
        pattern = re.compile(r'<w:style [^>]*w:styleId="' + style_id + r'"[^>]*>.*?</w:style>', re.S)
        match = pattern.search(xml)
        if match:
            xml = xml[:match.start()] + change(match.group(0)) + xml[match.end():]

    def hidden(block):
        return re.sub(r'<w:rPr>', '<w:rPr><w:vanish />', block, count=1) if '<w:rPr>' in block else block.replace('</w:style>', '<w:rPr><w:vanish /></w:rPr></w:style>')

    def heading(block):
        block = re.sub(r'<w:rFonts [^>]*/>', '<w:rFonts w:ascii="Arial" w:hAnsi="Arial" />', block)
        return re.sub(r'<w:color [^>]*/>', '<w:color w:val="1F5C4A" />', block)

    for style_id in ('Title', 'Subtitle'):
        style(style_id, hidden)
    for style_id in ('Heading1', 'Heading2', 'Heading3'):
        style(style_id, heading)
    return xml


with zipfile.ZipFile(here / 'pandoc-reference.docx') as src, zipfile.ZipFile(here / 'letterhead.docx', 'w', zipfile.ZIP_DEFLATED) as out:
    for item in src.infolist():
        data = src.read(item.filename)
        if item.filename == 'word/document.xml':
            text = data.decode('utf-8')
            body_start = text.index('<w:body>') + len('<w:body>')
            text = text[:body_start] + '<w:p><w:r><w:t>Letterhead template.</w:t></w:r></w:p>' + sect + '</w:body></w:document>'
            data = text.encode('utf-8')
        elif item.filename == 'word/styles.xml':
            data = letter_styles(data.decode('utf-8')).encode('utf-8')
        elif item.filename == 'word/_rels/document.xml.rels':
            data = data.decode('utf-8').replace('</Relationships>', rels_add + '</Relationships>').encode('utf-8')
        elif item.filename == '[Content_Types].xml':
            text = data.decode('utf-8')
            if 'Extension="png"' not in text:
                text = text.replace('<Override', '<Default Extension="png" ContentType="image/png"/><Override', 1)
            data = text.replace('</Types>', types_add + '</Types>').encode('utf-8')
        out.writestr(item, data)
    for name, xml in parts.items():
        out.writestr(name, xml)
    out.write(here / 'letterhead.png', 'word/media/letterhead.png')
print('letterhead.docx written')
