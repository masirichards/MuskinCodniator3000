class Validation:

    def ValidateKey(self, TheKey : list [str] ) ->  str | None:
        """Checks if the key is valid"""
        if TheKey == []:
            return "Please Enter a Key"
        if len(TheKey) % 2 != 0:
            return "No key Detected"

        for i in range(0, len(TheKey), 2):
            if TheKey[i] not in ["C", "B", "N"]:
                return "Invalid Cipher in Key"

            ## Check if the Count is Valid
            try:
                count = int(TheKey[i + 1])

            except ValueError:
                return "Invalid Count in Key"

            if count < 1:
                return "Invalid Count in Key"

    def ValidateInput(self, TheInput: str) -> str | None:
        """Checks if the input is valid"""
        if TheInput == "":
            return "This feild is empty"


