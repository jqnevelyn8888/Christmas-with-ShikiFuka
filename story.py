from config import *

class StoryMode:
    def __init__(self, txt):
        self.txt = txt
        self.lines = {}


    def process(self):
        with open(self.txt, "r", encoding="utf-8") as file:
            for line in file:
                if line:
                    print(line.strip())
                    regex = "^[]$"
                    x = re.search(regex, line)
                    print(x)

    