from pathlib import Path
from typing import Hashable

import SwiftGUI as sg

import convert
import outputDirectory


class Main(sg.BasePopupNonblocking):

    def __init__(self):

        layout = [
            [
                sg.T("1.  "),
                xml_elem := sg.FileBrowseButton(
                    "Choose xml-file(s) to convert",
                    file_browse_type="open_multiple",
                    file_browse_filetypes=(("XML", "*.xml"),),
                    expand=True,
                    key="xml",
                )
            ],[
                sg.T("2.  "),
                xslt_elem := sg.FileBrowseButton(
                    "Choose a .xslt-template",
                    file_browse_type="open_single",
                    file_browse_filetypes=(("Template", "*.xslt"),),
                    expand=True,
                    key="xslt"
                ),
            ],[
                sg.T("3.  "),
                sg.Button(
                    "Convert",
                    expand=True,
                    key="Convert",
                )
            ],[
                sg.T("4.  "),
                sg.T("Move the files to a different directory,\nthis one will be deleted.", justify="center"),
            ], [
                sg.HSep(),
            ]
        ]

        super().__init__(layout, title="XML converter")
        self.xml_elem = xml_elem
        self.xslt_elem = xslt_elem

    def _event_loop(self, e: Hashable, v: sg.ValueDict):
        #print(e, v)
        ...

    def convert(self) -> bool:
        if not self.xml_elem.value:
            return False

        if not self.xslt_elem.value:
            return False

        folder = outputDirectory.create_tempdir()

        for file in self.xml_elem.value:
            file: Path
            convert.xml_file_to_html_file(
                xml_path=file,
                xslt_path=self.xslt_elem.value,
                html_path= folder / (file.name + ".html")
            )

        return True


if __name__ == '__main__':
    sg.Themes.FourColors.SlateBlue()
    Main().w.loop()


