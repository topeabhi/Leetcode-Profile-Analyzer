# visualize.py
import matplotlib.pyplot as plt

def plot_problem_distribution(data):
    labels = ['Easy', 'Medium', 'Hard']
    counts = [data['Easy'], data['Medium'], data['Hard']]
    
    plt.pie(counts, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.axis('equal')
    plt.title(f"Problem Distribution for {data['Username']}")
    plt.show()
