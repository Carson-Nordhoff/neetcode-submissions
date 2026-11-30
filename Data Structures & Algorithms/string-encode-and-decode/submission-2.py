class Solution:

    def encode(self, strs: List[str]) -> str:
        str_ = ""

        for string in strs:
            str_ += ":?!" + string

        return str_

    def decode(self, s: str) -> List[str]:

        return s.split(":?!")[1:]
