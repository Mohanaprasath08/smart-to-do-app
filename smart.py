
# SMART TO-DO & HABIT COMPANION  

tasks = []  
habits = {} 
daily_habit_done = set()  


def add_task():
    title = input("Enter task: ").strip()
    if not title:
        print("Task cannot be empty!")
        return
    tasks.append({"title": title, "done": False})
    print(f"Task added: {title}")


def view_tasks():
    if not tasks:
        print("No tasks added yet.")
        return
    print("\n--- Your Tasks ---")
    for i, t in enumerate(tasks, start=1):
        status = "✔" if t["done"] else "✗"
        print(f"{i}. {t['title']} [{status}]")
    print()


def mark_task_done():
    view_tasks()
    if not tasks:
        return
    try:
        num = int(input("Enter task number to mark as done: "))
        if 1 <= num <= len(tasks):
            tasks[num - 1]["done"] = True
            print("Task marked as done!")
        else:
            print("Invalid number!")
    except ValueError:
        print("Enter a valid number!")


def add_habit():
    name = input("Enter habit name: ").strip()
    if not name:
        print("Habit cannot be empty!")
        return
    if name in habits:
        print("Habit already exists!")
        return
    habits[name] = 0
    print(f"Habit added: {name}")


def view_habits():
    if not habits:
        print("No habits added yet.")
        return
    print("\n--- Your Habits & Streaks ---")
    for h, s in habits.items():
        today = "✔" if h in daily_habit_done else "✗"
        print(f"{h} → Streak: {s} | Today: {today}")
    print()


def complete_habit():
    view_habits()
    if not habits:
        return
    name = input("Enter habit to mark as completed: ").strip()
    if name in habits:
        if name not in daily_habit_done:
            daily_habit_done.add(name)
            habits[name] += 1
            print(f"Habit '{name}' marked done for today!")
        else:
            print("Already completed today!")
    else:
        print("Habit not found!")


def wellness_insight():
    if not tasks and not habits:
        print("Add tasks or habits to get insights!")
        return

    completed_tasks = sum(1 for t in tasks if t["done"])
    total_tasks = len(tasks)

    completed_habits = len(daily_habit_done)
    total_habits = len(habits)
    
    task_score = (completed_tasks / total_tasks * 100) if tasks else 0
    habit_score = (completed_habits / total_habits * 100) if habits else 0

    overall = (task_score + habit_score) / 2

    print("\n --- Daily Wellness Insight ---")
    print(f"Task Completion: {task_score:.1f}%")
    print(f"Habit Completion: {habit_score:.1f}%")
    print(f"Overall Score:   {overall:.1f}%")

    if overall == 100:
        print(" Perfect day! You're unstoppable!")
    elif overall >= 70:
        print(" Great job! Keep building momentum!")
    elif overall >= 40:
        print(" You're doing okay. Try finishing one more task!")
    else:
        print(" Slow day, but that's fine. Try again tomorrow!")

    print()


def menu():
    while True:
        print("\n--- SMART TO-DO & HABIT COMPANION ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Add Habit")
        print("5. View Habits")
        print("6. Complete Habit Today")
        print("7. Daily Wellness Insight")
        print("8. Exit")

        choice = input("Choose an option (1-8): ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_task_done()
        elif choice == "4":
            add_habit()
        elif choice == "5":
            view_habits()
        elif choice == "6":
            complete_habit()
        elif choice == "7":
            wellness_insight()
        elif choice == "8":
            print("Goodbye! Stay productive 🌟")
            break
        else:
            print("Invalid choice! Try again.")


# Start the app
menu()
