class Node:
    def __init__(self, sid, name, marks):
        self.sid, self.name, self.marks = sid, name, marks
        self.next = None

class StudentList:
    def __init__(self):
        self.head = None

    def add(self):
        sid = int(input("Student ID: "))
        name = input("Student name: ")
        marks = float(input("Marks: "))
        node = Node(sid, name, marks)
        if self.head is None:
            self.head = node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = node
        print("Student added.")

    def search(self):
        sid = int(input("Enter ID to search: "))
        temp = self.head
        while temp:
            if temp.sid == sid:
                print(temp.sid, temp.name, temp.marks)
                return
            temp = temp.next
        print("Student not found.")

    def update(self):
        sid = int(input("Enter ID to update: "))
        temp = self.head
        while temp:
            if temp.sid == sid:
                temp.marks = float(input("New marks: "))
                print("Marks updated.")
                return
            temp = temp.next
        print("Student not found.")

    def delete(self):
        sid = int(input("Enter ID to delete: "))
        prev, temp = None, self.head
        while temp:
            if temp.sid == sid:
                if prev is None:
                    self.head = temp.next
                else:
                    prev.next = temp.next
                print("Student deleted.")
                return
            prev, temp = temp, temp.next
        print("Student not found.")

    def display(self):
        temp = self.head
        if not temp:
            print("List is empty.")
        while temp:
            print(temp.sid, temp.name, temp.marks)
            temp = temp.next

    def topper(self):
        temp = self.head
        if not temp:
            print("List is empty."); return
        best = temp
        while temp:
            if temp.marks > best.marks:
                best = temp
            temp = temp.next
        print("Topper:", best.name, "Marks:", best.marks)

    def above_75(self):
        temp, count = self.head, 0
        while temp:
            if temp.marks > 75: count += 1
            temp = temp.next
        print("Students scoring above 75:", count)

s = StudentList()
while True:
    print("\\n1 Add \n 2 Search  \n 3 Update marks  \n 4 Delete \n 5 Display  \n 6 Topper  \n 7 Count above 75 \n 0 Exit")
    ch = input("Choice: ")
    if ch == "1": s.add()
    elif ch == "2": s.search()
    elif ch == "3": s.update()
    elif ch == "4": s.delete()
    elif ch == "5": s.display()
    elif ch == "6": s.topper()
    elif ch == "7": s.above_75()
    elif ch == "0": break
    else: print("Invalid choice.")
