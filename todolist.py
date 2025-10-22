import os
import datetime
import csv


class Task:
    task = []
    def __init__(self,title,description,priority):
        self.title = title
        self.description = description
        self.priority = priority
    def to_list(self):
        return [self.title , self.description, self.priority ]
    def __str__(self):
        if self.description:
            return f"task: {self.title} | description : {self.description} | priotity : {self.priority}"
        else :
            return f"task: {self.title} | priority : {self.priority}"

    

class ToDoList :
    def __init__(self):
        self.tasks=[]
    def add_task(self,task):
        self.tasks.append(task)
    def show_all(self):
        for t in self.tasks:
            print(t)
    def remove_task(self, index):
        if 0 <= index < len(self.tasks) :
            removed = self.tasks.pop(index)
            return removed 
        else :
            print ('index out of range ')
    def save_to_csv(self):
        with open("mycsv.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["title", "description", "priority"])
            for t in self.tasks:
                writer.writerow(t.to_list())
            
        print("Tasks saved to CSV file successfully.")

    def show_from_csv(self):
        with open("mycsv.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            for row in reader:
                print(" | ".join(row))
            
todo = ToDoList()


def input_pr():
    options = {'1': 'High', '2': 'Medium', '3': 'Low'}  
    while True:
        print('choose priority of the task: \n 1 - High \n 2 - Medium \n 3 - Low \n')
        pr = input('choose one 1/2/3 ').strip()
        if pr in options:
            return options[pr]
        else:
            print('invalid entry')
        
def menu():
    print("==== To-Do List ====")
    print('1 - show tasks ')
    print('2 - add a task')
    print('3 - delete a task')
    print('4 - save csv file')
    print('5 - show csv file')
    print('6 - Exit ')

def show_tasks(todo_list):
    if not todo_list.tasks:
        print('no task available')
    else:
        for i, task in enumerate(todo_list.tasks, 1):
            print(f"{i}. {task}")

while True:
    menu()
    answer = input("Enter your option ").strip()
    if answer == '1' :
        show_tasks(todo)
    elif answer == '2':
        title = input('write down task name: ').strip()
        while not title:
            print('name cannot be empty')
            title = input('write down task name: ').strip()
        description = input('write the description of task (optional): ')
        priority = input_pr()  # ذخیره مقدار بازگشتی
        # ایجاد شیء Task و اضافه کردن به لیست
        new_task = Task(title, description, priority)
        todo.add_task(new_task)
        print('task added')
    elif answer == '3' :
        show_tasks(todo)
        if not todo.tasks:
            continue
        idx_str = input('choose one of the tasks (by number) ').strip()
        try :
           idx =  int(idx_str) - 1
           removed = todo.remove_task(idx)
           print(f"task : {removed.title} deleted ")
        except ValueError :
            print('please enter a number ')
        except IndexError :
            print('index out of range ')
    elif answer == '4' :
        print(todo.tasks)
        todo.save_to_csv()
        print('saved csv file')
    elif answer == '5' :
        todo.show_from_csv()
    elif answer == '6' or answer.lower() in ('q' , 'quit'):
        print ('exit from program')
        break
    else :
        print('unspecified option try again')

if __name__ == '__main__':
    menu()








    

