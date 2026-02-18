class MaskString:
    def __init__(self):
        self.origstr=""
        self.maskstr=""
        self.resstr=""
    def accept(self):
        self.origstr=input("Enter the original string:").lower()
        self.maskstr=input("Enter the masked string:").lower()
    def form(self):
        for i in self.origstr:
            if i not in self.maskstr:
                self.resstr+=i
    def display(self):
        print("Original String:",self.origstr)
        print("Resultant String:",self.resstr)
s=MaskString()
s.accept()
s.form()
s.display()
