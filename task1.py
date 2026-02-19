num = int(input("enter the number of student "))
di = {}

for i in range(num):
    k = input("enter the name of student : ")
    v = int(input("enter the marks of student: "))
    di[k] = v

st = input("enter the student name :")    
keys = di.keys()
if st in keys:
    print("marks of student :",st,"is" ,di[st])
else:
    print("student not found")    