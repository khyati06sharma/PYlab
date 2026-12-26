
import msvcrt as mv

stud_detail = {
    1: {"ID":101, "Name":"khyati Sharma", "Class":"BCA", "Python":75, "Computer Graphics":66, "AI":76, "IOT":49},
    2: {"ID":102, "Name":"Tanvi Chouhan", "Class":"BCA", "Python":55, "Computer Graphics":66, "AI":49, "IOT":66}
}

def showDetail(stud_detail):
    print("Show Student Detail Module")
    print("-"*40)

    for i in stud_detail:
        print(f"{stud_detail[i]['ID']} {stud_detail[i]['Name']} {stud_detail[i]['Class']} {stud_detail[i]['Python']} {stud_detail[i]['Computer Graphics']} {stud_detail[i]['AI']} {stud_detail[i]['IOT']}")
        print("-"*40)


def showDetailWithMore(stud_detail):
    print("Show all details with percentage, total and division")
    print("-"*40)

    for i in stud_detail:
        TOT = stud_detail[i]['Python'] + stud_detail[i]['Computer Graphics'] + stud_detail[i]['AI'] + stud_detail[i]['IOT']
        PER = TOT/400*100

        DIV = "FIRST DIV" if PER >= 60 else "SECOND DIV" if PER >= 48 else "THIRD DIV" if PER >= 36 else "FAIL"

        print(f"{stud_detail[i]['ID']} {stud_detail[i]['Name']} {stud_detail[i]['Class']} {stud_detail[i]['Python']} {stud_detail[i]['Computer Graphics']} {stud_detail[i]['AI']} {stud_detail[i]['IOT']}")

        print(f"Total = {TOT} Percentage = {PER}% Division = {DIV}")
        print("-"*40)


def showIndividual(stud_detail):
    print("Show Individual Student Detail Module")

    var = input("Enter Student ID for Print Detail -- ")
    found = False

    print("-"*40)

    for i in stud_detail:
        if stud_detail[i]['ID'] == int(var):
            TOT = stud_detail[i]['Python'] + stud_detail[i]['Computer Graphics'] + stud_detail[i]['AI'] + stud_detail[i]['IOT']
            PER = TOT/400*100

            DIV = "FIRST DIV" if PER >= 60 else "SECOND DIV" if PER >= 48 else "THIRD DIV" if PER >= 36 else "FAIL"

            print(f"{stud_detail[i]['ID']} {stud_detail[i]['Name']} {stud_detail[i]['Class']}")
            print(f"Python: {stud_detail[i]['Python']}")
            print(f"Computer Graphics: {stud_detail[i]['Computer Graphics']}")
            print(f"AI: {stud_detail[i]['AI']}")
            print(f"IOT: {stud_detail[i]['IOT']}")
            print(f"Total = {TOT}")
            print(f"Percentage = {PER}%")
            print(f"Division = {DIV}")

            print("-"*40)
            found = True
            break

    if found == False:
        print("\nData Not Found\n")


def showClassWise(stud_detail):
    print("Show Class Wise Student Detail Module")

    var = input("Enter Class Name -- ")
    print("-"*40)

    found = False

    for i in stud_detail:
        if stud_detail[i]['Class'] == var:

            TOT = stud_detail[i]['Python'] + stud_detail[i]['Computer Graphics'] + stud_detail[i]['AI'] + stud_detail[i]['IOT']
            PER = TOT/400*100

            DIV = "FIRST DIV" if PER >= 60 else "SECOND DIV" if PER >= 48 else "THIRD DIV" if PER >= 36 else "FAIL"

            print(f"{stud_detail[i]['ID']} {stud_detail[i]['Name']} {stud_detail[i]['Class']}")
            print(f"Python: {stud_detail[i]['Python']}")
            print(f"Computer Graphics: {stud_detail[i]['Computer Graphics']}")
            print(f"AI: {stud_detail[i]['AI']}")
            print(f"IOT: {stud_detail[i]['IOT']}")
            print(f"Total = {TOT} Percentage = {PER}% Division = {DIV}")

            print("-"*40)
            found = True

    if found == False:
        print("\nData Not Found\n")


def Mainmenu():
    import os
    os.system("cls")

    print("Dictionary Operators -- \n")
    print("1. Show all Detail of Student")
    print("2. Show all details with percentage, total and division")
    print("3. Show Individual Student Detail")
    print("4. Show Class Wise Student Detail")

    c = mv.getch().decode()

    if c == "1":
        showDetail(stud_detail)
    elif c == "2":
        showDetailWithMore(stud_detail)
    elif c == "3":
        showIndividual(stud_detail)
    elif c == "4":
        showClassWise(stud_detail)
    else:
        print("Invalid Choice")

    print("\n\nDo you want to continue? Press 1 else any key")
    c = mv.getch().decode()

    if c == "1":
        Mainmenu()


Mainmenu()
