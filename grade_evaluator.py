myfile = open('students.txt', 'a+')
# enter function marks for 3 subjects
def get_marks():
    marks = []
    for i in range(3):

        mark = input(f"Enter marks for subject {i+1}: ")
        marks.append(int(mark))
    return marks

# main loop
while True:
    name = input("Enter student name: ")
    marks = get_marks()
    average = sum(marks) / len(marks)
    # determine grade
    grade=""
    if average >= 75:
        grade = "outstanding"
    elif average >= 60:
        grade = "pass"
    elif average >= 50:
        grade = "average"
    else:
        grade = "Fail"

        # write to file
    myfile.write(f"Name: {name}, Average: {average:.2f}, Grade: {grade}\n")

    # choose to continue or not
    cont = input("more data? (yes/no): ")
    if cont != 'yes':
        break
    
myfile.close()