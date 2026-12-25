
class Node:
    def __init__(self, url):
        self.url = url
        self.prev = None
        self.next = None


class Browser:
    def __init__(self):
        self.head = None
        self.current = None
        self.count = 0

    # 1. Visit new webpage
    def visit(self, url):
        new = Node(url)

        if self.current is None:
            self.head = new
        else:
            self.current.next = None
            new.prev = self.current
            self.current.next = new

        self.current = new
        self.count += 1
        print("Webpage visited:", url)

    # 2. Back operation
    def back(self):
        if self.current is None or self.current.prev is None:
            print("No previous webpage")
        else:
            self.current = self.current.prev
            print("Current webpage:", self.current.url)

    # 3. Forward operation
    def forward(self):
        if self.current is None or self.current.next is None:
            print("No next webpage")
        else:
            self.current = self.current.next
            print("Current webpage:", self.current.url)

    # 4. Delete webpage
    def delete(self, url):
        temp = self.head

        while temp:
            if temp.url == url:
                if temp.prev:
                    temp.prev.next = temp.next
                else:
                    self.head = temp.next

                if temp.next:
                    temp.next.prev = temp.prev

                if self.current == temp:
                    self.current = temp.prev

                self.count -= 1
                print("Webpage deleted")
                return

            temp = temp.next

        print("Webpage not found")

    # 5. Total webpages
    def total(self):
        print("Total webpages:", self.count)

    # 6. Display history
    def display(self):
        if self.head is None:
            print("History is empty")
            return

        temp = self.head

        print("Browsing History:")

        while temp:
            if temp == self.current:
                print(temp.url, "<-- Current")
            else:
                print(temp.url)

            temp = temp.next


# Main Program
b = Browser()

while True:
    print("\n===== BROWSER HISTORY MANAGEMENT =====")
    print("1. Visit New Webpage")
    print("2. Back")
    print("3. Forward")
    print("4. Delete Webpage")
    print("5. Total Webpages")
    print("6. Display History")
    print("7. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        url = input("Enter website URL: ")
        b.visit(url)

    elif ch == 2:
        b.back()

    elif ch == 3:
        b.forward()

    elif ch == 4:
        url = input("Enter URL to delete: ")
        b.delete(url)

    elif ch == 5:
        b.total()

    elif ch == 6:
        b.display()

    elif ch == 7:
        print("Exiting Browser History")
        break

    else:
        print("Invalid choice")
