# A program that counts the letters in each word of a sentence, using map() and a lambda function.

sentence = "I completely agree with you"

# split() cuts the sentence into words; map() gives the length of each word
letters_in_words = list(map(lambda word: len(word), sentence.split()))

print(f"Text: {sentence}")
print(f"No. of letters in words: {letters_in_words}")
