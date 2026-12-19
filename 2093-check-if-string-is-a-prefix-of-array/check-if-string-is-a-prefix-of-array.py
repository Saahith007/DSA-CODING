class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        new_word = ''

        for i in range(len(words)):
            new_word += words[i]
            if s != new_word:
                continue
            return True
        return False
