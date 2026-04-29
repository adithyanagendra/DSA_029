#program to find the smallest word lexcographically from the given list of words
words=input("enter the words :").split()
min_word=words[0]
for word in words:
    min_words=word
print("smallest word is:" ,min_word) 