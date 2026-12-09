class Solution:

    def encode(self, strs: List[str]) -> str:
        return("---111-----".join(strs))


    def decode(self, s: str) -> List[str]:
        return s.split('---111-----')