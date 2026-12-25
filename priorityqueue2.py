
class Hospital:

    def __init__(self):
        self.queue = []

    # 1. Add Patient (Enqueue)
    def add_patient(self):
        patient_id = int(input("Enter Patient ID: "))
        name = input("Enter Patient Name: ")

        print("1. Critical")
        print("2. Serious")
        print("3. Normal")

        priority = int(input("Enter Priority (1-3): "))

        if priority not in [1, 2, 3]:
            print("Invalid Priority!")
            return

        patient = (priority, patient_id, name)

        self.queue.append(patient)
        self.queue.sort()

        print("Patient added successfully!")

    # 2. Display Next Patient
    def display_next(self):
        if len(self.queue) == 0:
            print("No patients waiting.")
        else:
            priority, patient_id, name = self.queue[0]

            print("\nNext Patient to be Treated:")
            print("Patient ID:", patient_id)
            print("Patient Name:", name)

            if priority == 1:
                print("Priority: Critical")
            elif priority == 2:
                print("Priority: Serious")
            else:
                print("Priority: Normal")

    # 3. Remove Patient (Dequeue)
    def dequeue(self):
        if len(self.queue) == 0:
            print("No patients to remove.")
        else:
            priority, patient_id, name = self.queue.pop(0)

            print("Patient Treated Successfully!")
            print("Removed Patient ID:", patient_id)
            print("Patient Name:", name)

    # 4. Display All Patients
    def display_all(self):
        if len(self.queue) == 0:
            print("No waiting patients.")
        else:
            print("\nAll Waiting Patients:")

            for priority, patient_id, name in self.queue:

                if priority == 1:
                    status = "Critical"
                elif priority == 2:
                    status = "Serious"
                else:
                    status = "Normal"

                print("Patient ID:", patient_id)
                print("Patient Name:", name)
                print("Priority:", status)
                print("----------------------")


# Main Program
obj = Hospital()

while True:

    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")
    print("1. Add Patient")
    print("2. Display Next Patient")
    print("3. Remove Patient After Treatment")
    print("4. Display All Waiting Patients")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        obj.add_patient()

    elif choice == 2:
        obj.display_next()

    elif choice == 3:
        obj.dequeue()

    elif choice == 4:
        obj.display_all()

    elif choice == 5:
        print("Exiting Hospital Management System...")
        break

    else:
        print("Invalid choice! Please enter 1 to 5.")
