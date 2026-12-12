import CharacterList
import random

def Encode(Textinput: str, count: int) -> str:
    """encodes Text by inserting Random characters."""
    Output = ""

    for i in range(len(Textinput)):
        Output += Textinput[i]
        for i in range(count):
            Output += CharacterList.characters[random.randint(0,len(CharacterList.characters)-1)]

    return Output

def Decode(Textinput:str,count: int) -> str:
    """decodes text by skipping randomly inserted characters"""
    outPut = ""

    if count < 1:
        raise ValueError("Invalid Text Length")

    for i in range(len(Textinput)):
        if i == 0:
            outPut += Textinput[i]
        elif i % (count + 1) == 0:
            outPut += Textinput[i]



    return outPut

if __name__ == "__main__":
    ##print(CharacterList.characters[1])
    print(Encode("Hi there!",3))
    print(Decode("HOsLi;E2 (OgtY*Ah}zDe lorDG}eGG[!rHa",3))