class PrefixTree:

    def __init__(self):
        self.hashMap = {}

    def insert(self, word: str) -> None:
        preWord = ""
        for index in range(len(word)):
            preWord += word[index]
            if preWord not in self.hashMap:
                self.hashMap[preWord] = 1
            if index == len(word) - 1:
                self.hashMap[preWord] = 2


    def search(self, word: str) -> bool:
        if self.hashMap.get(word) == 2:
            return True
        
        return False

    def startsWith(self, prefix: str) -> bool:
        if prefix in self.hashMap:
            return True
        
        return False