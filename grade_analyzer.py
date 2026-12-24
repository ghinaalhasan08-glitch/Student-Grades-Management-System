number_of_students=0
total_passed_count= 0
failed_count= 0
total_grade=0 
excellent_count=0
very_good_count=0
good_count= 0 
satisfactory_count =0
highest_grade=None
lowest_grade=None
while True:
    try:
        number_of_students = int(input("Enter students number:"))
        if number_of_students >0:
            break
        else:
            print("Enter a number bigger than 0")

    except ValueError:
        print("Invalid number, try again!")
for i in range(number_of_students):
    while True:
        try:
            grade = float(input("Enter students mark :"))
            if 0<= grade <=100:
               break
            else:
                print("Enter a number between 0 and 100")
        except ValueError:
            print("Invalid number, try again!")
    total_grade= total_grade+ grade
    if grade>=90:
        print("excellent")
        excellent_count= excellent_count +1
        total_passed_count +=1
    elif 80<= grade < 90:
        print("very good")
        very_good_count= very_good_count +1
        total_passed_count +=1
    elif 70<= grade < 80:
        print("good")
        good_count= good_count +1
        total_passed_count +=1
    elif 50<= grade < 70:
        print("pass")
        satisfactory_count= satisfactory_count +1
        total_passed_count +=1
    elif grade < 50:
        print("fail")
        failed_count= failed_count+ 1
    if highest_grade is None or grade > highest_grade:
        highest_grade= grade 
       
    if lowest_grade is None or grade < lowest_grade:
        lowest_grade= grade 
average = total_grade / number_of_students
pass_percentage= (total_passed_count / number_of_students)*100
failed_percentage= (failed_count/ number_of_students)*100
print("Number of students :", number_of_students)
print("Number of passed students :", total_passed_count)
print("Number of failed students :", failed_count)
print("excellent :", excellent_count)
print("very good :", very_good_count)
print("good :", good_count)
print("Pass :", satisfactory_count)
print("total :", format(total_grade, ".2f"))
print("average :",format(average, ".2f"))
print("Passed Percentage :", format(pass_percentage, ".2f"))
print("Failed percentage :", format(failed_percentage,".2f"))
print("The highest grade is :", format(highest_grade, ".2f"))
print("The lowest grade is :", format(lowest_grade, ".2f"))
