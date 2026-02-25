from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Load tasks from file at startup
try:
    with open("tasks.txt", "r") as f:
        tasks = [line.strip() for line in f.readlines()]
except FileNotFoundError:
    tasks = []

# Save tasks to file
def save_tasks():
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(task + "\n")

@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    task = request.form.get("task")
    if task:
        tasks.append(task)
        save_tasks()  # Save immediately
    return redirect("/")

@app.route("/delete/<int:task_index>")
def delete_task(task_index):
    try:
        removed = tasks.pop(task_index)
        save_tasks()  # Save immediately
    except IndexError:
        pass
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)

