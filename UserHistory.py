from ValidateInput import Validation

class UserHistory():

    def __init__(self) -> None:
        """initialize the  history file path."""
        self.__filePath = "Hisotry/UserHistory.txt"
        self.validation = Validation()

    def SaveHistory(self, taskType: str, TheKey: str,input: str, output: str) -> None:
        """Save the history file"""
        try:
            with open(self.__filePath, "r") as file:
                pass
        except FileNotFoundError:

            with open(self.__filePath, "a") as file:
                file.write(f"-------------------------------User History Txt File-------------------------------\n")
                file.write(f"Admin ID: BeeTo See6\n")
                file.write(f"UserInfo: baaaaakfbaaaCmlgbaaaaaaaacaacbWdabaajcbbaag!bhco&baaaaaaaaaaZkjcifFaabadhfbaaarbbaaaYacaaaaaaaaa@hwcaaaaabea \n")
                file.write("------------------------------------------------------------------------------------------------------------------------\n")


        with open(self.__filePath, "a") as file:
            file.write("\n")
            file.write(f"CIIC Task Type: {taskType}\n")
            file.write("------------------------------------\n")
            file.write(f"Input: {input}\n")
            file.write(f"Key: {TheKey}\n")
            file.write(f"Output: {output}\n")
            file.write("------------------------------------\n")
