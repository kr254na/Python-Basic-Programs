class Potential:
    def __init__(self):
        self.sen=""
    def acceptSentence(self):
        self.sen=input("Enter the sentence:")
    def potential(self,s):
        pot=0
        for i in s:
            pot+=ord(i)-64
        return pot
    def displayPotential(self):
        word=""
        print(f"Word\tPotential")
        ob=Potential()
        for i in self.sen:
            if i==' ':
                pot=ob.potential(word)
                print(f"{word}\t{pot}")
                word=""
            else:
                word+=i
        print(f"{word}\t{ob.potential(word)}")
sentence=Potential()
sentence.acceptSentence()
sentence.displayPotential()
