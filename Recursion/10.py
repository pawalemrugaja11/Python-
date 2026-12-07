def reverse(n, rev=0):
    if n == 0:
        return rev

    return reverse(n // 10, rev * 10 + n % 10)

num = 121

if num == reverse(num):
    print("Palindrome")
else:
    print("Not Palindrome")
