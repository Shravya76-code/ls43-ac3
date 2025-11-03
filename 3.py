students = [
    [1, "Amit", "A"],
    [2, "Riya", "A"],
    [3, "Roshan", "A"],
    [4, "Swara", "A"],
    [5, "Ayush", "A"],
]

students_dict = dict((roll, name) for roll, name, grade in students)
 
print("List:", students)
print("Dictionary:", students_dict)