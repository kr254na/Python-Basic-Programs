class Encrypt:
    def __init__(self,word):
        self.s=word
        self.newword=""
        self.l=len(word)
    def freqvowcount(self):
        vow=0
        cons=0
        for i in self.s:
            if i in 'aeiouAEIOU':
                vow+=1
            else:
                cons+=1
        print("Vowels=",vow)
        print("Consonants:",cons)
    def nextvowel(self):
        vowels="aeiou"
        capsvowels="AEIOU"
        for i in self.s:
            if i in vowels:
                for j in range(len(vowels)):
                    if vowels[j]==i and j!=len(vowels)-1:
                        self.newword+=vowels[j+1]
                    elif vowels[j]==i and j==len(vowels)-1:
                        self.newword+=vowels[0]
            elif i in capsvowels:
                for j in range(len(capsvowels)):
                    if capsvowels[j]==i and j!=len(capsvowels)-1:
                        self.newword+=capsvowels[j+1]
                    elif capsvowels[j]==i and j==len(capsvowels)-1:
                        self.newword+=capsvowels[0]
            else:
                self.newword+=i
    def display(self):
        print(f"New Word:{self.newword}")
ob=Encrypt("Computer")
ob.freqvowcount()
ob.nextvowel()
ob.display()

    
