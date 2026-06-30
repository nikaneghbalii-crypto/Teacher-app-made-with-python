def add(name, score):
    with open("students.txt", "a") as cons :
        content = cons.write(name + " : " + score + "\n" )
def search(score, name):
    cons = open("students.txt", "r")
    content = cons.read()
    if score in content or name in content:
        cons.close()
        return name + " : " + score
    else:
        print("Student Not Found")
        cons.close()
    
def delete(name, score):
    cons = open("students.txt", "r")
    content = cons.readlines()
    conts = []
    for lines in content:
        if lines.strip() != f"{name} : {score}":
            conts.append(lines)
    cons.close()
    cons = open("students.txt", "w")
    cons.writelines(conts)
    print("Student deleted")
def showall():
    stdnts = open("students.txt", "r")
    content = stdnts.read()
    print(content)
    stdnts.close()
def scoredit(name, newscore):
    with open("students.txt", "r") as cons:
        content = cons.readlines()
    conts = []
    for line in content:
        if name not in line:
            conts.append(line)
    conts.append(name + " : " + newscore + "\n")
    with open("students.txt", "w") as cons:
        cons.writelines(conts)
    print("Score updated!")
def average():
    cons = open("students.txt", "r")
    content = cons.readlines()
    total = 0
    count = 0
    for line in content:
        parts = line.strip().split(" : ")
        total += int(parts[1])
        count += 1
    cons.close()
    if count > 0:
        print("Average score:", total / count)
    else:
        print("No students found.")
def highest():
    cons = open("students.txt", "r")
    content = cons.readlines()
    highscore = -1
    student = ""
    for line in content:
        parts = line.strip().split(" : ")
        score = int(parts[1])
        if score > highscore:
            highscore = score
            student = parts[0]
    cons.close()
    if student != "":
        print("Highest score:", student, ":", highscore)
    else:
        print("No students found.")
def lowest():
    cons = open("students.txt", "r")
    content = cons.readlines()

    lowscore = 101
    student = ""

    for line in content:
        parts = line.strip().split(" : ")
        score = int(parts[1])

        if score < lowscore:
            lowscore = score
            student = parts[0]

    cons.close()

    if student != "":
        print("Lowest score:", student, ":", lowscore)
    else:
        print("No students found.")
def save():
    cons = open("students.txt", "r")
    content = cons.read()
    cons.close()
    file = open("backup.txt", "w")
    file.write(content)
    file.close()
    print("saved successfully!")
def extract():
    file = open("backup.txt", "r")
    content = file.read()
    file.close()
    cons = open("students.txt", "w")
    cons.write(content)
    cons.close()
    print("extracted successfully!")
while True:
    inpt = str(input("""
   ***Welcome teacher***
   1.add student
   2.search student
   3.delete student
   4.show all students
   5.edit scores
   6.average scores
   7.show highest score
   8.show lowest score
   9.save in file
   10.extract from file
   11.close
"""))

    if inpt == "1":
        adingcontct = add(str(input("name: ")), str(input("score: ")))
        print("student added!")
    elif inpt == "2":
        srch = search(str(input("score: ")), str(input("name: ")))
        print(srch)
    elif inpt == "3":
        dlt = delete(str(input("name: ")), str(input("score: ")))
    elif inpt == "4":
        showall()
    elif inpt == "5":
        scoredit(input("Name: "), input("New score: "))
    elif inpt == "6":
        average()
    elif inpt == "7":
        highest()
    elif inpt == "8":
        lowest()
    elif inpt == "9":
        save()
    elif inpt == "10":
        extract()
    elif inpt == "11":
        print("have a good day")
        break
    else:
        print("Invalid command")
