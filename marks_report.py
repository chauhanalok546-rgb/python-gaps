#mini_project day1
marks = {"ravi": [78, 85, 62],"neha": [91, 88, 95],"sam": [55, 70, 81],"zoya": [66, 74, 59],"kabir": [88, 79, 90]}
averages={}
above_80=set()
grade={}

def get_averages(marks):
    for key,data in marks.items(): #task 1 and 2
        print(key,data)
        summ=0
        for scores in data :
            summ+=scores
            avg=summ/len(data)
        averages[key]=round(avg,1)
    return averages
print(get_averages(marks))

def print_report():
    for key,data in marks.items(): #task 1 and 2
            print(key,data)
            summ=0
            for scores in data :
                summ+=scores
                avg=summ/len(data)
            averages[key]=round(avg,1)
    for name,grading in averages.items():
        if grading >=85:
            grade[name]="A"
        elif 70 <= grading :
            grade[name]="B"
        else:
            grade[name]="C"
    print(grade)
print_report()

def get_topper(averages):
    topper=""          #task 3
    maxx=0
    for name,avg in averages.items():
        if maxx < avg :
            maxx=avg
            topper=name
    return topper , maxx
print(get_topper(averages))

def get_above(marks,limit):
    total_student=set(marks)        #task 4
    for key,data in marks.items():
        for scores in data :
            if scores >80:
                above_80.add(key)
    return above_80 ,total_student-above_80
print(get_above(marks,80))

