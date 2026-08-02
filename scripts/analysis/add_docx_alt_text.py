#!/usr/bin/env python3
from __future__ import annotations
import argparse, shutil, tempfile, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

WP='{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}'

def patch(path: Path, alts: list[str]) -> int:
    with zipfile.ZipFile(path,'r') as zin:
        xml=zin.read('word/document.xml')
        root=ET.fromstring(xml)
        nodes=root.findall('.//' + WP + 'docPr')
        if len(nodes) != len(alts):
            raise RuntimeError(f'{path.name}: found {len(nodes)} images, expected {len(alts)}')
        for node,alt in zip(nodes,alts):
            node.set('descr',alt)
            node.set('title',alt.split('.')[0][:120])
        updated=ET.tostring(root,encoding='utf-8',xml_declaration=True)
        fd,tmp=tempfile.mkstemp(suffix='.docx',dir=str(path.parent)); Path(tmp).unlink(missing_ok=True)
        tmp_path=Path(tmp)
        with zipfile.ZipFile(tmp_path,'w',zipfile.ZIP_DEFLATED) as zout:
            for info in zin.infolist():
                data=updated if info.filename=='word/document.xml' else zin.read(info.filename)
                zout.writestr(info,data)
    shutil.move(tmp_path,path)
    return len(nodes)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('docx',type=Path); ap.add_argument('--alts-file',type=Path,required=True)
    a=ap.parse_args(); alts=[x.strip() for x in a.alts_file.read_text(encoding='utf-8').splitlines() if x.strip()]
    print(f'ALT_TEXT_PATCHED={patch(a.docx,alts)} file={a.docx}')
if __name__=='__main__': main()
