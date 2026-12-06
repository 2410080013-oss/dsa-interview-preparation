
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

    def search(self, word):
        current = self.root

        for char in word:
            if char not in current.children:
                return False

            current = current.children[char]

        return current.is_end


trie = Trie()

trie.insert("apple")
trie.insert("app")
trie.insert("bat")

print("Search apple:", trie.search("apple"))
print("Search app:", trie.search("app"))
print("Search bat:", trie.search("bat"))
print("Search ball:", trie.search("ball"))
