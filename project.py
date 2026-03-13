name = "tanvi"

vowels = 0
consonants = 0

for i in name:
    print(i)
    
    if i in "aeiouAEIOU":
        vowels += 1
    else:
        consonants += 1

print("Number of vowels:", vowels)
print("Number of consonants:", consonants)