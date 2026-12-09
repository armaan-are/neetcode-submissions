class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return []
        return("Ω".join(strs))


    def decode(self, s: str) -> List[str]:
        return s.split('Ω')