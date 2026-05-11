name = ""
age = 0
plan = ""
fee = 0
attendance = 0
day = ""
time = ""
task = "Not Assigned"
task_status = "Pending"
trainer = ""
goal = ""

while True:

    print("\n========== GYM MANAGEMENT SYSTEM ==========")

    print("1. Add Member")
    print("2. View Member")
    print("3. Fee Status")
    print("4. BMI Calculator")
    print("5. Mark Attendance")
    print("6. Assign Workout Task")
    print("7. Update Task Status")
    print("8. View Task")
    print("9. Workout Chart")
    print("10. Diet Chart")
    print("11. Exit")

    choice = int(input("Enter your choice: "))      # Taking menu choice from user

    match choice:

        case 1:

            name = input("Enter Name: ")            # Taking member name
            age = int(input("Enter Age: "))         # Taking member age

            plan = "Yearly" if age > 25 else "Monthly"     # Plan suggestion using ternary operator

            fee = int(input("Fee Paid? (1 Yes / 0 No): "))     # Taking fee status

            day = input("Enter Workout Day: ")      # Taking workout day
            time = input("Enter Workout Time: ")    # Taking workout time

            trainer = input("Need Personal Trainer? (Yes/No): ")     # Trainer requirement

            goal = input("Enter Fitness Goal: ")    # Taking fitness goal

            print("Member Added Successfully")

        case 2:

            print("\n---------- MEMBER DETAILS ----------")

            category = "Young" if age < 25 else "Adult"      # Age category using ternary operator

            print("Name:", name)
            print("Age:", age)
            print("Category:", category)
            print("Membership Plan:", plan)
            print("Workout Schedule:", day, "-", time)
            print("Personal Trainer:", trainer)
            print("Attendance:", attendance)
            print("Fitness Goal:", goal)

        case 3:

            print("\n---------- FEE STATUS ----------")

            status = "Paid" if fee == 1 else "Not Paid"      # Checking fee status

            print(name, ":", status)

        case 4:

            weight = float(input("Enter Weight in kg: "))     # Taking weight
            height = float(input("Enter Height in meter: "))  # Taking height

            bmi = weight / (height * height)      # BMI formula

            print("BMI =", bmi)

            if bmi < 18.5:

                print("Underweight")

            elif bmi < 25:

                print("Normal Weight")

            else:

                print("Overweight")

        case 5:

            attendance += 1      # Increasing attendance count

            print("Attendance Marked")
            print("Total Attendance:", attendance)

        case 6:

            task = input("Enter Workout Task: ")      # Assigning workout task

            task_status = "Pending"

            print("Task Assigned Successfully")

        case 7:

            done = input("Task Completed? (Yes/No): ")      # Asking task completion status

            task_status = "Completed" if done == "Yes" else "Not Completed"

            print("Task Status Updated")

        case 8:

            print("\n---------- TASK DETAILS ----------")

            print("Member Name:", name)
            print("Workout Task:", task)
            print("Task Status:", task_status)

        case 9:

            print("\n---------- WEEKLY WORKOUT CHART ----------")

            for i in range(3):

                print("\nDay", i + 1)

                if i == 0:

                    print("Pushups")
                    print("Squats")
                    print("Running")

                elif i == 1:

                    print("Pullups")
                    print("Cycling")
                    print("Plank")

                else:

                    print("Deadlift")
                    print("Bench Press")
                    print("Skipping")

        case 10:

            print("\n---------- DIET CHART ----------")

            if goal == "Weight Loss":

                print("Morning  : Oats and Green Tea")
                print("Lunch    : Salad and Brown Rice")
                print("Dinner   : Soup and Fruits")

            elif goal == "Muscle Gain":

                print("Morning  : Banana Shake and Eggs")
                print("Lunch    : Rice, Chicken and Milk")
                print("Dinner   : Paneer and Dry Fruits")

            else:

                print("Morning  : Fruits and Juice")
                print("Lunch    : Normal Balanced Diet")
                print("Dinner   : Light Healthy Meal")

        case 11:

            print("Exiting Program")

            break

        case _:

            print("Invalid Choice")