class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        arr = []

        for num in nums:
            count[num] = count.get(num, 0) + 1

        for num, fre in count.items():
            arr.append([fre, num])

        arr.sort(reverse=True)

        result = []

        for i in range(k):
            result.append(arr[i][1])

        return result

        

        

        



