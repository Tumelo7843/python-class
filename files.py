
# # create a file
# myfile= open('myfile.txt','w')

# # print file name
# print('name:', myfile.name)

# # check if file is closed
# print('Is closed', myfile.closed)
# # checking mode of file
# myfile= open('myfile.txt','w')
# print('mode', myfile.mode)

# # write
# myfile.write('its monday, its going to be a hectic day\n')
# myfile.write('monday motivation : do not stress friday is coming tomorrow')
# # toclose file
# myfile.close()
# print('Is closed', myfile.closed)

# # open and edit file
# myfile = open ('myfile.txt','a')
# myfile.write('\nkeep going my child')
# # close file
# myfile.close()

# # read from file
# myfile=open('myfile.txt','r+')
# text=myfile.read(200)
# print('file content\n', text)

# # assement 1
# myfile=open('hobbies.txt','w')
# myfile.write('my name is tumelo \n here are my hobbies\n')
# myfile.write('soccer\n')
# myfile.write('tennis\n')
# myfile.write('reading\n')
# myfile.write('running\n')
# myfile.write('surving through the internet\n')
# myfile.close()
# print('Is closed', myfile.closed)

# myfile=open('hobbies.txt','r+')
# text=myfile.read(200)
# print('file content\n', text)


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
