
import matplotlib.pyplot as plt

# values
labels = ['Attentive', 'Not Attentive']
values = [8, 2]   # example data

# graph
plt.bar(labels, values)

# values graph meeda chupinchadaniki
for i in range(len(values)):
    plt.text(i, values[i], values[i], ha='center')

plt.title("Student Attention Prediction")
plt.xlabel("Category")
plt.ylabel("Number of Students")

plt.show()