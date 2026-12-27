
# try:
#     # Accept customer details
#     name = input("Enter customer name: ")

#     tickets = int(input("Enter number of tickets: "))

#     price = float(input("Enter ticket price: "))

#     # Validate customer name
#     if name.strip() == "":
#         raise ValueError("Customer name cannot be empty")

#     # Validate number of tickets
#     if tickets <= 0:
#         raise ValueError("Number of tickets must be greater than 0")

#     # Validate ticket price
#     if price <= 0:
#         raise ValueError("Ticket price must be greater than 0")

#     # Calculate total cost
#     total = tickets * price

#     # Display booking details
#     print("\n--- Movie Ticket Booking ---")
#     print("Customer Name:", name)
#     print("Number of Tickets:", tickets)
#     print("Ticket Price:", price)
#     print("Total Cost:", total)

# except ValueError as e:
#     print("Error:", e)



# import threading

# # Create Patient class
# class Patient:
#     def __init__(self, pid, name, disease):
#         self.pid = pid
#         self.name = name
#         self.disease = disease


# # Registration Thread function
# def registration(patient):
#     print("\n--- Patient Registration ---")
#     print("Patient ID:", patient.pid)
#     print("Patient Name:", patient.name)
#     print("Disease:", patient.disease)
#     print("Registration Completed")


# # Consultation Thread function
# def consultation(patient):
#     print("\n--- Consultation ---")
#     print("Patient:", patient.name)
#     print("Consultation is in progress")
#     print("Consultation Completed")


# try:
#     # Accept patient details
#     pid = input("Enter Patient ID: ")

#     name = input("Enter Patient Name: ")

#     disease = input("Enter Disease Name: ")

#     # Validate Patient ID
#     if not pid.isdigit():
#         raise ValueError("Patient ID must be numeric")

#     # Validate Patient Name
#     if name.strip() == "":
#         raise ValueError("Patient Name cannot be empty")

#     # Validate Disease Name
#     if disease.strip() == "":
#         raise ValueError("Disease Name cannot be empty")

#     # Create Patient object
#     p1 = Patient(int(pid), name, disease)

#     # Create two threads
#     t1 = threading.Thread(target=registration, args=(p1,))
#     t2 = threading.Thread(target=consultation, args=(p1,))

#     # Start threads
#     t1.start()
#     t2.start()

#     # Wait for both threads
#     t1.join()
#     t2.join()

#     print("\nHospital Process Completed")

# except ValueError as e:
#     print("Error:", e)


# stack = []

# # PUSH
# def push():
#     data = int(input("Enter element: "))
#     stack.append(data)


stack=[]
#push 
def push():
    data = int(input("enter element:"))
    stack.append(data)


def pop():
    if len(stack) == 0:
        print("stack is empty")
    else:
        print("delete stack:",stack.pop())


def peek():
    if len(stack) == 0:
        print("stack is empty")

    else:
        print("top",stack[-1])


def display():
    if len(stack) == 0:
        print("stack is empty")
    else:
        print("display",stack[::-1])

while True:
    print("\n1.Push 2.Pop 3.Peek 4.Display 5.Exit")
    ch = int(input("Enter choice: "))

    if ch == 1:
        push()
    elif ch == 2:
        pop()
    elif ch == 3:
        peek()
    elif ch == 4:
        display()
    elif ch == 5:
        break
    else:
        print("Invalid Choice")