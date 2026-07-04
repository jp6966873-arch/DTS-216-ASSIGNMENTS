# Student Grade Classification Program
def grade_function(grade):
    if grade >= 70:
        return "A"
    elif grade >= 60:
        return "B"
    elif grade >= 50:
        return "C"
    elif grade >= 45:
        return "D"
    elif grade >= 40:
        return "E"
    else:
        return "F" 

#writing the function that holds scores for five courses, calculate the average and grade it
def grade_report(scores): #This line of code holds the five courses scores
    average = sum(scores) / len(scores) #This line of code calculates the average
    avg_grade = grade_function(average)

    print(f"Individual scores:n {scores}")
    print(f"Average Score: {average}") 
    print(f"Grade: {avg_grade}")
    return average, avg_grade

course_scores = [33,48,64,78,90]
grade_report(course_scores)
#QUESTION 1b ~ DEMONSTRATE THE USE OF LISTS,TUPLES, DICTIONARIES, AND SETS WITH EXAMPLES
#Demonstration of lists with examples
my_list = ["Tobi", "Sharon","Aderonke", "Mike"]
my_list.append("John")
print(my_list)

#Demonstration f tuples with examples
my_tuples = ("Cups", "Chairs", "Tables")
print("output for tuples", my_tuples)
#Demonstration of dictionaries with exampes
my_dict = {
    "Name": "Ibrahim John Anjola",
    "Course": "DTS 216",
    "Matric no": "DSA/2024/1068"
}
print("Output for dictionary", my_dict)
print("Accessimg a specific data", my_dict["Course"])

#Demonstration of sets with examples
set_int = {67,39,84,96,79}
print("Set:" ,set_int)
#QUESTION 1C ~ SHOW THE CONVERSION BETWEEN INT, FLOAT, AND STRING
string_val = "78"
int_val = int(string_val)
float_val = float(int_val)
str_val = str(float_val)

print("Output for String to Int", int_val, "Checking output type:", type(int_val))
print("Output for Int to float:", float_val, "Checking output type:", type(float_val))
print("Output for float back to String:", str_val, "Checking output type:", type(str_val))

#QUESTION 1D ~ IMPLEMENT A PROGRAM THAT USES LOOPS AND LOOP CONTROL STATEMENTS

for number in range(1, 100):
    is_prime = True

    for i in range(2, number):
        if number % i == 0: #This checks the number and divides each number by 1(meaning divide by 2 to 100) and if it has a remainder, then it is a prime number, else, it is not
            is_prime = False
            break
        
    if is_prime:
        print(number)