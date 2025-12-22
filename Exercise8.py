#CRUD with dictionary
def check_student(x, y, z):
    for stud in students:
        if stud["name"] == x and stud["Surname"] == y and stud["FatherName"] == z:
            print("The student you entered exists with these details")
            print_student_details(stud["id"])
            return True
    else:
        return False


def print_student_details(x):
    for student in students:
        if student["id"] == x:
            print(
                f"id: {student["id"]} Name: {student["name"]} Surname: {student["Surname"],} FatherName: {student["FatherName"]}"
                f"Age: {student["Age"]} Class: {student["Class"]} idCard: {student["idCard"]}")


students = [{"name": "john",
                 "Surname": "Polydoras",
                 "FatherName": "Konstantinos",
                 "Age": 42,
                 "Class": 1,
                 "idCard": 1038942,
                 "id": 1000},
                {
                    "name": "Maria",
                    "Surname": "Papadopoulou",
                    "FatherName": "Georgios",
                    "Age": 21,
                    "Class": 1,
                    "idCard": 2038451,
                    "id": 1001
                },
                {
                    "name": "Nikos",
                    "Surname": "Dimitriou",
                    "FatherName": "Alexandros",
                    "Age": 22,
                    "Class": 2,
                    "idCard": 2038452,
                    "id": 1002
                },
                ]
menu = {1: "Δημιουργία Εγγραφής",
        2: "Εκτύπωση",
        3: "Ενημέρωση Εγγραφής",
        4: "Διαγραφή Εγγραφής",
        5: "Έξοδος"}
while True:
    for option in menu:
        print(str(option) + " " + menu[option], end=" ")
    choose_option = input("\nChoose from 1-5")
    if choose_option == "1":
        name = input("name: ")
        Surname = input("Surname: ")
        FatherName = input("FatherName: ")
        if check_student(name, Surname, FatherName):
            option_2 = input("Do u want to Continue with these details? 1:Yes 2:No ")
            if option_2 == "1":
                Age = input("Age: ")
                Class = input("Class (1-6): ")
                idCard = input("idCard: ")
                id = input("id: ")

            else:
                continue
        students.append({
                    "name": name,
                    "Surname": Surname,
                    "FatherName": FatherName,
                    "Age":int(Age),
                    "Class":int(Class),
                    "idCard": idCard,
                    "id": id
                })