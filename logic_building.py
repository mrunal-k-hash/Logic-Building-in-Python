# TWO SUM
"""nums = [2, 7, 11, 15]
target = 9

n = len(nums)
for i in range(0, n - 1):
    for j in range(i + 1, n):
        if nums[i] + nums[j] == target:
            print([i, j])"""


# isPalindrome

x = 4554
num = x
reverse = 0
while num > 0:
    ld = num % 10
    reverse = reverse * 10 + ld
    num //= 10
print(reverse == x)
