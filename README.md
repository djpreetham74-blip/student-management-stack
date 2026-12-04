Student Management System Using a Stack
Run: python3 sms_stack.py
Implementation choice: array-based stack
The Stack class uses a fixed-size array (50 slots) and a top index. Push and pop are O(1), memory is allocated once, and the 50-student limit from the assignment maps directly onto isFull(). A linked list would avoid the size limit but adds node allocation and pointer handling that this assignment doesn't need. Only the Stack class touches the array; every feature uses push, pop, peek, is_empty and is_full.
Two stacks are used: the main stack (student records) and a history stack (removed records).
Why Undo needs a stack
Undo must restore the most recently deleted student, then the one before it, and so on. The history stack gives this order for free: the last record pushed is the first popped. With a plain array and no stack discipline, you would have to track the deletion order yourself (timestamps or counters), search for the newest entry, shift elements to close gaps, and restore the record to its original position. A stack makes undo a single pop from history and a single push onto the main stack.
Notes
Duplicate roll numbers are rejected on Add. Undo is refused if the roll number was re-used after the delete.
CGPA is validated to 0.0-10.0; bad menu or numeric input never crashes the program.
If the history stack fills up, the oldest entry is discarded (via a temporary stack).
Display and Search pop into a temporary stack and push everything back, so the main stack's order is preserved.
Sample run (3 adds, 1 remove, 1 undo, 1 search, 1 display)
Enter your choice: 1   (101, Asha Rao, 19, CSE, 8.7)
-> Pushed. Current top: [101, Asha Rao]
Enter your choice: 1   (102, Vivek Nair, 20, ECE, 7.9)
-> Pushed. Current top: [102, Vivek Nair]
Enter your choice: 1   (103, Meera K, 21, ME, CGPA 11 then 9.1)
  CGPA must be between 0.0 and 10.0.
-> Pushed. Current top: [103, Meera K]
Enter your choice: 2
-> Removed [103, Meera K] and saved to history. Current top: [102, Vivek Nair]
Enter your choice: 6
-> Undo successful. Restored [103, Meera K]. Current top: [103, Meera K]
Enter your choice: 5   (102)
-> Found: Roll: 102 | Name: Vivek Nair | Age: 20 | Course: ECE | CGPA: 7.9
Enter your choice: 4
-> Students (top to bottom):
    Roll: 103 | Name: Meera K | Age: 21 | Course: ME | CGPA: 9.1
    Roll: 102 | Name: Vivek Nair | Age: 20 | Course: ECE | CGPA: 7.9
    Roll: 101 | Name: Asha Rao | Age: 19 | Course: CSE | CGPA: 8.7# student-management-stack