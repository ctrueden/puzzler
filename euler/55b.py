def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

def has_palindrome(n: int):
    for _ in range(50):
        s: str = str(n)
        n = int(s) + int(s[::-1])
        if is_palindrome(n): return True
    return False

bound = 10_000
palindromes = 0
for n in range(bound):
    if has_palindrome(n): palindromes += 1

print(bound - palindromes)
