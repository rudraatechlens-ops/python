# Mad LIbs story generator
#What is a Mad Libs story generator? A Mad Libs story generator is a fun and interactive game that allows users to create their own unique stories by filling in the blanks with different types of words, such as nouns, verbs, adjectives, and adverbs. The user is prompted to provide specific types of words, which are then inserted into a pre-written story template to create a humorous or unexpected narrative.

with open("story.txt", "r") as f:
  story = f.read()

words = set()
starting_word = -1
start_of_word = "<"
end_of_word = ">"

for i, word in enumerate(story):
    if word == start_of_word:
       starting_word = i

    if word == end_of_word and starting_word != -1:
       word = story[starting_word:i + 1]
       words.add(word)
       starting_word = -1

answers = {}

for word in words:
   answers[word] = input(f"Please enter a {word}: ")       

for word in words:
  story = story.replace(word, answers[word])

print(story)  