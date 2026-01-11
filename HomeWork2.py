text = "salam salam necesen salam yaxsıyam necesen"

words = text.split()

count = {}

for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1

max_word = ""
max_count = 0

for word, number in count.items():
    if number > max_count:
        max_count = number
        max_word = word
  
print("En cox tekrarlanan soz:", max_word)
print("Tekrarlanma sayı:", max_count)
