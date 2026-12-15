
sent=input("Enter a Sentence:")
character=len(sent)

print(f"How many character are in the abhove sentence:{character}")

words=len(sent.split())
print(f"Number of words in the sentence:{words}")

vowels = 0
for char in sent:
    if char.lower() in 'aeiou':
        vowels += 1
print(f"Number of vowels in the sentence: {vowels}")



