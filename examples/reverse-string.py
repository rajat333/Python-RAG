str = "My Name is ChatGPT"
reversed_str = str[::-1]
print(reversed_str)

# Reverse each word in the string
words = str.split()
print(words)
reversed_words = [word[::-1] for word in words]
reversed_words_str = ' '.join(reversed_words)
print(reversed_words_str)

# String operations
# Convert to uppercase
uppercase_str = str.upper()
print(uppercase_str)

# Convert to lowercase
lowercase_str = str.lower()
print(lowercase_str)

# String Puzzle: Count the number of vowels in the string
vowels = 'aeiouAEIOU'
vowel_count = sum(1 for char in str if char in vowels)
print("Number of vowels in the string:", vowel_count)   

# String Puzzle: Count the number of consonants in the string  
consonants = 'bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ'
consonant_count = sum(1 for char in str if char in consonants)
print("Number of consonants in the string:", consonant_count)

# String Puzzle: Count the number of words in the string
word_count = len(words)
print("Number of words in the string:", word_count)

# String Puzzle: Count the number of characters in the string
char_count = len(str)
print("Number of characters in the string:", char_count)

# String Puzzle: Count the number of spaces in the string
space_count = str.count(' ')
print("Number of spaces in the string:", space_count)

# String Puzzle: Count the number of special characters in the string
special_characters = '!@#$%^&*()_+-=[]{}|;:\'",.<>?/`~'
special_char_count = sum(1 for char in str if char in special_characters)
print("Number of special characters in the string:", special_char_count)

# String Puzzle: Count the number of digits in the string
digits = '0123456789'
digit_count = sum(1 for char in str if char in digits)
print("Number of digits in the string:", digit_count)

# Find the 

