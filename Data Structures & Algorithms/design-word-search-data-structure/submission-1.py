class Tree:
    def __init__(self, value):
        self.v = value
        self.child = []
        self.end = False

class WordDictionary:

    def __init__(self):
        self.hm = Tree('.')

    def addWord(self, word: str) -> None:
        curr = self.hm
        y = 0
        while y < len(word):
            i = 0
            t = None
            while i < len(curr.child):
                if curr.child[i].v == word[y]:
                    t = curr.child[i]
                    break
                i += 1
            if t is None:
                t = Tree(word[y])
                curr.child.append(t)

            curr = t
            y += 1
        curr.end = True
            

    def search(self, word: str) -> bool:
        def dfs(node, y):
            if y == len(word):
                return node.end
            for c in node.child:
                if (word[y] == '.' or c.v == word[y]) and dfs(c, y + 1):
                    return True
            return False
        return dfs(self.hm, 0)
