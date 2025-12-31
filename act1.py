import matplotlib.pyplot as plt

student_names=["sanjay", "Rahul", "karan", "Wasim", "Ramesh", "Ajay", "Sartaj", "Priya"]
student_marks=[35,50,20,45,25,40,25,40]

mark_perc = []
for x in student_marks:
        res = (x/50)*100
        mark_perc.append(res)

print(mark_perc)

def mark_line_chart():
    plt.plot(student_names,student_marks,  color = "green", marker = 'o', ms = 20, mec = 'r')
    plt.title("Students Marks Graph")
    plt.xlabel("Student Names")
    plt.ylabel("Students Marks")
    plt.show()

mark_line_chart()

def percentage_bar_chart():
    plt.bar(student_names,mark_perc)
    plt.title("students,' Percentage Graph")
    plt.xlabel("Student Names")
    plt.ylabel("Student Percentage")
    plt.show()

percentage_bar_chart()