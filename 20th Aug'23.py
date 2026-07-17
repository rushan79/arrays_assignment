# 1. Write a program to reverse a string.
def reverse_s(s):
    return s[::-1]
print(reverse_s("hello"))

# 2. Check if a string is a palindrome.
def check_palin(s):
    return s == s[::-1]
print(check_palin("hello"))

# 3. Convert a string to uppercase.
def to_upper_case(s):
    return s.upper()
print(to_upper_case("hello"))

# 4. Convert a string to lowercase.
def to_lower_case(s):
    return s.lower()
print(to_lower_case("BELL"))

# 5. Count the number of vowels in a string.
sentence = input("Enter a string :")
v_count = 0
vowels = "aeiouAEIOU"
for i in sentence:
    if i in vowels:
        v_count +=1
print ("There are",v_count,"vowels in the string") 

# 6. Count the number of consonants in a string.
sentence = input("Enter a string: ")
c_count = 0
consonants = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
for i in sentence:
    if i in consonants:
        c_count += 1
print("There are", c_count, "consonants in the string")

# 7. Remove all whitespaces from a string.
def remove_white_spaces(s):
    return s.replace(" ","")
print(remove_white_spaces("h e l l o"))

# 8. Find the length of a string without using the `len()` function.
def get_length(s):
    count = 0
    for _ in s:
        count += 1
    return count
print(get_length("hello"))  

# 9. Check if a string contains a specific word.
def contains_word(s, word):
    return word in s
print(contains_word("apple pie", "apple"))

# 10. Replace a word in a string with another word.
def replace_word(s, old_word, new_word):
    return s.replace(old_word, new_word)
print(replace_word("I like apples", "apples", "oranges"))

# 11. Count the occurrences of a word in a string.
def count_word_occurrences(s, word):
    return s.split().count(word)
print(count_word_occurrences("apple apple banana", "apple"))

# 12. Find the first occurrence of a word in a string.
def find_first_occurrence(s, word):
    return s.find(word)
print(find_first_occurrence("hello world", "world"))

# 13. Find the last occurrence of a word in a string.
def find_last_occurrence(s, word):
    return s.rfind(word)  
print(find_last_occurrence("apple banana apple", "apple"))  

#14. Split a string into a list of words.
def split_string(s):
    return s.split()
print(split_string("hello world")) 

# 15. Join a list of words into a string.
def join_words(word_list):
    return " ".join(word_list)
print(join_words(['hello', 'world']))  

# 16. Convert a string where words are separated by spaces to one where words are separated by underscores.
def spaces_to_underscores(s):
    return s.replace(" ", "_")
print(spaces_to_underscores("hello world standard")) 

# 17. Check if a string starts with a specific word or phrase.
def starts_with(s, prefix):
    return s.startswith(prefix)
print(starts_with("Python programming", "python"))  

# 19. Convert a string to title case (e.g., "hello world" to "Hello World").
def to_title_case(s):
    return s.title()
print(to_title_case("hello world")) 

# 20. Find the longest word in a string.
def find_longest_word(s):
    words = s.split()
    return max(words, key=len) if words else ""
print(find_longest_word("Find the longest elephant word"))

# 21. Find the shortest word in a string.
def find_shortest_word(s):
    words = s.split()
    return min(words,key=len) if words else ""
print(find_shortest_word("Find the shortest word"))

# 22. Reverse the order of words in a string.
def reverse_word_order(s):
    return " ".join(s.split()[::-1])
print(reverse_word_order("hello world"))

# 23. Check if a string is alphanumeric.
def if_alphanumeric(s):
    return s.isalnum()
print(if_alphanumeric("alpha9um"))

# 24. Extract all digits from a string.
def extract_digits(s):
    return "".join(i for i in s if i.isdigit() )
print(extract_digits("9do11"))

# 25. Extract all alphabets from a string.
def extract_alphabets(s):
    return "".join(i for i in s if i.isalpha() )
print(extract_alphabets("9do11"))

# 26. Count the number of uppercase letters in a string.
def count_uppercase_letters(s):
    return sum(1 for i in s if i.isupper() )
print(count_uppercase_letters("HE is a Yolo"))

# 27. Count the number of lowercase letters in a string.
def count_lowercase_letters(s):
    return sum(1 for i in s if i.islower() )
print(count_lowercase_letters("HE is a Yolo"))

# 28. Swap the case of each character in a string.
def swap_caeses(s):
    return s.swapcase()
print(swap_caeses("PYthoN"))

# 29. Remove a specific word from a string.
def remove_word(s,word_to_remove):
    sentence = s.split()
    return " ".join([word for word in sentence if word != word_to_remove])
print(remove_word("Delete this word immediately", "word"))

# 30. Check if a string is a valid email address.
def check_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))
print(check_email("test@example.com"))  
print(check_email("invalid-email.com"))
