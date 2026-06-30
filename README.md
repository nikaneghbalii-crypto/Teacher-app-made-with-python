# Student Record Management System

## About the Project

This is a simple Python project that helps teachers manage student records using text files. Instead of using a database, all student names and scores are stored in a file called `students.txt`.

I made this project to practice working with:

* Python functions
* File handling (`read`, `write`, and `append`)
* Loops and conditionals
* Lists
* Basic CRUD operations (Create, Read, Update, Delete)

It's a beginner-friendly project that demonstrates how file-based data storage works.

---

## Features

The program allows you to:

* Add a new student with their score.
* Search for a student by name or score.
* Delete a student record.
* Display all students.
* Edit a student's score.
* Calculate the average score.
* Show the student with the highest score.
* Show the student with the lowest score.
* Create a backup of all records.
* Restore records from the backup file.

---

## Files Used

### `students.txt`

Stores all student records.

Example:

```
John : 87
Sarah : 94
Ali : 78
```

### `backup.txt`

Contains a backup copy of `students.txt`. It is created when you choose the save option and can later be restored.

---

## Menu

When the program starts, you'll see the following menu:

```
1. Add student
2. Search student
3. Delete student
4. Show all students
5. Edit scores
6. Average scores
7. Show highest score
8. Show lowest score
9. Save in file
10. Extract from file
11. Close
```

Simply enter the number of the option you want to use.

---

## How It Works

### Add Student

Adds a new student's name and score to `students.txt`.

### Search Student

Searches the file and returns the matching student if the name or score exists.

### Delete Student

Removes the selected student from the file.

### Show All Students

Prints every student record stored in the file.

### Edit Score

Replaces the student's old score with a new one.

### Average Score

Calculates the average of all student scores.

### Highest Score

Finds the student with the highest score.

### Lowest Score

Finds the student with the lowest score.

### Save

Creates a backup of all records in `backup.txt`.

### Extract

Restores all student records from the backup file.

---

## How to Run

1. Make sure Python 3 is installed.
2. Save the program as `main.py`.
3. Open a terminal or command prompt.
4. Run:

```bash
python main.py
```

5. Follow the menu instructions.

---

## Example

```
***Welcome teacher***

1. Add student
2. Search student
3. Delete student
...

Choose: 1

Name: Alex
Score: 95

Student added!
```

---

## Things I Learned

While building this project, I learned how to:

* Work with text files in Python.
* Store and retrieve data without using a database.
* Organize code into functions.
* Update and delete information from a file.
* Perform simple calculations using stored data.

---

## Future Improvements

Some features that could be added later include:

* Sort students by score.
* Search by only name instead of checking both name and score.
* Use CSV or JSON instead of plain text.
* Add a graphical user interface (GUI).
* Handle invalid input more safely.

---

## Author
Made by Nikan
Made as a Python practice project for learning file handling and basic student record management.
