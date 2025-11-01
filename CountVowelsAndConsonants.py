sentence = input("Enter a sentence: ")
sentence = sentence.replace(" ","")
vowel = 'aeiou'
vowel_count = 0
consonants_count = 0

for i in range(len(sentence)):
    if sentence[i] in vowel:
        vowel_count += 1
    else:
        consonants_count += 1

print(f"Vowel: {vowel_count}")
print(f"Consonants Count: {consonants_count}")
