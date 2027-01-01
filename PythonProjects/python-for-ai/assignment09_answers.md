Q1:What is returned by input()?
A:The 'input()' function take input from the user. When 'input()' is called, it waits for the user to type something and press Enter. The value entered by the user is returned as a string.

Q2:Why do you use float for unit price and int for quantity?
A:we use float for the unit price because prices can have decimal values (e.g: 19.99), which require floating representation to accurately capture the value. 

Q3:What happens if numeric input contains letters?
A:it will cause an error when you try to convert it to a numeric type (like int or float). For example, if the user inputs "123abc", Python will raise a ValueError because "123abc" cannot be converted to an integer.