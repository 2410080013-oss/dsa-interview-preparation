
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]

        current.is_end = True

    def has_all_prefixes(self, word):
        current = self.root

        for char in word:
            if char not in current.children:
                return False

            current = current.children[char]

            if not current.is_end:
                return False

        return True


words = ["w", "wo", "wor", "worl", "world", "banana"]

trie = Trie()

for word in words:
    trie.insert(word)

answer = ""

for word in words:
    if trie.has_all_prefixes(word):
        if len(word) > len(answer):
            answer = word
        elif len(word) == len(answer) and word < answer:
            answer = word

print("Longest Word:", answer)
