#Hash Table
class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, string):
        hashed_value = 0
        for letter in string:
            hashed_value += ord(letter)
        return hashed_value

    def add(self, key, value):
        hashed_value = self.hash(key)
        if hashed_value not in self.collection:
            self.collection[hashed_value] = {}
        self.collection[hashed_value][key] = value

    def remove(self, string):
        hashed_value = self.hash(string)
        if hashed_value in self.collection:
            if string in self.collection[hashed_value]:
                del self.collection[hashed_value][string]
                if not self.collection[hashed_value]:
                    del self.collection[hashed_value]

    def lookup(self, string):
        hashed_value = self.hash(string)
        if hashed_value in self.collection:
            return self.collection[hashed_value].get(string)
        return None

ht = HashTable()
ht.add('goft', 'sport')
