class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts,countt = {},{}
        for i in range(len(t)):
            counts[s[i]] = 1 + counts.get(s[i],0)
            countt[t[i]] = 1 + countt.get(t[i],0)
        return counts == countt


# Since we loop once through the strings and each dictionary operation is constant time, the total time complexity is O(n).
# Since we store up to n characters in the dictionaries, the space complexity is O(n).

# What that line REALLY does
# countS[s[i]] = 1 + countS.get(s[i], 0)


# Means:

# “Look up how many times this character has appeared so far.
# Add 1.
# Store it back.”
# I’ll go line by line using your exact comments, fixing only what’s wrong.

# if len(s) != len(t):


# ✅ Correct

# len() is O(1) (Python stores length)

# Comparing two numbers is O(1)

# 👍 Your explanation here is spot on.

# return False


# ✅ Correct

# Returning a value is O(1)

# countS, countT = {}, {}


# ✅ Correct

# Creating empty dictionaries is O(1)

# Yes, memory allocation, but time-wise constant

# for i in range(len(s)):


# ✅ Correct

# Loop runs n times → O(n)

# countS[s[i]] = 1 + countS.get(s[i], 0)
# countT[t[i]] = 1 + countT.get(t[i], 0)


# ✅ Correct

# Dictionary lookup → O(1) average

# Assignment → O(1) average

# Happens n times

# So this whole loop is:

# 👉 O(n)

# ❌ This is the only incorrect part
# return countS == countT


# You said:

# “constant time as it returns only true or false”

# The return is constant, but the comparison is not.

# Why it’s NOT O(1)

# Python must check:

# Do both dicts have the same keys?

# Do all corresponding values match?

# In the worst case:

# Up to n unique characters

# Python compares each key-value pair

# So this line is:




# 👉 O(n) in the worst case






# now space is consant because yes we created two differnet hashmap
# variables, but in our current consition we can only store 26 letters max the indivial counts may vary but
# length and number of elements in the dictionary is the same eveb at worst case