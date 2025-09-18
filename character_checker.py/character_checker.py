
# Girilen karakter harf mi ? Eğer harf ise küçük mü büyük mü sesli mi sessiz mi 

MyCharacter= input("Please enter a character: ")
if(len(MyCharacter) != 1 ):
    print("Please enter only one character.")
else:
    if(MyCharacter.isalpha()):
        if(MyCharacter.isupper()):
            case= "uppercase"
        else:
            case= "lowercase"
            
        vowels= "AEIOUaeiou"
        
        if(MyCharacter in vowels):
            letter_type = "vowels"
        else:
            letter_type = "consonant"
            
            
        print(f"The character '{MyCharacter}' is an {case} {letter_type}")
        
    else:
        print(f"The character '{MyCharacter}' is not a letter.")
