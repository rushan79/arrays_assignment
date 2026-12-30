# # Ask the user for the total bill amount (e.g., 50).
# bill = float(input("Enter your bill amount :"))
# enter_tip_amount = int(input("What percentage of bill would you like to leave as tip:"))
# tip = bill * (enter_tip_amount /100)
# total_amount = bill + tip 
# print("Your total amount to pay is:",total_amount)
# print("Thank you for coming")

# # Ask the user for their age.
# # If they are 18 or older, print: "Welcome to the club."
# # If they are under 18, calculate how many years they have left until they turn 18, and print: "Sorry, come back in [X] years!"
# a = int(input("What is your age:"))
# if a >=18:
#     print("welcome to the club")
# else:
#     rem_age = 18 - a
#     print("Sorry,come back in",rem_age,"years kiddo")



# # Ask the user to input a word or short sentence.
# # Create a variable to keep track of the vowel count (starting at 0).
# # Use a loop to check every single letter in their input. If the letter is a vowel (a, e, i, o, u), add 1 to your count.
# # Print the final number of vowels.
# sentence = input("Enter a string :")
# v_count = 0
# vowels = "aeiouAEIOU"
# for i in sentence:
#     if i in vowels:
#         v_count +=1
# print ("There are",v_count,"vowels in the string") 


## Goal: Combine loops, modulo (%), and conditional logic.
## Write a loop that prints the numbers from 1 to 20.
## But: If the number is a multiple of 3, print "Fizz" instead of the number.
## If the number is a multiple of 5, print "Buzz".
## If the number is a multiple of both 3 and 5 (like 15), print "FizzBuzz".
    
for n in range(1,21):
    if n%3 == 0 and n%5 == 0:
        print("fizzbuzz")
    elif n%3 ==0 :
        print("fizz")
    elif n%5 == 0:
        print("buzz")
    else:
        print(n) 