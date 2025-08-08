tasks = ["wake up", "study", "practice python","call friends", "go to park"]

#Insert a new task at position 1
tasks.insert(1, "pray")

#remove a specific task
tasks.remove("practice python")  #or we use del tasks [2]

# sort the list alphabrtically
tasks.sort()

#Create a new list with all tsaks in uppercase(its also called comprehension)s
upper_tasks = [task.upper()for task in tasks]
print("Current Tasks:",tasks)
print("Uppercase Tasks:", upper_tasks)