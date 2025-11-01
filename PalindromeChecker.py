word = input("Enter any word or sentence to check the word or sentence is palindrome or not: ")
word1 = word.lower()

reverserd_word = word[::-1]

def palindrome_checker():
    if word1 == reverserd_word.lower() :
        return True
    else:
        return False

print(f"Original Word: {word}")
print(f"Reversed Word: {reverserd_word}")
if palindrome_checker():
    print("Palindrome")
else:
    print("Not Palindrome.")