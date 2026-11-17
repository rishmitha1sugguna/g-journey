'''

sentence = "I Love Python and I love coding"
new_sentence = sentence.lower().split()

print(len(new_sentence))

counts = {}
counts["love"] = 'Asa'
print(counts)

counts["python"] = 1
print(counts)

counts["love"] = counts["love"] 
print(counts)

'''

'''

I'm going to a make a word counter now. SO my goal is to take any sentence, and then turn that into a countsionary that contains key value 
pairs of how many times each word appears. make an empty dict.


First we lower all letters, then we split it into a list. Then use a for loop, go through each item in the list, and then 
if that word insnt in the dict, add it and put value as 1, if its in the dict, then make value + 1. 

after loop ends

print dict.
'''

def count_words(sentence):
    

    
    words = sentence.lower().replace(",", "").replace(".","").split()
    
    counts = {}
    
    
    
    for word in words:
        
        if word in counts: 
            counts[word] = counts[word] + 1
            
        else: 
            counts[word] = 1
            
    return counts
    
    
count_words("I like This")


'''

try:
    with open("notes.txt") as f:
     text = f.read()
    print("Done")

except FileNotFoundError:
    print("The File's missing bro!")
    
finally: 
    
    print("Carring on")
    
'''

'''
def count_words_in_file(path):
    try:
        with open(path) as f:
            text = f.read()
        return count_words(text)          # use your count_words function on the text
    except FileNotFoundError:             # the error for a missing file
        print("Sorry, couldn't find", path)
        return {}        # an empty dictionary


print(count_words_in_file("notes.txt"))
print(count_words_in_file("missing.txt"))
print("Program keeps running!")
'''

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []
        
    def add_grade(self, grade):
        self.grades.append(grade)
        
    def average_grade(self):
        sum = 0
        for i in self.grades: 
            sum = i + sum
            number = len(self.grades)
            
        average = sum/number
        return average
            
        

        

s1 = Student("Rish")
s1.add_grade(70)
s1.add_grade(80)
print(s1.grades)
print(s1.average_grade())

