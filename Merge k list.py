
class Solution:
    def mergeKLists(self,lists):
        result=[]
        for List in lists:
            result.extend(List)
        return sorted(result)
print(Solution().mergeKLists([[1,4,5],[1,3,4],[2,6]]))