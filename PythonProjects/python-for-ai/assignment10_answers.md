# part-1

ATM:
Condition: password correct
Action if True: allow access
False: deny access

Weather:
Condition: temperature < 0
True: snow warning
False: normal weather 

Game:
Condition: health == 0
True: Game Over
False: continue game 


Mobile app:
Condition: button clicked
True: perform action
False: wait

# part-2

scenario - Online course access

SC-1 :- IF account_active AND password_correct THEN allow login.
SC-2 :- If account_active AND password_incorrect Then Dont Allow the login.
SC-3 :- If Account_inactive THEN ask E-mail Confirmation.
SC-4 :- If Fee_paid THEN Give access to the course.
SC-5 :- If Recordings cannot be Played Then Ask to contact the support 

# Part 3: 

Variable fee_paid stores True/False, 
type bool,
operator ==, 
condition fee_paid == True.
# Explanation:
If we compare the variable value then we will get boolean, with the help of this the program will take decision.

#  part-4:

Definitely execute: Checking access, Check complete. 
Condition line: Adult access. Age 17 
output: Checking access / Check complete. 
Age 20: Checking access / Adult access / Check complete.

