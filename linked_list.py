class Task:
    def __init__(self, task):
        self.task = task
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_task(self):
        task = input("Enter a task you want to complete: ")
        new_task = Task(task)

        if self.head is None:
            self.head = self.tail = new_task
            print("Task added to the front of the list")
        else:
            self.tail.next = new_task
            self.tail = new_task
            print("Task added to the end of the list")

        return new_task
    def show_tasks(self):
        current = self.head
        number = 1

        while current:
            print(f"{number}. {current.task}")
            current = current.next
            number += 1

        print("null")
    def del_from_beginning(self):
        if self.head is None:
            return 
        if self.head==self.tail:
            self.head=self.tail=None
        else:
            self.head=self.head.next

    def delete_task(self, index):

        if self.head is None:
            return

        if index == 0:
            self.del_from_beginning()
            return

        current = self.head

        for i in range(index - 1):
            if current is None or current.next is None:
                raise IndexError("Position out of bounds")
            current = current.next

        if current.next is None:
            raise IndexError("Position out of bounds")

        # Update tail if deleting last node
        if current.next == self.tail:
            self.tail = current

        # Remove the node
        current.next = current.next.next

        print(f"Task at index {index} deleted")

    def count_tasks(self):
        count=0
        current=self.head
        while current:
            count+=1
            current=current.next
        return count
    def search_task(self,task):
        current=self.head
        while current:
            if current.task==task:
                return True
            current=current.next
        return False


    
task=LinkedList()

while True:
    action = input(
    "Choose an action (add, delete, view, count, search, quit): "
).strip().lower()
    if action =="add":
        task.add_task()
    elif action=="view":
        task.show_tasks()
    elif action=="delete":
        
        position=int(input(f"which task do you want to delete: "))

        task.delete_task(position-1)
    elif action=="count":
        print(f"Total tasks: {task.count_tasks()}")
    elif action=="search":
        task_name=input("Enter the task you want to search: ")
        if task.search_task(task_name):
            print(f"Task '{task_name}' found in the list.")
        else:
            print(f"Task '{task_name}' not found in the list.")
    else:
        print('goddbye')
        break


    
        

   
    