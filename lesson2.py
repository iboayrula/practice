# =====================================================================
#  LESSON 2: Lists, loops and dictionaries
# =====================================================================
#  Same as before:
#    - Read the explanation, then do the TASK (fill in each ___ or replace "pass").
#    - Save (Ctrl + S) and run:   python lesson2.py
#    - The checks at the bottom say PASS or NOT YET.
#    - Stuck for 10 minutes? Ask Claude for a HINT, with the task number.
# =====================================================================

___ = None   # makes the blanks harmless until you fill them in. Don't delete.


# ---------------------------------------------------------------------
#  PART 1: LISTS  (several values in one box)
# ---------------------------------------------------------------------
#  A list holds several values, in order, inside SQUARE brackets [ ],
#  separated by commas:
#
#      cities = ["Sofia", "Silistra", "Varna"]
#      ages = [12, 25, 70]
#
#  Each item has a position number called an INDEX. Counting starts at 0!
#
#      cities[0]   ->  "Sofia"      (the first item)
#      cities[1]   ->  "Silistra"   (the second item)
#      cities[-1]  ->  "Varna"      (-1 means the LAST item)
#
#  len() tells you how many items there are:
#      len(cities) ->  3
#
#  .append() adds an item to the end:
#      cities.append("Plovdiv")   ->  ["Sofia", "Silistra", "Varna", "Plovdiv"]
#
#  New bracket to remember:  [ ]  = a list.

# TASK 1: Make a list called foods with any 3 foods you like (text, so quotes!).
foods = ["Pineapple" , "Watermellon", "Apple"]

# TASK 2: Return the FIRST item of whatever list is passed in.
#   first_item(["a", "b", "c"]) -> "a"
def first_item(items):
    return items[0]


# TASK 3: Return HOW MANY items are in the list.
#   count_items(["a", "b", "c"]) -> 3
def count_items(items):
    return len (items)


# ---------------------------------------------------------------------
#  PART 2: LOOPS  (do something for EACH item)
# ---------------------------------------------------------------------
#  A "for" loop runs the indented lines once for every item in a list:
#
#      for city in ["Sofia", "Silistra", "Varna"]:
#          print(f"I like {city}")
#
#  prints:
#      I like Sofia
#      I like Silistra
#      I like Varna
#
#  Read it as: "for each city in this list, do the indented part".
#  "city" is a name YOU choose; each time round it holds the next item.
#  Same rule as if/def: the line ends with a colon, the body is indented.
#
#  A very common pattern: start a total at 0, then add to it in the loop.
#
#      total = 0
#      for price in [2, 3, 5]:
#          total = total + price      # 0+2=2, then 2+3=5, then 5+5=10
#      # after the loop, total is 10

# TASK 4: Add up all the numbers in a list. Fill in the two blanks.
#   add_all([2, 3, 5]) -> 10
def add_all(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total


# TASK 5: Count how many people are adults (18 or older).
#   This mixes a loop with an if from lesson 1. Fill in the blanks.
#   count_adults([12, 25, 70, 17]) -> 2
def count_adults(ages):
    count = 0
    for age in ages:
        if age >= 18:
            count = count + 1
    return count
        


# ---------------------------------------------------------------------
#  PART 3: DICTIONARIES  (labelled values)
# ---------------------------------------------------------------------
#  A list finds things by POSITION (0, 1, 2...).
#  A dictionary finds things by a LABEL, called a "key".
#  It uses CURLY braces { }, with  "key": value  pairs:
#
#      person = {"name": "Ibo", "city": "Silistra", "age": 37}
#
#      person["name"]   ->  "Ibo"
#      person["age"]    ->  37
#
#  Think of it like a form: the key is the field label, the value is what's
#  written in the field.
#
#  Using a dictionary value inside an f-string: use SINGLE quotes for the key,
#  because the f-string itself already uses double quotes:
#      f"Hi {person['name']}"   ->  "Hi Ibo"
#
#  Why this matters for you: AI APIs (like Gemini in your chat app) send their
#  answers back as dictionaries and lists packed inside each other.

# TASK 6: Make a dictionary called me with three keys:
#   "name" (your name), "city" (your city) and "job" (your job).
#me = 
me= {"name":"Ibo" , "city": "Silistra" , "job":"PM"}


# TASK 7: Return a sentence about a person dictionary.
#   describe({"name": "Ada", "city": "London", "job": "mathematician"})
#   -> "Ada from London works as a mathematician."
def describe(person):
    return f"{person['name']} from {person['city']} works as a {person['job']}."


# TASK 8 (challenge): Real AI-style data!
#   This is a simplified version of what Gemini sent back to your chat app:
#
#      reply = {
#          "model": "gemini",
#          "candidates": [
#              {"text": "Hello! How can I help?"}
#          ]
#      }
#
#   Return the answer text from a reply shaped like that.
#   Work from the outside in, one step at a time:
#      reply["candidates"]         -> the LIST
#      reply["candidates"][0]      -> the first item: a dictionary
#      ...and then which key?
def get_answer(reply):
    return reply ["candidates"] [0] ["text"]
    pass
   



# =====================================================================
#  CHECKS: don't edit below this line.
# =====================================================================
def check(task, test):
    try:
        ok = test()
    except Exception as error:
        print(f"  Task {task}: NOT YET  ({type(error).__name__}: {error})")
        return False
    print(f"  Task {task}: {'PASS' if ok else 'NOT YET'}")
    return ok


print("\n--- Lesson 2 checks ---")
results = [
    check(1, lambda: isinstance(foods, list) and len(foods) == 3
                     and all(isinstance(f, str) and f for f in foods)),
    check(2, lambda: first_item(["a", "b", "c"]) == "a" and first_item([5, 6]) == 5),
    check(3, lambda: count_items(["a", "b", "c"]) == 3 and count_items([]) == 0),
    check(4, lambda: add_all([2, 3, 5]) == 10 and add_all([]) == 0 and add_all([7]) == 7),
    check(5, lambda: count_adults([12, 25, 70, 17]) == 2 and count_adults([18]) == 1
                     and count_adults([]) == 0),
    check(6, lambda: isinstance(me, dict)
                     and all(isinstance(me.get(k), str) and me.get(k) for k in ("name", "city", "job"))),
    check(7, lambda: describe({"name": "Ada", "city": "London", "job": "mathematician"})
                     == "Ada from London works as a mathematician."
                     and describe({"name": "Ibo", "city": "Silistra", "job": "PM"})
                     == "Ibo from Silistra works as a PM."),
    check(8, lambda: get_answer({"model": "gemini", "candidates": [{"text": "Hello! How can I help?"}]})
                     == "Hello! How can I help?"
                     and get_answer({"candidates": [{"text": "Hi"}]}) == "Hi"),
]
print(f"\n{sum(results)} of {len(results)} tasks done.")
if all(results):
    print("All done! Commit and push, then tell Claude you finished lesson 2.")
