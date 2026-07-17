def reverse(s):
    rev = ""
    for i in s:
        rev = i + rev
    
    return rev
def rev_slicing(s):

    return s[::-1]


string = "hi hellow wassup"

print(reverse(string))
print(rev_slicing(string))