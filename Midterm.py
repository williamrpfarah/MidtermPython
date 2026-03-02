#Birthday Question
def days_since_birthday(birthday):
    """
    Calculates how many days have passed since birthday
    :param birthday: birthday in format DD-MM-YYYY
    :return: number of days as int
    """
    year = int(birthday[6:10])
    current_year = 2026

    years_passed = current_year - year - 1
    days = years_passed * 365

    return days

print(days_since_birthday("20-12-2005"))

#Fill In what the code prints
import datetime

a = 7
b = 2
today = datetime.datetime.today()
day_of_week = today.weekday()
month_of_year = today.month
a = a + day_of_week
b += month_of_year

print(a)
print(b)
c = a + b
print(c)
d = "xyz" * (c // 3)
print(d)

#Mutable and Un Mutable Examples:
# Strings are imutable
s = "Hello"
print(s[0])    # we can READ the first character
try:
    s[0] = "J"
except:
    print("ERROR: strings are immutable, you cannot change them")

# the only way to "change" a string is to build a brand new one
s = "Hello"
s2 = "J" + s[1:]   # creates a completely new string "Jello"
print(s)            # s is still "Hello" - unchanged
print(s2)           # s2 is "Jello" - a new string


# LISTS ARE MUTABLE
lst = ["Hello", "World", "Python"]
print(lst[0])       # we can read the first element
lst[0] = "Goodbye"  # we can change it directly
print(lst)          # ["Goodbye", "World", "Python"] - same list, changed

#Removing random numbers code
import random

random_numbers = []
for i in range(10):
    random_numbers.append(random.randint(1, 100))

# iterate over the list using range and len so we can modify by index
for i in range(len(random_numbers)):
    if random_numbers[i] > 50:
        # replace numbers greater than 50 with a random number between 20 and 30
        random_numbers[i] = random.randint(20, 30)
    elif random_numbers[i] < 50:
        # replace numbers lower than 50 with "XX"
        random_numbers[i] = "XX"

print(random_numbers)

#URL Question
def is_valid_url(url):
    """
    checks if a url is valid or not
    :param url: the url to check in string format
    :return: True if valid, False if not
    """
    # rule 1: must start with http:// or https://
    if not url.startswith("http://") and not url.startswith("https://"):
        return False

    # rule 2: must have no spaces
    if " " in url:
        return False

    # rule 3: must have a dot somewhere after the ://
    if url.startswith("http://"):
        rest = url[7:]   # everything after http://
    else:
        rest = url[8:]   # everything after https://

    # rule 4: must have text before the dot
    if "." not in rest:
        return False

    # rule 5: must have text before AND after the dot
    dot_position = rest.find(".")
    if dot_position == 0:
        return False

    # rule 6: must have something after the dot
    if dot_position == len(rest) - 1:
        return False

    return True


# testing the function
print(is_valid_url("https://www.google.com"))   # True
print(is_valid_url("http://yahoo.com"))          # True
print(is_valid_url("www.google.com"))            # False - no http
print(is_valid_url("https://"))                  # False - nothing after
print(is_valid_url("https://google"))            # False - no dot
print(is_valid_url("https://.com"))              # False - nothing before dot
print(is_valid_url("https://google."))           # False - nothing after dot
print(is_valid_url("https://go ogle.com"))       # False - has a space

#Text filename as parameter:
import requests

def download_book(url):
    """
    download a book given a url
    :param url: the url containing the book
    :return: None
    """
    response = requests.get(url)
    print(response.status_code)
    with open('book.txt', 'w', encoding="utf-8") as f:
        f.write(response.text)

download_book("https://www.gutenberg.org/cache/epub/1342/pg1342.txt")


def find_longest_un_word(filename):
    """
    finds the longest word starting with 'un' in a text file
    :param filename: the name of the text file to search
    :return: the longest word starting with 'un'
    """
    longest_word = ""
    special = ".,?:!;\"'()[]{}-"

    with open(filename, encoding="utf-8") as f:
        for line in f:
            # remove special characters from the line
            for c in special:
                line = line.replace(c, "")
            # split the line into individual words
            words = line.split()
            for word in words:
                # check if word starts with "un" and is longer than current longest
                if word.lower().startswith("un") and len(word) > len(longest_word):
                    longest_word = word

    return longest_word

print(find_longest_un_word("book.txt"))

#What does the following code print?
print(8 // 3 + 2 * 4)

#What will be the value of "a" at the end of the code:
a = 10
a = a + 2
print(a*2)
a = 19
print(a+3)
a = a // 2

#Palindrome
def palindrome(word):
    if word == word[::-1]:
        return True
    else:
        return False