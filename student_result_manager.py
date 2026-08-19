def result(marks):
    total=sum(marks)
    average=total/len(marks)
    print("Total",total)
    print("Average",average)
    print("Highest",max(marks))
    print("Lowset",min(marks))
    if average>=90:
        print("Grade A")
    elif average>=75:
        print("Grade B")
    else:
        print("Fail")
name=input("Enter your name: ")
marks =[]
for i in range(5):
    m=int(input("Enter your marks: "))
    marks.append(m)
print("\nstudent:",name)
result(marks)