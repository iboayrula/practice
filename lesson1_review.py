# =====================================================================
#  LESSON 1 REVIEW: on your own this time
# =====================================================================
#  Same skills as lesson 1, new problems, and NO examples to copy.
#
#  The rules:
#    - Don't look at lesson1.py while you do this. Write from memory.
#    - Stuck? Try for 10 minutes first. Read the error message.
#    - If you ask Claude, ask for a HINT, not the answer.
#    - Run it with:   python lesson1_review.py
#
#  Wrong answers are fine. Every error you fix yourself counts double.
# =====================================================================


# TASK 1: Make two variables, city and country, with any real place.
#         Then make a variable called place that uses an f-string to read
#         like:  Sofia is in Bulgaria.     (with your own city and country)
city = "Silistra"
country = "Bulgaria"
place = f"{city} is in {country}."

# TASK 2: Write a function called double that takes one number
#         and returns it multiplied by 2.      double(4) -> 8
#         (Write the whole function yourself, including the def line.)

def double(number):
    return number *2
 

# TASK 3: Write a function called full_name that takes first and last
#         and returns them with a space between.
#         full_name("Ada", "Lovelace") -> "Ada Lovelace"

def full_name (first,last):
    return f"{first} {last}"


# TASK 4: Write a function called is_adult that takes age and returns
#         True if age is 18 or more, otherwise False.
def is_adult (age):
    if age >= 18:
        return True
    else:
        return False


# TASK 5: Write a function called ticket_price that takes age and returns:
#           5   if age is under 12
#           7   if age is 65 or more
#           10  for everyone else
def ticket_price(age):
        if age <12:
            return (5)
        
        if age >=65:
                return  (7)
        else:
            return (10)



# TASK 6: Write a function called greeting that takes hour (0 to 23):
#           "Good morning"    if hour is under 12
#           "Good afternoon"  if hour is under 18
#           "Good evening"    otherwise
def greeting (hour):
     if hour <12: 
          return "Good morning"
     if hour <18:
          return "Good afternoon"
     else:
        return "Good evening"

# TASK 7: Write a function called can_enter that takes age and has_ticket.
#         Return True only if age is 16 or more AND has_ticket is True.
def can_enter (age,has_ticket):
    if age >=16 and has_ticket is True:
        return True
    else:
        return False
    
# EXPLAIN IT (no code, write your answers as comments):
#   Q1. What does "return" do in a function?
#       A:
#   Q2. Why does "if" need a colon and indented lines under it?
#       A:
#   Q3. What's the difference between = and == ?
#       A:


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


print("\n--- Lesson 1 review checks ---")
results = [
    check(1, lambda: isinstance(city, str) and isinstance(country, str) and city and country
                     and place == f"{city} is in {country}."),
    check(2, lambda: double(4) == 8 and double(-3) == -6 and double(0) == 0),
    check(3, lambda: full_name("Ada", "Lovelace") == "Ada Lovelace"
                     and full_name("Alan", "Turing") == "Alan Turing"),
    check(4, lambda: is_adult(18) is True and is_adult(30) is True and is_adult(17) is False),
    check(5, lambda: ticket_price(5) == 5 and ticket_price(11) == 5 and ticket_price(12) == 10
                     and ticket_price(40) == 10 and ticket_price(65) == 7 and ticket_price(80) == 7),
    check(6, lambda: greeting(8) == "Good morning" and greeting(11) == "Good morning"
                     and greeting(12) == "Good afternoon" and greeting(17) == "Good afternoon"
                     and greeting(18) == "Good evening" and greeting(23) == "Good evening"),
    check(7, lambda: can_enter(16, True) is True and can_enter(30, True) is True
                     and can_enter(15, True) is False and can_enter(20, False) is False),
]
print(f"\n{sum(results)} of {len(results)} tasks done.")
if all(results):
    print("All done, on your own! Answer the EXPLAIN IT questions, then commit and push.")
