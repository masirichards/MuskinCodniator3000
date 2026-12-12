import CharacterList
import random

def Encode(Textinput : str) -> str:
    """encodes charactersrepeated letters on their indexes"""
    Output = ""

    for i,v in enumerate(Textinput):
        Output += "n" * CharacterList.characters.index(v)
        Output += "u"
    return Output

def Decode(Textinput : str) -> str:
    """Decodes characters by counting repeated letters."""
    outPut = ""
    count = 0
    for i in range(len(Textinput)):
        if Textinput[i] == "n":
            count+=1
        elif Textinput[i] == "u":
            outPut += CharacterList.characters[count]
            count = 0
        else:
            raise ValueError("Invalid Character")

    return outPut

if __name__ == "__main__":
    ##print(CharacterList.characters[1])
    print(Encode("Hi there!"))
    print(Decode("uu"))