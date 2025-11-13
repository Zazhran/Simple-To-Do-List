
## 📝 Simple Task Manager (Python)

A tiny and cheerful Python program that helps you manage your daily tasks right from the terminal!
Add, view, or clear your tasks — and it even celebrates when you have none left! 🎉

---

### 💡 Features

* ➕ Add as many tasks as you want
* 📋 View your to-do list instantly
* 🧹 Clear all tasks in one go
* 😸 Cute little “Yippiee” message when your list is empty

---

### 🧠 How It Works

The program stores your tasks in a Python **list** and interacts through simple user inputs:

```python
tasks = []
```

It uses:

* `append()` → to add new tasks
* `len()` → to check how many tasks are in your list
* A `while` loop → so the program keeps running until you choose to exit

---

### 💻 Example Output

```bash
What do you want to do? (add/view/clear/exit): add
Enter a task: Finish my assignment
Task added!

What do you want to do? (add/view/clear/exit): view
1. Finish my assignment

What do you want to do? (add/view/clear/exit): clear
All tasks cleared!

What do you want to do? (add/view/clear/exit): view
Yippiee, you got no tasks! :>
```

---

### 🚀 How to Run

1. Make sure you have Python installed (version 3.x)
2. Open your terminal or VS Code
3. Run the script:

   ```bash
   python task_manager.py
   ```
4. Start managing your tasks! ✨

---

### 🧃 Future Ideas

* Save tasks to a file so they don’t disappear when you close the program
* Add a “delete one task” option
* Add task priorities (low, medium, high)

---

