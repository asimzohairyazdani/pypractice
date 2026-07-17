# %% [markdown]
# # 🎯 TCS GenAI Python Interview Preparation
# **Role:** GenAI / Python Developer | **Experience:** 3 Years | **Location:** TCS Chennai, Thoraipakkam
#
# Run each cell one by one to practice and understand every concept!

# %% [markdown]
# ---
# ## 📘 SECTION 1: PYTHON CORE CONCEPTS
# ---

# %% [markdown]
# ### 📌 Mutable vs Immutable
#
# **What does this mean?**
# In Python, every value (number, string, list, etc.) is stored as an **object** in memory.
# - **Mutable** = the object CAN be changed after it's created. Think of it like
#   a whiteboard — you can erase and rewrite.
# - **Immutable** = the object CANNOT be changed. Think of it like a printed book —
#   to "change" something, you must print a whole new book.
#
# **Why does this matter?**
# - If you assign a mutable object to two variables, BOTH variables point to the
#   same object. Changing one changes both! (This is a common bug source.)
# - Immutable objects are safer — you can pass them around without worrying about
#   accidental changes.
# - Dict keys and set elements MUST be immutable (that's why you can use tuples
#   as dict keys but not lists).
#
# | Type | Mutable? | Example |
# |------|----------|---------|
# | `list` | ✅ Yes | `[1, 2, 3]` |
# | `dict` | ✅ Yes | `{"a": 1}` |
# | `set` | ✅ Yes | `{1, 2, 3}` |
# | `int` | ❌ No | `42` |
# | `str` | ❌ No | `"hello"` |
# | `tuple` | ❌ No | `(1, 2, 3)` |

# %%
# MUTABLE - changes in place
a = [1, 2, 3]
b = a           # b points to SAME object
a.append(4)
print("Mutable example:")
print(f"  a = {a}")   # [1, 2, 3, 4]
print(f"  b = {b}")   # [1, 2, 3, 4]  ← b also changed!
print(f"  Same object? {a is b}")  # True

print()

# IMMUTABLE - creates new object
x = "hello"
y = x
x = x + " world"
print("Immutable example:")
print(f"  x = {x}")   # "hello world"
print(f"  y = {y}")   # "hello"  ← y did NOT change
print(f"  Same object? {x is y}")  # False

# %% [markdown]
# ### 📌 List vs Tuple vs Set vs Dict
#
# **Theory:** Python has 4 main built-in collection types. Choosing the right one
# is a VERY common interview question. Here's when to use each:
#
# - **List `[]`**: Your go-to for ordered collections. Use when you need to
#   keep items in order and may have duplicates. Access by index: `lst[0]`.
# - **Tuple `()`**: Like a list but FROZEN — once created, you can't add/remove/change.
#   Use for fixed data (e.g., coordinates, RGB colors). Faster than lists.
# - **Set `{}`**: Only stores UNIQUE items, no order guaranteed.
#   Super fast for checking "is this item in the collection?" — O(1) lookup.
# - **Dict `{key: value}`**: Stores key-value pairs. Keys must be unique & immutable.
#   O(1) lookup by key — the fastest way to find data by a label.
#
# **Interview tip:** "I'd use a list for ordered data, a set for uniqueness,
# a dict for key-value lookups, and a tuple when data shouldn't change."

# %%
# LIST: ordered, mutable, allows duplicates
fruits = ["apple", "banana", "apple"]
print(f"List: {fruits}, type: {type(fruits)}")

# TUPLE: ordered, immutable, allows duplicates (use as dict keys!)
coords = (10, 20)
print(f"Tuple: {coords}, type: {type(coords)}")
# coords[0] = 99  # ❌ TypeError! Can't modify tuple

# SET: unordered, no duplicates, mutable
unique_ids = {101, 102, 103, 101}  # duplicate 101 auto-removed
print(f"Set: {unique_ids}, type: {type(unique_ids)}")

# DICT: key-value pairs, keys must be immutable
employee = {"name": "Asim", "role": "Python Dev", "exp": 3}
print(f"Dict: {employee}, type: {type(employee)}")

# %% [markdown]
# ### 📌 List Comprehension (TCS Favorite!)
#
# **What is it?**
# A list comprehension is a SHORT, ONE-LINE way to create a new list from
# an existing list (or range). It replaces the need for a multi-line for-loop.
#
# **Basic Syntax:**
# `new_list = [expression FOR item IN iterable IF condition]`
#
# Reading it in English:
# "Give me `expression` FOR each `item` IN `iterable`, but only IF `condition` is True."
#
# **Example in English:**
# `[x**2 for x in range(5) if x % 2 == 0]`
# → "Give me x-squared for each x from 0 to 4, but only if x is even."
# → Result: [0, 4, 16]
#
# **Why use it?**
# - Shorter and more readable than loops
# - Slightly faster than equivalent for-loop
# - Very Pythonic — interviewers LOVE seeing this

# %%
# Basic list comprehension
squares = [x**2 for x in range(10)]
print(f"Squares: {squares}")

# With condition
evens = [x for x in range(20) if x % 2 == 0]
print(f"Evens: {evens}")

# Nested - flatten a matrix (list comprehension vs nested loops)
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Beginner Tip: To write nested list comprehensions, order the loops 
# from left to right exactly as you would write normal nested loops:
# 1. Outer Loop: "for row in matrix"
# 2. Inner Loop: "for num in row"
# 3. Action/Output (placed at the start): "num"
flat = [num for row in matrix for num in row]
print(f"Flattened: {flat}")

# Equivalent traditional code:
# flat = []
# for row in matrix:          # Outer loop
#     for num in row:         # Inner loop
#         flat.append(num)    # Action

# Dict comprehension - character frequency
word = "programming"
freq = {ch: word.count(ch) for ch in set(word)}
print(f"Char frequency of '{word}': {freq}")

# Set comprehension
unique_lengths = {len(w) for w in ["hi", "hello", "hey", "yo"]}
print(f"Unique word lengths: {unique_lengths}")

# %% [markdown]
# ### 📌 *args and **kwargs
#
# **What's the problem?**
# Sometimes you don't know HOW MANY arguments a function will receive.
# For example, a `sum()` function should work with 2 numbers OR 100 numbers.
#
# **The solution:**
# - `*args` ("arguments") = Collects any number of POSITIONAL arguments into a **tuple**.
#   Think: "I don't know how many values will come, just pack them all up."
# - `**kwargs` ("keyword arguments") = Collects any number of NAMED arguments
#   into a **dictionary**.
#   Think: "I don't know what named options will come, pack them as key=value."
#
# **The names `args` and `kwargs` are just conventions** — you could write
# `*numbers` or `**options` — but the `*` and `**` are what actually matter.
#
# **When will you use this in real life?**
# - Writing wrapper/decorator functions
# - Making flexible APIs
# - Passing arguments through to another function

# %%
def demo(*args, **kwargs):
    """*args = tuple of positional args, **kwargs = dict of keyword args"""
    print(f"  args: {args}")
    print(f"  kwargs: {kwargs}")

print("Calling demo(1, 2, 3, name='TCS', city='Chennai'):")
demo(1, 2, 3, name="TCS", city="Chennai")

print()

# Practical example: flexible function
def calculate(operation, *numbers):
    if operation == "sum":
        return sum(numbers)
    elif operation == "product":
        result = 1
        for n in numbers:
            result *= n
        return result

print(f"Sum of 1,2,3,4,5: {calculate('sum', 1, 2, 3, 4, 5)}")
print(f"Product of 1,2,3,4: {calculate('product', 1, 2, 3, 4)}")

# %% [markdown]
# ### 📌 Lambda, Map, Filter, Reduce
#
# **Think of it this way:**
# - **Lambda** = a mini throwaway function (no name, one line)
# - **Map**    = "do THIS to EVERY item in a list"
# - **Filter** = "keep only items that pass THIS test"
# - **Reduce** = "combine all items into ONE result"

# %%
from functools import reduce

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# ── LAMBDA ──────────────────────────────────────────────────
# A lambda is just a shortcut for writing a small function.
# Instead of writing:
#     def square(x):
#         return x ** 2
# You write it in ONE line:
square = lambda x: x**2
#         ↑ input   ↑ what it returns

print(f"Lambda square(5): {square(5)}")   # 25

# Another example:
add = lambda a, b: a + b
print(f"Lambda add(3, 7): {add(3, 7)}")  # 10

# ── MAP ─────────────────────────────────────────────────────
# map() takes a function and applies it to EVERY item in a list.
# Think: "I want to DO something to each element"
#
# map(function, list) → applies function to each item
#
# Step by step for map(lambda x: x**2, [1, 2, 3, 4, 5]):
#   x=1 → 1**2 = 1
#   x=2 → 2**2 = 4
#   x=3 → 3**2 = 9
#   x=4 → 4**2 = 16
#   x=5 → 5**2 = 25
#   Result: [1, 4, 9, 16, 25]

squared = list(map(lambda x: x**2, nums))
print(f"Map (squares): {squared}")

# Same thing without map (normal loop):
squared_loop = []
for x in nums:
    squared_loop.append(x**2)
print(f"Loop (squares): {squared_loop}")  # Same result!

# Practical: convert names to uppercase
names = ["asim", "rahul", "priya"]
upper_names = list(map(str.upper, names))
print(f"Map (uppercase): {upper_names}")  # ['ASIM', 'RAHUL', 'PRIYA']

# ── FILTER ──────────────────────────────────────────────────
# filter() tests each item and KEEPS only the ones that return True.
# Think: "I want to PICK only some elements"
#
# filter(function_that_returns_True_or_False, list)
#
# Step by step for filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5]):
#   x=1 → 1%2==0? False → SKIP
#   x=2 → 2%2==0? True  → KEEP ✓
#   x=3 → 3%2==0? False → SKIP
#   x=4 → 4%2==0? True  → KEEP ✓
#   x=5 → 5%2==0? False → SKIP
#   Result: [2, 4]

evens = list(filter(lambda x: x % 2 == 0, nums))
print(f"Filter (evens): {evens}")

# Same thing without filter (normal loop):
evens_loop = []
for x in nums:
    if x % 2 == 0:
        evens_loop.append(x)
print(f"Loop (evens): {evens_loop}")  # Same result!

# ── REDUCE ──────────────────────────────────────────────────
# reduce() takes the first two items, combines them, then takes
# that result and combines with the next item, and so on...
# Think: "I want to SQUASH the whole list into ONE value"
#
# Step by step for reduce(lambda a, b: a + b, [1, 2, 3, 4, 5]):
#   Step 1: a=1, b=2 → 1+2 = 3
#   Step 2: a=3, b=3 → 3+3 = 6
#   Step 3: a=6, b=4 → 6+4 = 10
#   Step 4: a=10, b=5 → 10+5 = 15
#   Result: 15

total = reduce(lambda a, b: a + b, nums)
print(f"Reduce (sum): {total}")

# Find maximum using reduce:
maximum = reduce(lambda a, b: a if a > b else b, nums)
print(f"Reduce (max): {maximum}")

# ── SUMMARY CHEATSHEET ─────────────────────────────────────
print("\n--- Quick Summary ---")
print("Lambda:  lambda x: x*2        → mini function, no name")
print("Map:     map(func, list)       → transform EVERY item")
print("Filter:  filter(func, list)    → keep items where func=True")
print("Reduce:  reduce(func, list)    → combine all into ONE value")

# %% [markdown]
# ### 📌 Exception Handling
#
# **What is it?**
# When something goes wrong in your code (dividing by zero, file not found,
# network error), Python "raises an exception" and your program CRASHES.
# Exception handling lets you CATCH these errors and handle them gracefully
# instead of crashing.
#
# **The 4 blocks:**
# - `try:`     → "Try running this code" (the risky code goes here)
# - `except:`  → "If an error happens, do this instead" (error recovery)
# - `else:`    → "If NO error happened, do this" (success path)
# - `finally:` → "ALWAYS do this, error or not" (cleanup: close files, DB connections)
#
# **Real-world analogy:**
# try: Drive to office
# except FlatTire: Call a mechanic
# except OutOfFuel: Go to petrol bunk
# else: Reached office safely!
# finally: Lock the car (always do this)
#
# **Why is this asked in interviews?**
# Production code MUST handle errors — a web server can't just crash when
# one user sends bad data. You'll be asked to show you write robust code.

# %%
# Basic try-except-else-finally
print("--- Exception Handling Demo ---")

try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Caught ZeroDivisionError: {e}")
except Exception as e:
    print(f"Caught general error: {e}")
else:
    print("No error occurred")       # Runs ONLY if no exception
finally:
    print("Finally block ALWAYS runs")  # Cleanup code

print()

# Custom exception
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.message = f"Cannot withdraw ₹{amount}. Balance is only ₹{balance}"
        super().__init__(self.message)

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

try:
    new_balance = withdraw(5000, 8000)
except InsufficientFundsError as e:
    print(f"Custom Exception: {e}")

# %% [markdown]
# ### 📌 String Methods (Frequently Tested)
#
# **Why are strings important?**
# Strings are IMMUTABLE in Python — every "change" creates a new string object.
# TCS interviews love string questions because they test:
# - Your knowledge of built-in methods (saves time vs writing from scratch)
# - Understanding that strings are immutable
# - Data cleaning skills (stripping spaces, changing case, splitting text)
#
# **Key thing to remember:** Since strings are immutable, methods like
# `.upper()`, `.strip()`, `.replace()` do NOT change the original string —
# they return a NEW string. You must save the result:
#   `s = s.strip()`  ✅ (saves the new string)
#   `s.strip()`      ❌ (result is thrown away, s unchanged)

# %%
s = "  Hello, TCS Chennai!  "

print(f"Original:    '{s}'")
print(f"strip():     '{s.strip()}'")
print(f"lower():     '{s.strip().lower()}'")
print(f"upper():     '{s.strip().upper()}'")
print(f"replace():   '{s.strip().replace('TCS', 'Tata')}'")
print(f"split():     {s.strip().split()}")
print(f"split(','):  {s.strip().split(',')}")
print(f"find('TCS'): {s.find('TCS')}")
print(f"count('l'):  {s.count('l')}")
print(f"startswith: {s.strip().startswith('Hello')}")
print(f"isdigit():   {'12345'.isdigit()}")
print(f"isalpha():   {'Hello'.isalpha()}")
print(f"join():      {'-'.join(['2026', '07', '17'])}")

# %% [markdown]
# ---
# ## 💻 SECTION 2: MUST-KNOW CODING QUESTIONS
# ---
#
# **How to approach coding questions in the interview:**
# 1. **Read the question carefully** — ask for clarifications if needed
# 2. **Think out loud** — explain your approach BEFORE writing code
# 3. **Start simple** — get a working solution first, then optimize
# 4. **Handle edge cases** — empty input, zero, negative numbers, single element
# 5. **Know the time complexity** — interviewer will ask "what's the Big-O?"

# %% [markdown]
# ### 🔥 Q1: Reverse a String (Without Built-in reverse)
#
# **What's being tested?** Slicing syntax, loop logic, recursion understanding.
# **Beginner tip:** `s[::-1]` is Python's slicing trick. The 3 numbers in
# `s[start:stop:step]` mean: start from `start`, go up to `stop`, jump by `step`.
# When step is -1, it goes backwards. Leaving start/stop empty means "from end to beginning".

# %%
# Method 1: Slicing (Most Pythonic - show this first!)
def reverse_string_slice(s):
    return s[::-1]

# Method 2: Loop (Shows logic understanding)
def reverse_string_loop(s):
    result = ""
    for char in s:
        result = char + result   # prepend each character
    return result

# Method 3: Recursion
def reverse_string_recursive(s):
    if len(s) <= 1:
        return s
    return reverse_string_recursive(s[1:]) + s[0]

test = "Python"
print(f"Original:  '{test}'")
print(f"Slicing:   '{reverse_string_slice(test)}'")
print(f"Loop:      '{reverse_string_loop(test)}'")
print(f"Recursive: '{reverse_string_recursive(test)}'")

# %% [markdown]
# ### 🔥 Q2: Check Palindrome
#
# **What is a palindrome?** A word/number that reads the same forwards and backwards.
# Examples: "madam", "racecar", 121, 1001.
# **Trick:** Convert to lowercase and remove spaces first, then just check if
# the string equals its reverse. That one line — `s == s[::-1]` — is the whole solution!

# %%
def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

# Number palindrome
def is_number_palindrome(n):
    return str(n) == str(n)[::-1]

test_cases = ["Racecar", "madam", "hello", "A man a plan a canal Panama"]
for t in test_cases:
    print(f"  '{t}' → Palindrome? {is_palindrome(t)}")

print(f"  121 → Palindrome? {is_number_palindrome(121)}")
print(f"  123 → Palindrome? {is_number_palindrome(123)}")

# %% [markdown]
# ### 🔥 Q3: Fibonacci Series
#
# **What is Fibonacci?** A series where each number is the sum of the two before it:
# 0, 1, 1, 2, 3, 5, 8, 13, 21, 34...
# Formula: F(n) = F(n-1) + F(n-2), starting with F(0)=0, F(1)=1
#
# **Why is it asked?** Tests your understanding of:
# - Iterative vs Recursive thinking
# - Why recursion can be SLOW (O(2^n)) without memoization
# - Generator usage (advanced brownie points!)
# **Always prefer the iterative approach in interviews** — it's O(n) and easy to explain.

# %%
# Method 1: Iterative (Best for interview - O(n) time, O(n) space)
def fibonacci(n):
    a, b = 0, 1
    series = []
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    return series

# Method 2: Generator (Shows advanced knowledge - memory efficient)
def fib_generator(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Method 3: Recursive (Know this but mention it's O(2^n) - inefficient!)
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)

print(f"Iterative (first 10): {fibonacci(10)}")
print(f"Generator (first 10): {list(fib_generator(10))}")
print(f"Recursive fib(10):    {fib_recursive(10)}")

# %% [markdown]
# ### 🔥 Q4: Check Prime Number
#
# **What is a prime number?** A number greater than 1 that is divisible ONLY by
# 1 and itself. Examples: 2, 3, 5, 7, 11, 13...
# 4 is NOT prime (divisible by 2). 9 is NOT prime (divisible by 3).
#
# **The √n trick (IMPORTANT!):**
# You don't need to check all numbers from 2 to n. You only check up to √n.
# Why? If n = 36 and has a factor bigger than 6 (√36), then the OTHER factor
# must be smaller than 6 — and we'd have already found it! So checking up to √n is enough.

# %%
def is_prime(n):
    """Check if n is prime. Only check up to √n for efficiency."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):  # √n optimization!
        if n % i == 0:
            return False
    return True

# Find all primes up to N
def primes_up_to(n):
    return [x for x in range(2, n + 1) if is_prime(x)]

print(f"Is 17 prime? {is_prime(17)}")
print(f"Is 15 prime? {is_prime(15)}")
print(f"Is 2 prime?  {is_prime(2)}")
print(f"Primes up to 30: {primes_up_to(30)}")

# WHY √n? If n=36, factors are: 1×36, 2×18, 3×12, 4×9, 6×6
# After √36=6, factors just repeat in reverse. So check only up to 6!

# %% [markdown]
# ### 🔥 Q5: Factorial
#
# **What is factorial?** n! = n × (n-1) × (n-2) × ... × 1
# Example: 5! = 5 × 4 × 3 × 2 × 1 = 120.  Special cases: 0! = 1, 1! = 1.
#
# **Two approaches:**
# - **Iterative** (loop): Multiply numbers from 2 to n. Simple, efficient.
# - **Recursive** (function calls itself): `n * factorial(n-1)`. Elegant but
#   can cause stack overflow for very large n. **Use iterative in interviews.**

# %%
# Iterative (preferred in interviews)
def factorial_iter(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

# Recursive
def factorial_rec(n):
    if n <= 1:
        return 1
    return n * factorial_rec(n - 1)

for i in [0, 1, 5, 10]:
    print(f"  {i}! = {factorial_iter(i)}")

# %% [markdown]
# ### 🔥 Q6: Find Second Largest in a List
#
# **Why is this tricky?** You can't just sort and pick [-2] if there are duplicates!
# [35, 35, 34, 10] — second largest is 34, not 35.
#
# **The interview-preferred approach:** Single pass with two variables (`first` and `second`).
# Walk through the list once, updating `first` (biggest) and `second` (second biggest).
# This is O(n) time — much better than sorting which is O(n log n).
# **`float('-inf')`** means negative infinity — any number is bigger than this.
# We use it as the initial value so the first comparison always works.

# %%
# Method 1: Without built-in sort (Interviewer wants to see this!)
def second_largest(lst):
    if len(lst) < 2:
        return None
    first = second = float('-inf')
    for num in lst:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    return second if second != float('-inf') else None

# Method 2: Using set + sorted (quick approach)
def second_largest_v2(lst):
    unique = sorted(set(lst))
    return unique[-2] if len(unique) >= 2 else None

test = [12, 35, 1, 10, 34, 1, 35]
print(f"List: {test}")
print(f"Second largest (loop):   {second_largest(test)}")
print(f"Second largest (sorted): {second_largest_v2(test)}")

# %% [markdown]
# ### 🔥 Q7: Remove Duplicates from List (Preserve Order)
#
# **The catch:** Using `set()` removes duplicates but LOSES the original order.
# Interviewers want you to remove duplicates AND keep the first occurrence's order.
#
# **Best trick:** `dict.fromkeys(lst)` — since Python 3.7+, dicts remember insertion
# order. Keys must be unique, so duplicates are automatically dropped while order is kept.
# **Manual way:** Use a set to track "seen" items + a list to collect results.

# %%
# Method 1: dict.fromkeys (preserves insertion order in Python 3.7+)
def remove_duplicates(lst):
    return list(dict.fromkeys(lst))

# Method 2: Manual with set (shows understanding)
def remove_duplicates_v2(lst):
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

test = [1, 2, 3, 2, 1, 4, 5, 3, 6, 4]
print(f"Original:          {test}")
print(f"dict.fromkeys:     {remove_duplicates(test)}")
print(f"Manual with set:   {remove_duplicates_v2(test)}")
# NOTE: set(test) removes duplicates but does NOT preserve order!
print(f"Just set (no order): {list(set(test))}")

# %% [markdown]
# ### 🔥 Q8: Count Character Frequency
#
# **What does this mean?** Count how many times each character appears in a string.
# "hello" → h:1, e:1, l:2, o:1
#
# **Two approaches:**
# - **dict.get(key, default):** If key exists, return its value; otherwise return default.
#   `freq[ch] = freq.get(ch, 0) + 1` means "get current count (or 0 if new) and add 1."
# - **Counter from collections:** One-line shortcut that does the same thing.

# %%
# Method 1: Dictionary approach
def char_frequency(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq

# Method 2: collections.Counter (shows library knowledge)
from collections import Counter

word = "programming"
print(f"Word: '{word}'")
print(f"Manual dict:  {char_frequency(word)}")
print(f"Counter:      {dict(Counter(word))}")
print(f"Most common:  {Counter(word).most_common(3)}")  # Top 3!

# %% [markdown]
# ### 🔥 Q9: Find Missing Number in List (1 to N)
#
# **The math trick:** The sum of numbers from 1 to N is `N × (N+1) / 2`.
# If one number is missing, just subtract the actual sum from the expected sum!
# Example: 1 to 10 should sum to 55. If list sums to 50, the missing number is 5.
# This is O(n) time and O(1) space — very efficient!

# %%
def find_missing(lst, n):
    """Uses math formula: sum(1..n) = n*(n+1)/2"""
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(lst)
    return expected_sum - actual_sum

nums = [1, 2, 3, 4, 6, 7, 8, 9, 10]  # 5 is missing
print(f"List: {nums}")
print(f"Missing number: {find_missing(nums, 10)}")

# Method 2: Using set difference
def find_missing_v2(lst, n):
    return list(set(range(1, n + 1)) - set(lst))

print(f"Set method:     {find_missing_v2(nums, 10)}")

# %% [markdown]
# ### 🔥 Q10: Check Anagram
#
# **What is an anagram?** Two words that use the EXACT same letters in different order.
# "listen" ↔ "silent", "triangle" ↔ "integral".
#
# **Easiest approach:** Sort both strings and compare. If sorted versions are equal,
# they're anagrams! `sorted("listen")` → `['e','i','l','n','s','t']` which equals
# `sorted("silent")` → `['e','i','l','n','s','t']`.

# %%
# Two strings are anagrams if they contain the same characters in any order
def is_anagram(s1, s2):
    return sorted(s1.lower()) == sorted(s2.lower())

# Using Counter (more efficient for large strings)
from collections import Counter
def is_anagram_v2(s1, s2):
    return Counter(s1.lower()) == Counter(s2.lower())

pairs = [("listen", "silent"), ("hello", "world"), ("triangle", "integral")]
for s1, s2 in pairs:
    print(f"  '{s1}' & '{s2}' → Anagram? {is_anagram(s1, s2)}")

# %% [markdown]
# ### 🔥 Q11: Swap Two Numbers Without Temp Variable
#
# **Classic interview question!** In most languages you need a temp variable:
# `temp = a; a = b; b = temp`
# But Python has **tuple unpacking**: `a, b = b, a` does it in ONE line!
# Python evaluates the RIGHT side first (creates a tuple), then unpacks to the left.

# %%
a, b = 10, 20
print(f"Before: a={a}, b={b}")

# Python way (tuple unpacking)
a, b = b, a
print(f"After:  a={a}, b={b}")

# Traditional way (without tuple unpacking)
a, b = 10, 20
a = a + b   # a = 30
b = a - b   # b = 10
a = a - b   # a = 20
print(f"Math way: a={a}, b={b}")

# XOR way (bit manipulation)
a, b = 10, 20
a = a ^ b
b = a ^ b
a = a ^ b
print(f"XOR way:  a={a}, b={b}")

# %% [markdown]
# ### 🔥 Q12: Sum of Digits of a Number
#
# **What does this mean?** Add up all individual digits: 12345 → 1+2+3+4+5 = 15.
#
# **Two ways to think about it:**
# - **Math way (modulo):** `n % 10` gives the LAST digit. `n // 10` removes it.
#   Keep doing this until n becomes 0.
# - **String way:** Convert number to string, loop through each character,
#   convert back to int, and sum. Shorter but uses more memory.

# %%
# Method 1: Loop (modulo approach)
def sum_of_digits(n):
    total = 0
    n = abs(n)
    while n > 0:
        total += n % 10    # get last digit
        n //= 10           # remove last digit
    return total

# Method 2: Pythonic
def sum_of_digits_v2(n):
    return sum(int(d) for d in str(abs(n)))

for num in [12345, 9999, 100]:
    print(f"  Sum of digits of {num}: {sum_of_digits(num)} (loop), {sum_of_digits_v2(num)} (pythonic)")

# %% [markdown]
# ### 🔥 Q13: Armstrong Number
#
# **What is it?** A number where the sum of each digit raised to the power of
# the total number of digits equals the number itself.
# Example: 153 has 3 digits → 1³ + 5³ + 3³ = 1 + 125 + 27 = 153 ✓
# Example: 9474 has 4 digits → 9⁴ + 4⁴ + 7⁴ + 4⁴ = 6561 + 256 + 2401 + 256 = 9474 ✓

# %%
# Armstrong: sum of digits^(number of digits) == number itself
# 153 = 1³ + 5³ + 3³ = 1 + 125 + 27 = 153 ✓

def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    return n == sum(int(d)**power for d in digits)

test_nums = [153, 370, 9474, 123, 1, 407]
for n in test_nums:
    print(f"  {n} → Armstrong? {is_armstrong(n)}")

# %% [markdown]
# ### 🔥 Q14: Pattern Printing (Star Patterns)
#
# **Why is this asked?** It tests your understanding of NESTED LOOPS.
# - **Outer loop** = controls the ROW (how many lines to print)
# - **Inner loop** = controls the COLUMN (what to print on each line)
# **Tip:** For pyramids, you need to calculate SPACES before the stars.
# Spaces decrease as you go down, stars increase. That's the whole pattern!

# %%
n = 5

# Right-angle triangle
print("--- Right Triangle ---")
for i in range(1, n + 1):
    print("* " * i)

print()

# Pyramid (centered)
print("--- Pyramid ---")
for i in range(1, n + 1):
    spaces = " " * (n - i)
    stars = "* " * i
    print(spaces + stars)

print()

# Inverted triangle
print("--- Inverted Triangle ---")
for i in range(n, 0, -1):
    print("* " * i)

print()

# Number pattern
print("--- Number Pattern ---")
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

# %% [markdown]
# ### 🔥 Q15: Merge Two Sorted Lists
#
# **The Two-Pointer Technique:**
# Imagine you have two piles of sorted cards. You compare the TOP card of each pile,
# pick the smaller one, and place it in the result. Repeat until both piles are empty.
# - Pointer `i` walks through list1, pointer `j` walks through list2.
# - Compare `list1[i]` vs `list2[j]`, take the smaller, advance that pointer.
# - When one list runs out, dump the rest of the other list into result.
# Time: O(n + m) where n and m are the list lengths. Very efficient!

# %%
def merge_sorted(list1, list2):
    """Two-pointer approach - O(n+m) time"""
    result = []
    i = j = 0
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]:
            result.append(list1[i])
            i += 1
        else:
            result.append(list2[j])
            j += 1
    # Add remaining elements
    result.extend(list1[i:])
    result.extend(list2[j:])
    return result

a = [1, 3, 5, 7]
b = [2, 4, 6, 8]
print(f"List 1: {a}")
print(f"List 2: {b}")
print(f"Merged: {merge_sorted(a, b)}")

# %% [markdown]
# ### 🔥 Q16: Two Sum Problem (Find pair with given sum)
#
# **The classic LeetCode #1 problem!**
# Given a list and a target, find two numbers that add up to the target.
#
# **Brute force:** Check every pair → O(n²). Too slow!
# **Smart approach (Hash Map):** For each number, calculate what its "partner"
# would be (target - number). Check if we've ALREADY seen that partner in a dict.
# If yes → found the pair! If no → store current number in dict and move on.
# This is O(n) time — only one pass through the list!

# %%
def two_sum(nums, target):
    """Hash map approach - O(n) time, O(n) space"""
    seen = {}  # value -> index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []

nums = [2, 7, 11, 15]
target = 9
result = two_sum(nums, target)
print(f"nums = {nums}, target = {target}")
print(f"Indices: {result} → nums[{result[0]}] + nums[{result[1]}] = {nums[result[0]]} + {nums[result[1]]} = {target}")

# %% [markdown]
# ### 🔥 Q17: Count Vowels and Consonants

# %%
def count_vowels_consonants(s):
    vowels = "aeiouAEIOU"
    v_count = sum(1 for ch in s if ch in vowels)
    c_count = sum(1 for ch in s if ch.isalpha() and ch not in vowels)
    return v_count, c_count

test = "Hello World"
v, c = count_vowels_consonants(test)
print(f"String: '{test}'")
print(f"Vowels: {v}, Consonants: {c}")

# %% [markdown]
# ### 🔥 Q18: Sort a Dictionary by Value
#
# **Key concept:** `sorted()` can sort anything, but you need to tell it WHAT to sort by.
# `data.items()` gives you pairs like `("apple", 3)`. By default, `sorted()` sorts by
# the first element (key). To sort by VALUE, use `key=lambda x: x[1]` which says
# "sort by the second element of each pair (the value)".

# %%
data = {"apple": 3, "banana": 1, "cherry": 2, "date": 5, "elderberry": 4}
print(f"Original: {data}")

# Ascending
sorted_asc = dict(sorted(data.items(), key=lambda x: x[1]))
print(f"Ascending by value:  {sorted_asc}")

# Descending
sorted_desc = dict(sorted(data.items(), key=lambda x: x[1], reverse=True))
print(f"Descending by value: {sorted_desc}")

# Sort by key
sorted_key = dict(sorted(data.items()))
print(f"Sorted by key:       {sorted_key}")

# %% [markdown]
# ### 🔥 Q19: Flatten a Nested List
#
# **What does "flatten" mean?** Convert `[1, [2, [3, 4]], 5]` → `[1, 2, 3, 4, 5]`.
# Remove all nesting and put everything in a single flat list.
#
# **Why recursion?** You don't know how deep the nesting goes. For each item:
# - If it's a list → call flatten on it again (recursion!)
# - If it's a number → just add it to the result
# This naturally handles ANY depth of nesting.

# %%
def flatten(lst):
    """Recursively flatten any depth of nesting"""
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

nested = [1, [2, 3], [4, [5, 6]], 7, [8, [9, [10]]]]
print(f"Nested:    {nested}")
print(f"Flattened: {flatten(nested)}")

# %% [markdown]
# ### 🔥 Q20: Find Common Elements in Two Lists
#
# **Fastest way:** Convert both lists to sets and use `&` (intersection operator).
# Sets have O(1) lookup, so intersection is very fast.
# `{1,2,3} & {3,4,5}` → `{3}` — gives you only elements present in BOTH.

# %%
# Method 1: Set intersection (fastest!)
def common_elements(list1, list2):
    return list(set(list1) & set(list2))

# Method 2: List comprehension
def common_elements_v2(list1, list2):
    set2 = set(list2)  # Convert to set for O(1) lookup
    return list(set(x for x in list1 if x in set2))

a = [1, 2, 3, 4, 5, 6]
b = [4, 5, 6, 7, 8, 9]
print(f"List 1: {a}")
print(f"List 2: {b}")
print(f"Common: {common_elements(a, b)}")

# %% [markdown]
# ---
# ## 🏗️ SECTION 3: OOP CONCEPTS
# ---

# %% [markdown]
# ### 📌 Classes, self, __init__
#
# **What is OOP?** Object-Oriented Programming organizes code around "objects"
# instead of just functions. An object bundles DATA (attributes) and BEHAVIOR (methods).
#
# **Key terms for beginners:**
# - **Class** = A blueprint/template (like an architect's plan for a house)
# - **Object** = An actual instance built from that blueprint (the actual house)
# - **`self`** = A reference to the CURRENT object. When you call `e1.display()`,
#   `self` inside `display()` refers to `e1`. It's how the object accesses its own data.
# - **`__init__`** = The CONSTRUCTOR. It runs automatically when you create a new object.
#   Use it to set up initial values (name, age, etc.).
# - **Class variable** = Shared by ALL objects (e.g., company name)
# - **Instance variable** = Unique to EACH object (e.g., employee name)
# - **`@classmethod`** = Method that works on the CLASS itself, not an individual object
# - **`@staticmethod`** = A regular function that lives inside the class for organization

# %%
class Employee:
    # Class variable (shared by ALL instances)
    company = "TCS"
    employee_count = 0

    def __init__(self, name, role, experience):
        # Instance variables (unique to each object)
        self.name = name
        self.role = role
        self.experience = experience
        Employee.employee_count += 1

    def display(self):
        print(f"  {self.name} - {self.role} ({self.experience} yrs) at {self.company}")

    @classmethod
    def get_count(cls):
        return cls.employee_count

    @staticmethod
    def is_senior(experience):
        return experience >= 5

# Creating objects
e1 = Employee("Asim", "Python Dev", 3)
e2 = Employee("Rahul", "Data Engineer", 6)

e1.display()
e2.display()
print(f"  Total employees: {Employee.get_count()}")
print(f"  Is Asim senior? {Employee.is_senior(e1.experience)}")
print(f"  Is Rahul senior? {Employee.is_senior(e2.experience)}")

# %% [markdown]
# ### 📌 Inheritance & super()
#
# **What is inheritance?** A child class can INHERIT (reuse) all the attributes
# and methods of a parent class, and then add its own stuff or override parent methods.
# Think: "A Dog IS an Animal" — Dog inherits everything Animal has, plus adds `fetch()`.
#
# **What is `super()`?** It calls the PARENT class's method. Most commonly used in
# `__init__` to run the parent's constructor first, then add child-specific setup.
# Without `super().__init__()`, the parent's attributes won't be initialized!
#
# **What is Polymorphism?** Same method name, different behavior in different classes.
# `dog.speak()` → "Woof", `cat.speak()` → "Meow". Same method, different output.
# This lets you write code like `for animal in animals: animal.speak()` without
# caring what TYPE of animal it is — each one knows how to speak!

# %%
class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        return f"{self.name} says {self.sound}!"

    def __str__(self):
        return f"Animal(name={self.name})"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Woof")  # Call parent constructor
        self.breed = breed

    def fetch(self):
        return f"{self.name} fetches the ball!"

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Meow")

# Polymorphism in action!
animals = [Dog("Buddy", "Labrador"), Cat("Whiskers"), Dog("Max", "Pug")]
for animal in animals:
    print(f"  {animal.speak()}")

print()
buddy = Dog("Buddy", "Labrador")
print(f"  {buddy.fetch()}")
print(f"  Is Dog an Animal? {isinstance(buddy, Animal)}")  # True!

# %% [markdown]
# ### 📌 Encapsulation (Public, Protected, Private)
#
# **What is encapsulation?** Hiding internal data and only exposing what's necessary.
# Like a car — you use the steering wheel (public), you don't touch the engine directly.
#
# **Python's access convention (no strict enforcement!):**
# - `self.name` → **Public** — anyone can access
# - `self._balance` → **Protected** (single underscore) — "please don't touch directly"
#   but Python WON'T stop you. It's just a polite warning.
# - `self.__pin` → **Private** (double underscore) — Python "mangles" the name to
#   `_ClassName__pin` to make it HARDER to access accidentally (but not impossible).
#
# **Interview answer:** "Python doesn't have true private variables like Java.
# It uses naming conventions. Single underscore is protected, double underscore
# triggers name mangling for pseudo-privacy."

# %%
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner         # Public
        self._balance = balance    # Protected (convention: single _)
        self.__pin = "1234"        # Private (name mangling: double __)

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return f"Deposited ₹{amount}. New balance: ₹{self._balance}"
        return "Invalid amount"

    def get_balance(self):
        return self._balance

    def __private_method(self):
        return "This is private"

acc = BankAccount("Asim", 10000)
print(f"Owner (public):    {acc.owner}")
print(f"Balance (getter):  ₹{acc.get_balance()}")
print(f"Balance (direct):  ₹{acc._balance}")       # Works but shouldn't use!
# print(acc.__pin)    # ❌ AttributeError!
print(f"Pin (mangled):     {acc._BankAccount__pin}")  # Works via name mangling
print(acc.deposit(5000))

# %% [markdown]
# ### 📌 Magic / Dunder Methods & Operator Overloading
#
# **What are dunder methods?** Methods with double underscores like `__init__`, `__str__`.
# "Dunder" = Double UNDERscore. Python calls them automatically in certain situations.
#
# **Why do they matter?** They let your custom objects behave like built-in types:
# - `__str__` → defines what `print(obj)` shows
# - `__add__` → defines what `obj1 + obj2` does
# - `__eq__` → defines what `obj1 == obj2` does
# - `__len__` → defines what `len(obj)` returns
#
# **This is called Operator Overloading** — you're "teaching" Python how to
# use `+`, `-`, `==`, etc. with YOUR custom objects.

# %%
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        """Called by print()"""
        return f"Point({self.x}, {self.y})"

    def __repr__(self):
        """Called in debugger / interactive shell"""
        return f"Point({self.x}, {self.y})"

    def __add__(self, other):
        """+ operator"""
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """- operator"""
        return Point(self.x - other.x, self.y - other.y)

    def __eq__(self, other):
        """== operator"""
        return self.x == other.x and self.y == other.y

    def __len__(self):
        """len() function"""
        return int((self.x**2 + self.y**2)**0.5)

p1 = Point(1, 2)
p2 = Point(3, 4)
print(f"p1 = {p1}")
print(f"p2 = {p2}")
print(f"p1 + p2 = {p1 + p2}")
print(f"p2 - p1 = {p2 - p1}")
print(f"p1 == p2? {p1 == p2}")
print(f"p1 == Point(1,2)? {p1 == Point(1, 2)}")

# %% [markdown]
# ### 📌 Multiple Inheritance & MRO
#
# **What is multiple inheritance?** A class can inherit from MORE THAN ONE parent.
# `class D(B, C)` means D inherits from both B and C.
#
# **The diamond problem:** If B and C both have a `greet()` method, which one
# does D use? Python solves this with **MRO (Method Resolution Order)** — a
# specific order it searches for methods: D → B → C → A → object.
# You can check it with `D.__mro__`. It always goes LEFT to RIGHT in the parent list.

# %%
class A:
    def greet(self):
        return "Hello from A"

class B(A):
    def greet(self):
        return "Hello from B"

class C(A):
    def greet(self):
        return "Hello from C"

class D(B, C):  # Multiple inheritance
    pass

d = D()
print(f"d.greet() = '{d.greet()}'")  # Which greet() is called?
print(f"MRO: {[cls.__name__ for cls in D.__mro__]}")
# MRO: D → B → C → A → object (Method Resolution Order)

# %% [markdown]
# ---
# ## ⚙️ SECTION 4: DECORATORS, GENERATORS & ADVANCED PYTHON
# ---

# %% [markdown]
# ### 📌 Decorators
#
# **What is a decorator?** A function that WRAPS another function to add extra
# behavior — WITHOUT changing the original function's code.
#
# **Real-world analogy:** Think of gift-wrapping. The gift (original function)
# stays the same, but the wrapping (decorator) adds something extra around it
# — like logging, timing, or permission checks.
#
# **How does it work?**
# 1. Decorator takes a function as input
# 2. Creates a new "wrapper" function that does something before/after
# 3. Returns the wrapper (which replaces the original function)
#
# **`@decorator` syntax** is just shorthand for: `my_func = decorator(my_func)`
#
# **Common real-world uses:** Logging, authentication, rate-limiting,
# caching results, measuring execution time.

# %%
import time

# Example 1: Timer decorator (very practical!)
def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"  ⏱ {func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper

# Example 2: Logger decorator
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"  📝 Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"  📝 {func.__name__} returned {result}")
        return result
    return wrapper

@timer
@logger
def slow_add(a, b):
    time.sleep(0.1)  # simulate slow operation
    return a + b

print("Calling slow_add(3, 5):")
result = slow_add(3, 5)
print(f"  Result: {result}")

# %% [markdown]
# ### 📌 Decorator with Arguments
#
# **What's different?** A regular decorator takes just the function.
# But what if you want `@repeat(times=3)`? Now the decorator ITSELF needs arguments.
# Solution: Add ONE more layer of nesting — a function that RETURNS a decorator.
# Outer function takes the arguments → returns a decorator → which wraps the function.

# %%
def repeat(times):
    """Decorator that repeats a function N times"""
    def decorator(func):
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def greet(name):
    print(f"  Hello, {name}!")

greet("TCS Interviewer")

# %% [markdown]
# ### 📌 Generators (Lazy Evaluation)
#
# **What is a generator?** A special function that produces values ONE AT A TIME
# instead of returning everything at once. It uses `yield` instead of `return`.
#
# **How is it different from a normal function?**
# - Normal function: Runs, returns result, DIES. All data in memory.
# - Generator: Runs, PAUSES at `yield`, gives you one value. When you ask for
#   the next value, it RESUMES from where it paused. Uses almost no memory!
#
# **When to use?** When dealing with HUGE data (millions of rows, large files).
# Instead of loading everything into memory (crash!), process one item at a time.
#
# **`next(gen)`** gets the next value. A `for` loop calls `next()` automatically.

# %%
# Generator function - uses 'yield' instead of 'return'
def countdown(n):
    print(f"  Starting countdown from {n}")
    while n > 0:
        yield n      # Pauses here, returns value
        n -= 1       # Resumes here on next call
    print("  Blast off! 🚀")

print("--- Generator Demo ---")
gen = countdown(5)
print(f"  next(): {next(gen)}")  # 5
print(f"  next(): {next(gen)}")  # 4
print(f"  next(): {next(gen)}")  # 3

# Use in for loop (consumes remaining values)
print("  Remaining:")
for val in gen:
    print(f"    {val}")

# %% [markdown]
# ### 📌 Generator vs List - Memory Comparison

# %%
import sys

# List - stores ALL values in memory
list_comp = [x**2 for x in range(10000)]
print(f"List size: {sys.getsizeof(list_comp):,} bytes")

# Generator - stores NOTHING, calculates on demand
gen_exp = (x**2 for x in range(10000))
print(f"Generator size: {sys.getsizeof(gen_exp):,} bytes")

# Generator is ~100x smaller in memory!
# Use generators when processing large files, streams, or big datasets

# %% [markdown]
# ### 📌 Practical Generator: Reading Large File Line by Line

# %%
def read_large_file(filepath):
    """Memory-efficient file reading - processes one line at a time"""
    with open(filepath, 'r') as f:
        for line in f:
            yield line.strip()

# Usage (conceptual - file doesn't exist):
# for line in read_large_file("huge_10gb_file.csv"):
#     process(line)  # Only 1 line in memory at a time!

print("Generator for file reading is defined.")
print("Key point: Only 1 line is in memory at any time, not the entire file!")

# %% [markdown]
# ### 📌 Context Managers (with statement)
#
# **What problem does it solve?** When you open a file/database/network connection,
# you MUST close it when done — even if an error happens. Forgetting to close
# causes resource leaks (memory, file handles, DB connections pile up).
#
# **The `with` statement** handles this automatically:
# `with open("file.txt") as f:` → file is GUARANTEED to close when the block ends.
#
# **How does it work?**
# - `__enter__` → runs when entering the `with` block (setup: open file, start timer)
# - `__exit__` → runs when LEAVING the `with` block — even if there's an error! (cleanup)

# %%
# Custom context manager using class
class Timer:
    """Context manager to time a code block"""
    def __enter__(self):
        self.start = time.time()
        print("  ⏱ Timer started...")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.time() - self.start
        print(f"  ⏱ Timer stopped. Elapsed: {self.elapsed:.4f}s")
        return False  # Don't suppress exceptions

# Usage
with Timer():
    total = sum(range(1000000))
    print(f"  Sum computed: {total}")

# %% [markdown]
# ### 📌 Context Manager using contextlib

# %%
from contextlib import contextmanager

@contextmanager
def managed_resource(name):
    print(f"  Opening {name}...")
    try:
        yield name  # Code inside 'with' block runs here
    finally:
        print(f"  Closing {name}...")

with managed_resource("Database Connection") as resource:
    print(f"  Working with: {resource}")

# %% [markdown]
# ### 📌 deepcopy vs copy (Shallow vs Deep)
#
# **The problem:** When you copy a list that CONTAINS other lists (nested),
# a regular copy only copies the OUTER structure. The inner lists are still SHARED.
#
# **Analogy:**
# - **Shallow copy** = Photocopying a folder of documents. You get a new folder,
#   but the documents inside are the SAME originals. Change a document → both folders affected.
# - **Deep copy** = Photocopying the folder AND every document inside it.
#   Completely independent. Change anything → only YOUR copy is affected.
#
# **When does this matter?** Whenever you have nested/complex data structures
# and need a truly independent copy.

# %%
import copy

original = [[1, 2], [3, 4], [5, 6]]
print(f"Original: {original}")

# Shallow copy - new outer list, SAME inner lists
shallow = copy.copy(original)

# Deep copy - completely independent
deep = copy.deepcopy(original)

# Modify original's inner list
original[0].append(99)
print(f"\nAfter original[0].append(99):")
print(f"  Original: {original}")    # [[1, 2, 99], [3, 4], [5, 6]]
print(f"  Shallow:  {shallow}")     # [[1, 2, 99], [3, 4], [5, 6]] ← CHANGED!
print(f"  Deep:     {deep}")        # [[1, 2], [3, 4], [5, 6]]     ← NOT changed!

# %% [markdown]
# ### 📌 GIL (Global Interpreter Lock)
# 
# **What is GIL?** A mutex in CPython that allows only ONE thread to execute 
# Python bytecode at a time, even on multi-core CPUs.
# 
# **Impact:**
# - CPU-bound tasks: Use `multiprocessing` (bypasses GIL)
# - I/O-bound tasks: Use `threading` (GIL released during I/O waits)

# %%
# I/O bound → threading works fine
from threading import Thread

def download_file(url):
    print(f"  Downloading {url}...")
    time.sleep(0.1)  # Simulating I/O
    print(f"  Done: {url}")

threads = [Thread(target=download_file, args=(f"file_{i}.txt",)) for i in range(3)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print("All downloads complete!")

# %% [markdown]
# ### 📌 `==` vs `is` (Value vs Identity)
#
# **Simple rule:**
# - `==` asks: "Do these have the SAME VALUE?" (content comparison)
# - `is` asks: "Are these the EXACT SAME OBJECT in memory?" (identity comparison)
#
# **Analogy:** Two identical-looking cars parked outside.
# - `car1 == car2` → True (same model, same color, same features)
# - `car1 is car2` → False (they're two DIFFERENT cars!)
#
# **When to use `is`?** Almost only for `None` checks: `if x is None:`

# %%
a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a == b: {a == b}")   # True  - same VALUE
print(f"a is b: {a is b}")   # False - DIFFERENT objects in memory
print(f"a is c: {a is c}")   # True  - SAME object (c = a)

print(f"\nid(a): {id(a)}")
print(f"id(b): {id(b)}")     # Different from a
print(f"id(c): {id(c)}")     # Same as a

# Special case: Python caches small integers (-5 to 256)
x = 256
y = 256
print(f"\nx is y (256): {x is y}")  # True - cached!

# %% [markdown]
# ### 📌 Comprehension Cheatsheet

# %%
# List comprehension
squares = [x**2 for x in range(10)]

# Dict comprehension
square_dict = {x: x**2 for x in range(5)}

# Set comprehension
unique_remainders = {x % 3 for x in range(10)}

# Generator expression (lazy, no brackets)
gen = (x**2 for x in range(10))

# Nested with condition
even_squares = [x**2 for x in range(20) if x % 2 == 0]

# Ternary in comprehension
labels = ["even" if x % 2 == 0 else "odd" for x in range(5)]

print(f"List:   {squares}")
print(f"Dict:   {square_dict}")
print(f"Set:    {unique_remainders}")
print(f"Gen:    {list(gen)}")
print(f"Filter: {even_squares}")
print(f"Labels: {labels}")

# %% [markdown]
# ---
# ## 🤖 SECTION 5: GenAI / LLM CONCEPTS
# ---

# %% [markdown]
# ### 📌 Key GenAI Terms You MUST Know
# 
# | Term | Simple Explanation |
# |------|-------------------|
# | **LLM** | Large Language Model — neural network trained on massive text (GPT, Gemini, LLaMA) |
# | **Transformer** | Architecture behind LLMs; uses "attention" to understand word relationships |
# | **Attention** | Allows model to focus on relevant input parts when generating output |
# | **Fine-tuning** | Further training a pre-trained model on your specific data |
# | **LoRA** | Low-Rank Adaptation — efficient fine-tuning, trains only small adapter layers |
# | **RAG** | Retrieval-Augmented Generation — fetch relevant docs BEFORE generating answer |
# | **Embedding** | Converting text to numerical vectors for similarity comparison |
# | **Vector DB** | Database for storing & searching embeddings (FAISS, Pinecone, ChromaDB) |
# | **Prompt Engineering** | Crafting input prompts to get better LLM outputs |
# | **Hallucination** | When LLM generates false/fabricated information |
# | **Token** | Smallest text unit processed by LLM (~4 chars = 1 token) |
# | **Temperature** | Controls randomness: 0 = deterministic, 1 = creative |
# | **Context Window** | Max tokens an LLM can process at once |

# %% [markdown]
# ### 📌 RAG Architecture (Most Asked in GenAI Interviews!)
# 
# ```
# ┌─────────────┐    ┌──────────────┐    ┌────────────────┐
# │  Documents  │───▶│  Chunking    │───▶│  Embedding     │
# │  (PDF, Web) │    │  (Split text)│    │  (Text→Vector) │
# └─────────────┘    └──────────────┘    └───────┬────────┘
#                                                │
#                                                ▼
# ┌─────────────┐    ┌──────────────┐    ┌────────────────┐
# │  LLM Answer │◀───│  Prompt +    │◀───│  Vector Store  │
# │  (Response) │    │  Context     │    │  (FAISS, etc)  │
# └─────────────┘    └──────────────┘    └────────────────┘
#                          ▲
#                          │
#                    ┌─────┴──────┐
#                    │ User Query │
#                    └────────────┘
# ```
# 
# **Steps:**
# 1. **Load** documents → **Chunk** into smaller pieces
# 2. **Embed** chunks into vectors → Store in **Vector DB**
# 3. User asks question → **Embed** the question
# 4. **Retrieve** top-K similar chunks from Vector DB
# 5. **Combine** retrieved chunks + question in prompt
# 6. Send to **LLM** → Get grounded answer

# %% [markdown]
# ### 📌 RAG vs Fine-tuning
# 
# | Aspect | RAG | Fine-tuning |
# |--------|-----|-------------|
# | **When** | Dynamic/private data, need real-time info | Change model behavior/style |
# | **Cost** | Lower (no training needed) | Higher (GPU training required) |
# | **Data freshness** | Always up-to-date | Frozen at training time |
# | **Hallucination** | Lower (grounded in docs) | Can still hallucinate |
# | **Setup** | Easier, modular | Complex, needs labeled data |

# %% [markdown]
# ### 📌 LangChain Basics (Conceptual Code)

# %%
# NOTE: This code is conceptual - requires actual API keys to run
# But you MUST know how to explain this in the interview!

print("""
=== RAG Pipeline Code (LangChain) ===

from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.text_splitter import RecursiveCharacterTextSplitter

# Step 1: Load and chunk documents
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(documents)

# Step 2: Create embeddings and vector store
vectorstore = FAISS.from_documents(chunks, OpenAIEmbeddings())
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# Step 3: Create the QA chain
llm = ChatOpenAI(model_name="gpt-4o", temperature=0)
qa_chain = RetrievalQA.from_chain_type(llm, retriever=retriever)

# Step 4: Ask a question
response = qa_chain.invoke("What is the leave policy?")
print(response)
""")

# %% [markdown]
# ### 📌 GenAI Interview Q&A

# %%
print("""
═══════════════════════════════════════════════════════════════
            GenAI INTERVIEW QUESTIONS & ANSWERS
═══════════════════════════════════════════════════════════════

Q: What is the difference between GPT and BERT?
A: GPT is AUTOREGRESSIVE (predicts next token, left-to-right).
   BERT is BIDIRECTIONAL (understands context from both sides).
   GPT → better for generation. BERT → better for classification.

───────────────────────────────────────────────────────────────

Q: How do you reduce hallucinations?
A: 1. Use RAG to ground responses in real documents
   2. Set temperature = 0 for factual tasks
   3. Add instructions: "Only answer from the given context"
   4. Use structured output (JSON mode)
   5. Implement guardrails to validate outputs

───────────────────────────────────────────────────────────────

Q: What are Vector Embeddings?
A: Numerical representations of text in high-dimensional space.
   Similar texts have similar vectors (close distance).
   Used for semantic search — finding by MEANING, not keywords.

───────────────────────────────────────────────────────────────

Q: What is chunking and why is it important?
A: Splitting large docs into smaller pieces. Important because:
   1. LLMs have limited context windows
   2. Smaller chunks give more precise retrieval
   3. Embeddings work better on focused text

───────────────────────────────────────────────────────────────

Q: What is the difference between Semantic Search and Keyword Search?
A: Keyword Search: Exact word matching (like SQL LIKE)
   Semantic Search: Meaning-based (converts to vectors, finds similar)
   Example: "automobile" would match "car" in semantic, not keyword.

───────────────────────────────────────────────────────────────

Q: What vector databases do you know?
A: FAISS (Facebook, open-source, in-memory)
   Pinecone (managed cloud service)
   ChromaDB (open-source, easy to use)
   Weaviate (open-source, hybrid search)
   Milvus (open-source, scalable)

───────────────────────────────────────────────────────────────

Q: What is LangChain?
A: A Python framework for building LLM-powered applications.
   Key components:
   - Chains: Link multiple LLM calls together
   - Agents: LLMs that can use tools (search, calculator, etc.)
   - Memory: Maintain conversation history
   - Retrievers: Fetch relevant documents for RAG

───────────────────────────────────────────────────────────────

Q: What is Prompt Engineering?
A: Crafting effective prompts to get better LLM outputs.
   Techniques:
   - Zero-shot: Just ask the question
   - Few-shot: Provide examples in the prompt
   - Chain-of-thought: Ask to "think step by step"
   - System prompts: Set the role/persona

═══════════════════════════════════════════════════════════════
""")

# %% [markdown]
# ---
# ## 📝 SECTION 6: THEORY QUICK-FIRE ANSWERS
# ---

# %%
print("""
═══════════════════════════════════════════════════════════════
         PYTHON THEORY - QUICK FIRE ANSWERS
═══════════════════════════════════════════════════════════════

Q: Is Python compiled or interpreted?
A: INTERPRETED — but first compiles to bytecode (.pyc),
   which runs on the Python Virtual Machine (PVM).

Q: What is PEP 8?
A: Official Python style guide.
   - 4-space indentation
   - snake_case for variables/functions
   - CamelCase for classes
   - Max 79 chars per line

Q: What are namespaces? (LEGB Rule)
A: L = Local (inside current function)
   E = Enclosing (outer function)
   G = Global (module level)
   B = Built-in (Python built-ins)

Q: What is __init__.py?
A: Makes a directory a Python package. Can be empty.

Q: append() vs extend()?
A: append([4,5]) → [1,2,3,[4,5]]  (adds as ONE element)
   extend([4,5]) → [1,2,3,4,5]    (adds EACH element)

Q: What is a virtual environment?
A: Isolated Python environment with its own dependencies.
   python -m venv myenv
   Prevents dependency conflicts between projects.

Q: What is __name__ == "__main__"?
A: Runs code only when file is executed directly,
   NOT when imported as a module.

Q: What is monkey patching?
A: Dynamically modifying a class/module at runtime.

Q: What are *args and **kwargs?
A: *args = tuple of positional arguments
   **kwargs = dict of keyword arguments
   Used to accept variable number of arguments.

Q: Difference between list and tuple?
A: List: mutable, uses [], slightly slower
   Tuple: immutable, uses (), faster, can be dict key

Q: What is a lambda function?
A: Anonymous (unnamed) function. One expression only.
   Example: square = lambda x: x**2

Q: What is the difference between == and is?
A: == checks VALUE equality
   is checks IDENTITY (same object in memory)

═══════════════════════════════════════════════════════════════
""")

# %% [markdown]
# ---
# ## 🎤 SECTION 7: HR & BEHAVIORAL QUESTIONS
# ---

# %%
print("""
═══════════════════════════════════════════════════════════════
           HR & BEHAVIORAL QUESTIONS FOR TCS
═══════════════════════════════════════════════════════════════

Q: "Tell me about yourself" (90-second answer!)
A: "I'm [Name], a Python developer with 3 years of experience
   in [your domain]. I've worked on [key project/tech].
   I'm interested in GenAI and have been exploring RAG/LangChain.
   I'm looking for a challenging role at TCS to apply my skills."

───────────────────────────────────────────────────────────────

Q: "Why TCS?"
A: "TCS is a global leader in IT with strong focus on innovation,
   especially in GenAI. I'm impressed by TCS's AI investments
   and the opportunity to work on large-scale projects."

───────────────────────────────────────────────────────────────

Q: "Why are you leaving your current company?"
A: Focus on GROWTH, not negativity:
   "I'm looking for more exposure to cutting-edge tech like
   GenAI. TCS's scale and client base provide that opportunity."

───────────────────────────────────────────────────────────────

Q: "What is your expected CTC?"
A: For 3 yrs Python/GenAI in Chennai: 8-12 LPA range
   Say: "I'm open to a competitive offer based on the role."

───────────────────────────────────────────────────────────────

Q: "Are you comfortable with shifts/relocation?"
A: Say YES if you are. This matters for TCS.

───────────────────────────────────────────────────────────────

Q: "What is your biggest strength?"
A: "I'm a quick learner who adapts to new technologies fast.
   For example, I recently picked up [GenAI/LangChain/etc.]
   and built [a project/POC] within [timeframe]."

───────────────────────────────────────────────────────────────

Q: "What is your biggest weakness?"
A: Pick something real but not critical:
   "I sometimes spend too much time optimizing code.
   I've learned to balance perfection with delivery deadlines."

═══════════════════════════════════════════════════════════════

⚡ LAST MINUTE CHECKLIST:
  ✅ Updated resume (3 copies)
  ✅ ID proof (Aadhar/PAN)
  ✅ Current & previous payslips
  ✅ Offer/Relieving letters
  ✅ Business formals
  ✅ Arrive 30 minutes early
  ✅ Think aloud during coding
  ✅ Handle edge cases (empty input, zero, negative)
  ✅ Don't bluff — say "I'm not sure, but I think..."
  ✅ Ask questions at the end (team, project, tech stack)

═══════════════════════════════════════════════════════════════
                    GOOD LUCK! 🚀
═══════════════════════════════════════════════════════════════
""")
