
stack = []

# Push operation
def push():
    value = input("Enter value: ")
    stack.append(value)
    print(value, "inserted into stack")

# Pop operation
def pop():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        value = stack.pop()
        print("Deleted element:", value)

# Peek operation
def peek():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print("Top element:", stack[-1])

# Display operation
def display():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print("Stack elements:", stack[::-1])

# Main menu
while True:
    print("\n--- STACK MENU ---")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        push()

    elif choice == '2':
        pop()

    elif choice == '3':
        peek()

    elif choice == '4':
        display()

    elif choice == '5':
        print("Program ended")
        break

    else:
        print("Invalid choice")
