
class TrieNode:
    def __init__(self):
        self.children = {}


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]

    def starts_with(self, prefix):
        current = self.root

        for char in prefix:
            if char not in current.children:
                return False

            current = current.children[char]

        return True


trie = Trie()

trie.insert("apple")
trie.insert("application")
trie.insert("banana")

print("Prefix app:", trie.starts_with("app"))
print("Prefix ban:", trie.starts_with("ban"))
print("Prefix cat:", trie.starts_with("cat"))
