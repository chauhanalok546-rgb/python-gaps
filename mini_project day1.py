#mini_project day1
marks = {"ravi": [78, 85, 62],"neha": [91, 88, 95],"sam": [55, 70, 81],"zoya": [66, 74, 59],"kabir": [88, 79, 90]}

def get_averages(marks):
    averages={}
    for key,data in marks.items(): #task 1 and 2
        summ=0
        for scores in data :
            summ+=scores
            avg=summ/len(data)
        averages[key]=round(avg,1)
    return averages

def print_report(averages):
    grade={}
    for name,grading in averages.items():
        if grading >=85:
            grade[name]="A"
        elif 70 <= grading :
            grade[name]="B"
        else:
            grade[name]="C"
    print(grade)

def get_topper(averages):
    topper=""          #task 3
    maxx=0
    for name,avg in averages.items():
        if maxx < avg :
            maxx=avg
            topper=name
    return topper , maxx

def get_above(marks,limit):
    above_80=set()
    total_student=set(marks)        #task 4
    for key,data in marks.items():
        for scores in data :
            if scores >limit:
                above_80.add(key)
    return above_80 ,total_student-above_80
averages=get_averages(marks)
print(averages)
# print_report(averages)
print(get_topper(averages))
print(get_above(marks,80))

while True :
    choice = int(input("1 = add, 2 = report, 3 = quit: "))
    if choice ==1:
        name=input("NAME :").lower()
        if name in marks:
            print("Already exists")
        else:
            new_marks=list(map(int,input().split()))[:3]
            marks.update({name: new_marks})
    elif choice ==2:
        averages = get_averages(marks)
        print_report(averages)
    elif choice ==3 :
        break 
    else:
        print("Choose 1, 2 or 3")


