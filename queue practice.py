
class Hospital:

    def __init__(self):
        self.queue = []

    # 1. ENQUEUE - Add Patient
    def enqueue(self, pid, name, priority):

        if priority not in [1, 2, 3]:
            print("Invalid Priority!")
            return

        patient = (priority, pid, name)
        self.queue.append(patient)

        self.queue.sort()

        print("Patient added successfully!")

    # 2. DISPLAY NEXT - Show next patient
    def display_next(self):

        if len(self.queue) == 0:
            print("No patients waiting!")
        else:
            priority, pid, name = self.queue[0]

            print("Next Patient:")
            print("Patient ID:", pid)
            print("Patient Name:", name)

            if priority == 1:
                print("Priority: Critical")
            elif priority == 2:
                print("Priority: Serious")
            else:
                print("Priority: Normal")

    # 3. DEQUEUE - Remove patient after treatment
    def dequeue(self):

        if len(self.queue) == 0:
            print("No patients to treat!")
        else:
            priority, pid, name = self.queue.pop(0)

            print("Patient Treated and Removed!")
            print("Patient ID:", pid)
            print("Patient Name:", name)

    # 4. DISPLAY ALL - Display patients in priority order
    def display_all(self):

        if len(self.queue) == 0:
            print("No waiting patients!")
        else:
            print("\nWaiting Patients:")

            for priority, pid, name in self.queue:

                if priority == 1:
                    status = "Critical"
                elif priority == 2:
                    status = "Serious"
                else:
                    status = "Normal"

                print("ID:", pid,
                      "| Name:", name,
                      "| Priority:", status)


# MAIN PROGRAM

h = Hospital()

while True:

    print("\n--- HOSPITAL PRIORITY QUEUE ---")
    print("1. Add Patient")
    print("2. Display Next Patient")
    print("3. Remove Patient (After Treatment)")
    print("4. Display All Patients")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        pid = int(input("Enter Patient ID: "))
        name = input("Enter Patient Name: ")
        priority = int(input("Enter Priority (1-Critical, 2-Serious, 3-Normal): "))

        h.enqueue(pid, name, priority)                  

    elif choice == 2:
        h.display_next()

    elif choice == 3:
        h.dequeue()

    elif choice == 4:
        h.display_all()

    elif choice == 5:
        print("Program Ended!")
        break

    else:
        print("Invalid Choice!")
