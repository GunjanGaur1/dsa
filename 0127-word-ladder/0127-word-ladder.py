class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        queue = deque()
        queue.append((beginWord, 1))
        words = set(wordList)
        while queue:
            word, steps = queue.popleft()

            for i in range(len(word)):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    new_word = word[:i] + ch + word[i+1:]
                    if new_word in words:
                        queue.append((new_word, steps + 1))
                        words.remove(new_word)
            if word == endWord:
                return steps
        
        return 0