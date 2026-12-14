# Student Marks Calculator

def main():
    print("STUDENT MARKS CALCULATOR")
    print("------------------------")

    mathematics = float(input("Enter Mathematics marks: "))
    python = float(input("Enter Python marks: "))
    chemistry = float(input("Enter Chemistry marks: "))

    total = mathematics + python + chemistry
    average = total / 3

    if average >= 80:
        grade = "A"
    elif average >= 60:
        grade = "B"
    else:
        grade = "C"

    print("\n----- STUDENT RESULT -----")
    print(f"Total Marks   : {total:g} / 300")
    print(f"Average Marks : {average:.2f}")
    print(f"Grade         : {grade}")


if __name__ == "__main__":
    main()
