# TWO SUM
"""nums = [2, 7, 11, 15]
target = 9

n = len(nums)
for i in range(0, n - 1):
    for j in range(i + 1, n):
        if nums[i] + nums[j] == target:
            print([i, j])"""

# isPalindrome
"""
x = 4554
num = x
reverse = 0
while num > 0:
    ld = num % 10
    reverse = reverse * 10 + ld
    num //= 10
print(reverse == x)"""

# roman numbers to integers
"""values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

s = "MCMXCIV"
n = len(s)
total = 0

for i in range(n):
    if i < n - 1 and values[s[i]] < values[s[i + 1]]:
        total -= values[s[i]]
    else:
        total += values[s[i]]
print(total)"""


# Shuffle the Array

"""nums = [2, 5, 1, 3, 4, 7]
n = 3
ans = []
for i in range(n):
    ans.append(nums[i])
    ans.append(nums[i + n])
print(ans)"""


# Prefix
"""strs = ["flower", "flow", "flight"]

result = ""
base = strs[0]

for i in range(len(base)):
    for word in strs[1:]:
        if i >= len(word) or word[i] != base[i]:
            print(result)
            exit()

    result += base[i]

print(result)"""


# Merge Two Sorted Lists
"""list1 = [1, 2, 3, 4, 5, 6]
list2 = [2, 3, 4, 5, 6, 7]
result = []

while list1 and list2:
    if list1[0] <= list2[0]:
        result.append(list1[0])
        list1 = list1[1:]
    else:
        result.append(list2[0])
        list2 = list2[1:]
if list1:
    result += list1
else:
    result += list2
print(result)"""

# Search Insert Position
"""nums = [1, 3, 5, 6]
target = 5

for i in range(len(nums)):
    if nums[i] == target:
        print(i)"""


# search insert position by binary search
"""nums = [1, 2, 4, 5, 7, 8]
target = 3

l = 0
r = (len(nums)) - 1
while l <= r:
    mid = (l + r) // 2
    if nums[mid] < target:
        l = mid + 1
    elif nums[mid] > target:
        r = mid - 1
    else:
        print(mid)
        break
print(l)"""


# 26. Remove Duplicates from Sorted Array

"""nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
n = len(nums)
dupli = []

for i in range(n):
    if nums[i] not in dupli:
        dupli.append(nums[i])
print(dupli)"""


# remove duplicate from sorted array (optimal sol)

"""nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]

n = len(nums)

i = 0
j = i + 1
while j < n:
    if nums[i] != nums[j]:
        i = i + 1
        nums[i], nums[j] = nums[j], nums[i]
    j += 1
print(nums)"""

# 1071. Greatest Common Divisor of Strings

"""str1 = "LEET"
str2 = "CODE"
cd = ""

if str1 + str2 == str2 + str1:
    n = min(len(str1), len(str2))

    for i in range(n):
        if str1[i] == str2[i]:
            cd = cd + str1[i]
    print(cd)
else:
    print("No common divisor")"""


# 151. Reverse Words in a String
"""s = "a good   example"
"first we had to convert this string in into a list ,we will use .split() method"
word = s.split()
"output = ['a', 'good', 'example']"
word.reverse()
"output = ['example', 'good', 'a']"
result = " ".join(word)
"this statement will convert the list into a string only one space btw words , not in end or at start "
print(result)"""


# split the sentence

"""s = "Python is easy to learn"

n = s.split()
print(n)"""


# Handle extra spaces
"""s = "  I   love   coding  "
n = s.split()
print(n)"""

# Join using a hyphen
"""words = ["2026", "12", "10"]
result = "-".join(words)
print(result)"""


# 283. Move Zeroes
"""nums = [0, 1, 0, 3, 12]
temp = []

for i in range(len(nums)):
    if nums[i] != 0:
        temp.append(nums[i])
for i in range(len(temp)):
    nums[i] = temp[i]
for i in range(len(temp), len(nums)):
    nums[i] = 0
print(nums)
"""

# 283. Move Zeroes (optimal sol)

"""nums = [0, 1, 0, 3, 12]
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] == 0:
            nums[i], nums[j] = nums[j], nums[i]
print(nums)"""


# 392. Is Subsequence

"""s = "adc"
t = "ahbgdc"

i = 0
j = 0

while i < len(s) and j < len(t):
    if s[i] == t[j]:
        i = i + 1
        j = j + 1
    else:
        j = j + 1
if i == len(s):
    print(True)
else:
    print(False)"""


# 11. Container With Most Water

"""height = [1, 8, 6, 2, 5, 4, 8, 3, 7]

left = 0
right = len(height) - 1

max_area = 0

while left < right:
    width = right - left

    h = min(height[left], height[right])

    area = width * h

    max_area = max(max_area, area)

    if height[left] < height[right]:
        left += 1
    else:
        right -= 1

print(max_area)"""


# max numbers of k - sum pairs

"""nums = [3, 1, 3, 4, 3]
nums.sort
k = 6
m = 0
total = 0

i = 0
j = len(nums) - 1

while i < j:
    total = nums[i] + nums[j]

    if total == k:
        m = m + 1
        i = i + 1
        j = j - 1
    elif total < k:
        i = i + 1
    else:
        j = j - 1
print(m)"""


# Maximum Average Subarray I


"""nums = [1, 12, -5, -6, 50, 3]
k = 4
total = []

for i in range(len(nums) - k + 1):
    total.append(sum(nums[i : i + k]) / k)
print(max(total))"""


# 1456. Maximum Number of Vowels in a Substring of Given Length
"""s = "abciiidef
k = 3
maximum = 0

n = list(s)

for i in range(len(n) - k + 1):
    count = 0
    for char in n[i : i + k]:
        if char in "aeiou":
            count += 1
    maximum = max(maximum, count)
print(maximum)"""


# '''1004. Max Consecutive Ones III

"""nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]
k = 2


i = 0
j = 0
maxi = 0

for i in range(len(nums)):
    zero = 0
    for j in range(i, len(nums)):
        if nums[j] == 0:
            zero = zero + 1
            if zero > k:
                break
            maxi = max(maxi, j - i + 1)
print(maxi)"""


# optimized sol

"""nums = [1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0]
k = 2
maxi = 0

for i in range(len(nums)):
    zero = 0
    for j in range(i, len(nums)):
        if nums[j] == 0:
            zero += 1
            if zero > k:
                break
            maxi = max(maxi, j - i + 1)
print(maxi)"""


# 1493. Longest Subarray of 1's After Deleting One Element

"""'nums = [0, 1, 1, 1, 0, 1, 1, 0, 1]
maxi = 0
i = 0
j = 0

for i in range(len(nums)):
    zero = 0
    for j in range(i, len(nums)):
        if nums[j] == 0:
            zero += 1
        if zero > 1:
            break
        maxi = max(maxi, j - i)
print(maxi)"""

"""# 1732. Find the Highest Altitude

gain = [-5, 1, 5, 0, -7]
highest = 0
maxi = 0

for i in range(len(gain)):
    highest = highest + gain[i]
    maxi = max(maxi, highest)
print(maxi)"""

"""# 724. Find Pivot Index

nums = [1, 7, 3, 6, 5, 6]

for i in range(len(nums)):
    if sum(nums[:i]) == sum(nums[i + 1 :]):
        print(i)"""

# 2215. Find the Difference of Two Arrays

nums1 = [1, 2, 3]
nums2 = [2, 4, 6]
a = []
b = []

for i in range(len(nums1)):
    if nums1[i] not in nums2:
        a.append(nums1[i])


for j in range(len(nums2)):
    if nums2[j] not in nums1:
        b.append(nums2[j])


print([a, b])
