"""Student Management System using a hand-built Stack (LIFO). Main stack : holds student records. History stack : holds removed records so "Undo Last Delete" is possible. The Stack class is array-based (fixed-size Python list used only as raw storage). All features use only push / pop / peek / is_empty / is_full -- never direct indexing. """

MAX_SIZE = 50


class Student:
    def __init__(self, roll, name, age, course, cgpa):
        self.roll, self.name, self.age = roll, name, age
        self.course, self.cgpa = course, cgpa

    def short(self):
        return f"[{self.roll}, {self.name}]"

    def full(self):
        return (f"Roll: {self.roll} | Name: {self.name} | Age: {self.age} | "
                f"Course: {self.course} | CGPA: {self.cgpa:.1f}")


class Stack:
    """Array-based stack. Only this class touches the underlying array."""

    def __init__(self, capacity=MAX_SIZE):
        self._data = [None] * capacity   # plain array as storage
        self._top = -1                   # index of top element (-1 = empty)
        self._cap = capacity

    def is_empty(self):
        return self._top == -1

    def is_full(self):
        return self._top == self._cap - 1

    def push(self, item):
        if self.is_full():
            raise OverflowError("stack full")
        self._top += 1
        self._data[self._top] = item

    def pop(self):
        if self.is_empty():
            raise IndexError("stack empty")
        item = self._data[self._top]
        self._data[self._top] = None
        self._top -= 1
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("stack empty")
        return self._data[self._top]

    def clear(self):
        while not self.is_empty():
            self.pop()


# ---------- helpers built only on stack operations ----------

def top_text(stack):
    return stack.peek().short() if not stack.is_empty() else "(stack empty)"


def find(main, roll):
    """Search: pop into temp stack until found, then restore original order."""
    temp, found = Stack(), None
    while not main.is_empty():
        s = main.pop()                      # pop
        temp.push(s)                        # push to temp
        if s.roll == roll:
            found = s
            break
    while not temp.is_empty():              # restore main to original order
        main.push(temp.pop())
    return found


def read_int(prompt):
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print(" Invalid input: please enter a whole number.")


def read_text(prompt):
    while True:
        v = input(prompt).strip()
        if v:
            return v
        print(" Input cannot be empty.")


def read_cgpa(prompt):
    while True:
        try:
            v = float(input(prompt).strip())
            if 0.0 <= v <= 10.0:
                return v
            print(" CGPA must be between 0.0 and 10.0.")
        except ValueError:
            print(" Invalid input: please enter a decimal number.")


# ---------- features ----------

def add_student(main):
    if main.is_full():                                        # isFull()
        print("-> Stack full (50 students). Cannot add.")
        return
    roll = read_int("Roll No: ")
    if find(main, roll) is not None:                          # uniqueness check
        print("-> Duplicate roll number. Student not added.")
        return
    name = read_text("Name: ")
    age = read_int("Age: ")
    course = read_text("Course: ")
    cgpa = read_cgpa("CGPA: ")
    main.push(Student(roll, name, age, course, cgpa))         # push()
    print(f"-> Pushed. Current top: {top_text(main)}")


def remove_last(main, history):
    if main.is_empty():                                       # isEmpty()
        print("-> Stack empty. Nothing to remove.")
        return
    if history.is_full():
        # Discard the oldest history entry: move to temp, drop bottom, restore.
        temp = Stack()
        while not history.is_empty():
            temp.push(history.pop())
        temp.pop()                                            # oldest record dropped
        while not temp.is_empty():
            history.push(temp.pop())
    s = main.pop()                                            # pop() from main
    history.push(s)                                           # push() onto history
    print(f"-> Removed {s.short()} and saved to history. Current top: {top_text(main)}")


def view_top(main):
    if main.is_empty():
        print("-> Stack empty.")
    else:
        print("-> Most recent:", main.peek().full())          # peek()


def display_all(main):
    if main.is_empty():
        print("-> Stack empty.")
        return
    temp = Stack()
    print("-> Students (top to bottom):")
    while not main.is_empty():
        s = main.pop()                                        # pop from main
        print(" ", s.full())
        temp.push(s)                                          # push to temp
    while not temp.is_empty():                                # restore order
        main.push(temp.pop())


def search(main):
    if main.is_empty():
        print("-> Stack empty.")
        return
    s = find(main, read_int("Roll No to search: "))
    print("-> Found:", s.full()) if s else print("-> Not found.")


def undo_delete(main, history):
    if history.is_empty():
        print("-> Nothing to undo.")
        return
    if main.is_full():
        print("-> Main stack full. Cannot restore.")
        return
    s = history.peek()
    if find(main, s.roll) is not None:                        # roll re-used since delete
        print("-> Cannot undo: roll number now exists in the main stack.")
        return
    history.pop()                                             # pop() history
    main.push(s)                                              # push() back to main
    print(f"-> Undo successful. Restored {s.short()}. Current top: {top_text(main)}")


MENU = """ ===== Student Management System (Stack-based) ===== 1. Add Student 2. Remove Last-Added Student 3. View Most Recently Added Student 4. Display All Students 5. Search Student by Roll Number 6. Undo Last Delete 7. Exit"""


def main():
    main_stack, history = Stack(), Stack()
    while True:
        print(MENU)
        try:
            choice = input("Enter your choice: ").strip()
        except EOFError:
            choice = "7"
        if choice == "1":
            add_student(main_stack)
        elif choice == "2":
            remove_last(main_stack, history)
        elif choice == "3":
            view_top(main_stack)
        elif choice == "4":
            display_all(main_stack)
        elif choice == "5":
            search(main_stack)
        elif choice == "6":
            undo_delete(main_stack, history)
        elif choice == "7":
            main_stack.clear()                                # free both stacks
            history.clear()
            print("-> Stacks cleared. Goodbye!")
            break
        else:
            print("-> Invalid choice. Enter a number from 1 to 7.")


if __name__ == "__main__":
    main()