#hi
import matplotlib.pyplot as plt
import numpy as np

data = np.loadtxt("GradeStatus.csv", delimiter = ",", skiprows = 1)

num_students = data.shape[0]
student_array = np.arange(1, num_students + 1)
GPA = data[:, 1]

plt.plot(student_array, GPA, marker = 'o', color = 'black', linestyle = '-')
plt.title("Student GPA with ID Number")
plt.xlabel("Student Number")
plt.ylabel("GPA")
plt.grid(True)
plt.show()