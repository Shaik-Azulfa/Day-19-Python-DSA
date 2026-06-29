#Sub Sum array
def subarraySum(arr, K):
    count = 0
    curr_sum = 0
    sum_map = {0: 1} # base case: sum 0 ek baar

    for num in arr:
        curr_sum += num

        # curr_sum - K check karo
        if curr_sum - K in sum_map:
            count += sum_map[curr_sum - K]

        # curr_sum ki frequency +1 karo
        sum_map[curr_sum] = sum_map.get(curr_sum, 0) + 1

    return count # bas count return

arr = [1, 2, 3]
K = 3
print(subarraySum(arr, K)) # 2

arr2 = [1, 2, 3] 
K = 7
print(subarraySum(arr2, K)) # 
#Max sum sub array
def maxSubArray(arr):
    curr_sum = 0
    max_sum = arr[0]

    for num in arr:
        curr_sum = max(num, curr_sum + num) # ya naya start karo, ya purane me add karo
        max_sum = max(max_sum, curr_sum) # final answer update karo

    return max_sum

arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
print(maxSubArray(arr)) # 6
