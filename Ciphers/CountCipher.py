import CharacterList
import random

def Encode(Textinput : str, count : int) -> str:
    """Encodes text by splitting character indexes into random values"""
    output = ""
    for i, v in enumerate(Textinput):
        MaxCount = CharacterList.characters.index(v)
        for i in range(count):
            if i == count - 1:
                index = MaxCount
            else:
                index = random.randint(0, MaxCount)
            MaxCount -= index
            output += CharacterList.characters[index]

    return output

def Decode(Textinput : str, count : int) -> str:
    """Decodes text by adding character indexes together"""
    ##Question for Tech: Local Var
    output = ""
    def CheckLettersAtCount(Spot : int) -> str:
        """recursively counts characters"""
        CodeNum = 0
        for i in range(Spot, Spot + count):
            CodeNum += CharacterList.characters.index(Textinput[i])
            Spot += 1
        letter = CharacterList.characters[CodeNum]
        if Spot < len(Textinput):
            return letter + CheckLettersAtCount(Spot)
        return letter


    output = CheckLettersAtCount(0)


    return output



if __name__ == '__main__':
    text = "HI"
    print(Encode(text,4))
    print(Decode(Encode(text,4), 4))