
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word_count = 0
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
            current.word_count += 1

        current.is_end = True

    def count_prefix(self, prefix):
        current = self.root

        for char in prefix:
            if char not in current.children:
                return 0

            current = current.children[char]

        return current.word_count


trie = Trie()

trie.insert("apple")
trie.insert("app")
trie.insert("application")
trie.insert("banana")

print("Words starting with app:", trie.count_prefix("app"))
print("Words starting with ban:", trie.count_prefix("ban"))
print("Words starting with cat:", trie.count_prefix("cat"))
