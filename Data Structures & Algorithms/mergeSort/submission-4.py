# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        self.merger(pairs,0, len(pairs)-1)
        return pairs
    
    def merger(self, pairs, s, e):
        if e-s+1 <= 1:
            return 
        
        M = (s+e) // 2
        self.merger(pairs,s,M)
        self.merger(pairs,M+1,e)
        self.merge(pairs,s,M,e)
    
    def merge(self, pairs, s,M,e):
        left = pairs[s:M+1]
        right = pairs[M+1:e+1]

        i,j,k = 0,0,s

        while i < len(left) and j < len(right):
            if left[i].key <= right[j].key:
                pairs[k] = left[i]
                i += 1
            else:
                pairs[k] = right[j]
                j += 1
            
            k += 1
        
        while i < len(left):
            pairs[k] = left[i]
            i += 1
            k += 1
        
        while j < len(right):
            pairs[k] = right[j]
            j += 1
            k += 1

