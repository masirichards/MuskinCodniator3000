## Easy Copy pyuic6 -x MuskinUI1.ui -o gui.py
from itertools import count
from math import fabs

from PyQt6.QtWidgets import QWidget, QMessageBox
from GuiFolder.gui import Ui_Form
from PyQt6.QtGui import QPixmap

from Ciphers import CountCipher
from Ciphers import SkipCipher
from Ciphers import NCipher

from ValidateInput import Validation

from UserHistory import UserHistory

class Gui(QWidget, Ui_Form):


    def __init__(self) -> None:
        """Sets buttons to functions, alos hides some items"""
        super().__init__()
        self.setupUi(self)

        self.validation = Validation()
        self.UserHistory = UserHistory()

        ## Image
        self.TitleImage.setPixmap(QPixmap("GuiFolder/images/MainMenu.png"))

        ## Main Menu Buttons
        self.EncodeButton.clicked.connect(self.encodeTab)
        self.MenuDecodeButton.clicked.connect(self.deCodeTab)

        ## Encode Page
        self.CipherSelect.currentIndexChanged.connect(self.setDefaultLength)

        self.MenuButtonEC.clicked.connect(self.mainMenuTab)
        self.DeCodePageButtonEC.clicked.connect(self.deCodeTab)

        self.EncodeText.clicked.connect(self.encodeText)

        self.StackEncryptionEC.clicked.connect(lambda: self.encodeText(True))

        self.RestartEC.clicked.connect(self.resetEncryptionPage)

        self.OutputEC.setReadOnly(True)
        self.KeyOutput.setReadOnly(True)
        self.StackEncryptionEC.hide()

        ## Decode Page
        self.MenuButtonDC.clicked.connect(self.mainMenuTab)
        self.DeCodePageButtonEC_2.clicked.connect(self.encodeTab)

        self.DecodeTextButton.clicked.connect(self.deCodeText)

        self.KeyInputDC.setReadOnly(False)
        self.OutputDC.setReadOnly(True)
        self.KeyInputDC.clear()
        self.KeyInputDC.setPlaceholderText('-> Insert Key Here! <-')

        ## Save Player History
        self.SaveButtonDC.clicked.connect(self.SaveUserHistory)
        self.SaveButtonEC.clicked.connect(self.SaveUserHistory)
        ## Set
        self.mainMenuTab()

    ## // Encryption Logic // ##

    def encodeTab(self) -> None:
        """Display the Encryption Page"""
        self.stackedWidget.setCurrentIndex(1)

    def setDefaultLength(self) -> None:
        """Set the default length for encryption"""
        if self.CipherSelect.currentIndex() == 1:
            self.spinBoxEC.setValue(4)
        elif self.CipherSelect.currentIndex() == 2:
            self.spinBoxEC.setValue(6)

    def resetEncryptionPage(self) -> None:
        """Resets the Encryption Page"""
        self.InputTextEC.setReadOnly(False)
        self.EncodeText.show()
        self.StackEncryptionEC.hide()
        self.KeyOutput.setPlainText(f"Key will appear here!")
        self.InputTextEC.setPlainText("Type out your secret message here!")
        self.OutputEC.setPlainText("Encrypted message will show here!")
        self.CipherSelect.setCurrentIndex(0)



    def encodeText(self, stacking: bool) -> None:
        """Text that in in input in ecoded and then place in output. Allows for multiple layers of encryption"""

        if self.CipherSelect.currentIndex() == 0:
            self.OutputEC.setPlainText("Select A Cipher To Encode Text!!!")
            return

        if stacking == True:
            self.InputTextEC.setReadOnly(True)
            self.InputTextEC.setPlainText(self.OutputEC.toPlainText())
        else:
            self.KeyOutput.setPlainText("")
            self.EncodeText.hide()
            self.StackEncryptionEC.show()

        count = self.spinBoxEC.value()
        try:
            if self.CipherSelect.currentIndex() == 1:

                self.OutputEC.setPlainText(CountCipher.Encode(self.InputTextEC.toPlainText(), count))
                self.KeyOutput.setPlainText(f"{self.KeyOutput.toPlainText()} C {count}")

            elif self.CipherSelect.currentIndex() == 2:

                self.OutputEC.setPlainText(SkipCipher.Encode(self.InputTextEC.toPlainText(), count))
                self.KeyOutput.setPlainText(f"{self.KeyOutput.toPlainText()} B {count}")

            elif self.CipherSelect.currentIndex() == 3:

                self.OutputEC.setPlainText(NCipher.Encode(self.InputTextEC.toPlainText()))
                self.KeyOutput.setPlainText(f"{self.KeyOutput.toPlainText()} N {9}")
        except ValueError:
            QMessageBox.warning(self, "Error", "Unsupported Character")
            return



    ## // Decoding Logic // ##

    def deCodeTab(self) -> None:
        """displays the decryption page"""
        self.stackedWidget.setCurrentIndex(2)

    def deCodeText(self) -> None:
        """decodes text using the  key"""
        TheKey = self.KeyInputDC.toPlainText().split()

        keyError = self.validation.ValidateKey(TheKey)
        if keyError:
            self.KeyInputDC.setPlainText(f"{keyError}")
            return

        text = self.InputTextDC.toPlainText()

        try:
            for index in range(len(TheKey) - 1,-1,-1):



                if TheKey[index] == "C":
                    text = CountCipher.Decode(text,int(TheKey[index + 1]))

                elif TheKey[index] == "B":
                    text = SkipCipher.Decode(text,int(TheKey[index + 1]))

                elif TheKey[index] == "N":
                    text = NCipher.Decode(text)
        except IndexError:
            self.OutputDC.setPlainText("Invalid Input incorrect Text or Key")
            return

        except ValueError:
            self.OutputDC.setPlainText("Invalid Input Unsupported character")
            return

        except RecursionError:
            self.OutputDC.setPlainText("Input is Too Long")
            return

        self.OutputDC.setPlainText(text)

    ## // User History // ##
    def SaveUserHistory(self) -> None:
        """Save the history file"""
        if self.stackedWidget.currentIndex() == 1:
            taskType = "Encoding Text"
            input = self.InputTextEC.toPlainText()
            TheKey = self.KeyOutput.toPlainText()
            output = self.OutputEC.toPlainText()
        else:
            taskType = "Decoding Text"
            input = self.InputTextDC.toPlainText()
            TheKey = self.KeyInputDC.toPlainText()
            output = self.OutputDC.toPlainText()


        self.UserHistory.SaveHistory(taskType, TheKey, input, output)



    def mainMenuTab(self) -> None:
        """displays the main menu"""
        self.stackedWidget.setCurrentIndex(0)







