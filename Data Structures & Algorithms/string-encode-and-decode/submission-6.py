class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return []
        return("---111-----".join(strs))


    def decode(self, s: str) -> List[str]:
        return s.split('---111-----')