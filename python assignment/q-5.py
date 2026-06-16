s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if sorted(s1.lower()) == sorted(s2.lower()):
    print("Strings are Anagrams")

else:
    print("Strings are not Anagrams")
    