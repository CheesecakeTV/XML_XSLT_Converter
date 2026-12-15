import logging
from pathlib import Path

import SwiftGUI as sg

import convert
import outputDirectory

_DONE_COLOR = "green"
_ERROR_COLOR = "red"

_FILEBROWSE_DONE = lambda val, elem, w: (   # This has gotten out of hand and should be an actual function
    elem.update(background_color=_DONE_COLOR),
    w["Convert"].update_to_default_value("background_color")
) if val else (
    elem.update_to_default_value("background_color")
)

# Check of the (single value) file exists, if one is selected
_TEST_IF_FILE_EXISTS = lambda val, elem: (
    elem.update(background_color=_ERROR_COLOR)
) if val and not Path(val).exists() else (
    None
)

class Main(sg.BasePopupNonblocking):

    def __init__(
            self,
            save_file: sg.Files.DictFileJSON,
    ):
        self.save_file = save_file

        layout = [
            [
                sg.T("1.  "),
                xml_elem := sg.FileBrowseButton(
                    "Choose xml-file(s) to convert",
                    file_browse_type="open_multiple",
                    file_browse_filetypes=(("XML", "*.xml"),),
                    expand=True,
                    key="xml",
                    key_function=(
                        _FILEBROWSE_DONE,
                        self.update_information,
                    ),
                )
            ],[
                sg.T("2.  "),
                xslt_elem := sg.FileBrowseButton(
                    "Choose a .xslt-template",
                    file_browse_type="open_single",
                    file_browse_filetypes=(("Template", "*.xslt"),),
                    expand=True,
                    key="xslt",
                    key_function=(
                        _FILEBROWSE_DONE,
                        _TEST_IF_FILE_EXISTS,
                        self.update_information,
                    ),
                ),
            ],[
                sg.T("3.  "),
                sg.Button(
                    "Convert",
                    expand=True,
                    key="Convert",
                    key_function=lambda elem: elem.update(background_color = _DONE_COLOR) if self.convert() else elem.update(background_color = _ERROR_COLOR),
                )
            ],[
                sg.T("4.  "),
                sg.T("Move the files to a different directory, this one will be deleted.", expand=True, padding=(0, 5)),
            ], [
                sg.Spacer(height=5),
            ], [
                sg.HSep(),
            ], [
                sg.Spacer(height=5),
            ], [
                information := sg.T(
                    expand=True
                ),
            ]
        ]

        super().__init__(layout, title="XML to HTML", grab_anywhere=True)
        self.xml_elem = xml_elem
        self.xslt_elem = xslt_elem
        self.information_elem = information

        xslt_file = save_file.get("xslt")
        self.xslt_elem.value = xslt_file
        self.xslt_elem.throw_event()

        self.w.bind_event(sg.Event.Control_Q, key_function=self.w.close)

        #self.update_information()

    def convert(self) -> bool:
        if not self.xml_elem.value:
            return False

        if not self.xslt_elem.value:
            return False

        try:
            folder = outputDirectory.create_tempdir()

            for file in self.xml_elem.value:
                file = Path(file)
                convert.xml_file_to_html_file(
                    xml_path= file,
                    xslt_path= Path(self.xslt_elem.value),
                    html_path= folder / (file.stem + ".html")
                )

            outputDirectory.open_folder(folder)
        except Exception as ex:
            logging.error(f"Conversion failed: {ex.__class__.__name__}\n{ex}")
            return False

        self.save_file["xslt"] = self.xslt_elem.value

        return True

    def update_information(self):
        if self.xml_elem.value is None:
            self.xml_elem.value = tuple()

        self.information_elem.value = (f"XSLT-File:\n"
                                       f"\t{self.xslt_elem.value}\n"
                                       f"\n"
                                       f"XML-Files:\n\t") + "\n\t".join(self.xml_elem.value)

def main():
    sg.Files.set_root("XML_XSLT_Converter")
    save_file = sg.Files.DictFileJSON(sg.Files.root_path("Values.json"))

    sg.Themes.FourColors.SlateBlue()
    Main(save_file).w.loop()

if __name__ == '__main__':
    main()


