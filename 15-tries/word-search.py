
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        current = self.root

        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()

            current = current.children[char]

        current.word = word


def find_words(board, words):
    trie = Trie()

    for word in words:
        trie.insert(word)

    rows = len(board)
    cols = len(board[0])
    result = []

    def dfs(r, c, node):
        char = board[r][c]

        if char not in node.children:
            return

        node = node.children[char]

        if node.word is not None:
            result.append(node.word)
            node.word = None

        board[r][c] = "#"

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                if board[nr][nc] != "#":
                    dfs(nr, nc, node)

        board[r][c] = char

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie.root)

    return result


board = [
    ["o", "a", "a", "n"],
    ["e", "t", "a", "e"],
    ["i", "h", "k", "r"],
    ["i", "f", "l", "v"]
]

words = ["oath", "pea", "eat", "rain"]

print("Found Words:", find_words(board, words))
