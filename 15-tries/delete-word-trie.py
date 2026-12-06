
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

    def delete(self, word):
        def remove(node, index):
            if index == len(word):
                if not node.is_end:
                    return False

                node.is_end = False
                return len(node.children) == 0

            char = word[index]

            if char not in node.children:
                return False

            should_delete = remove(node.children[char], index + 1)

            if should_delete:
                del node.children[char]

            return not node.is_end and len(node.children) == 0

        remove(self.root, 0)


trie = Trie()

trie.insert("apple")
trie.insert("app")

print("Before deletion:", trie.search("apple"))

trie.delete("apple")

print("After deletion:", trie.search("apple"))
print("App still exists:", trie.search("app"))
