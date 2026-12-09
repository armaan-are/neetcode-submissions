class Solution:

    def encode(self, strs: List[str]) -> str:
        return("9".join(strs))


    def decode(self, s: str) -> List[str]:
        return s.split('9')