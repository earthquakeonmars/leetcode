# TODO: This solution is very slow and must be improved

class Solution:
    def _check(self, i: int) -> bool:
        curr = self.words_counter.copy()
        j = i + self.step
        substring = self.s[i:j]
        end = i + self.window
        while j <= end:
            if substring not in curr:
                return False
            curr[substring] -= 1
            if curr[substring]  == 0:
                del curr[substring]
            i += self.step
            j += self.step
            substring = self.s[i:j]
        return not curr

    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        if len(s) < len(words) * len(words[0]):
            return []
        result = []
        first_letters = set()
        words_counter: dict[str, int] = {}
        for w in words:
            first_letters.add(w[0])
            if w in words_counter:
                words_counter[w] += 1
            else:
                words_counter[w] = 1
        self.words_counter = words_counter
        self.s = s
        self.step = len(words[0])
        self.window = self.step * len(words)
        end = len(s) - len(words[0]) * len(words)
        for i in range(0, end + 1, 1):
            if s[i] in first_letters and self._check(i):
                result.append(i)
        return result
