import sys
import traceback

sys.excepthook = traceback.print_exception

## Easy Copy pyuic6 -x gui.ui -o gui.py
##pyuic6 -x MuskinUI1.ui -o gui.py
from PyQt6.QtWidgets import *
from GuiFolder.guilogic import Gui

def main() -> None:
    """Main function, starts the app"""
    ##Question for Tech QApplication([])
    app = QApplication([])

    window = Gui()
    window.show()
    app.exec()

if __name__ == '__main__':
    main()