from flask import Flask, render_template, redirect, request
from gmail_service import get_emails, generate_summary
from database import init_db, get_connection

app = Flask(__name__)
init_db()


@app.route("/")
def inbox():
    filter_type = request.args.get("filter", "all")

    emails = get_emails()

    conn = get_connection()
    cursor = conn.cursor()

    # insert emails into DB only once
    cursor.execute("SELECT COUNT(*) FROM tasks")
    count = cursor.fetchone()[0]

    if count == 0:
        for email in emails:
            cursor.execute("""
            INSERT INTO tasks (subject, sender, date, priority, status, summary)
            VALUES (?, ?, ?, ?, ?, ?)
            """, (
                email["subject"],
                email["sender"],
                email["date"],
                email["priority"],
                "Pending",
                generate_summary(email["subject"])
            ))

    conn.commit()

    # filtering
    if filter_type == "all":
        cursor.execute("SELECT * FROM tasks")
    else:
        cursor.execute("SELECT * FROM tasks WHERE priority=?", (filter_type,))

    rows = cursor.fetchall()
    conn.close()

    tasks = []
    for r in rows:
        tasks.append({
            "id": r[0],
            "subject": r[1],
            "sender": r[2],
            "date": r[3],
            "priority": r[4],
            "status": r[5],
            "summary": r[6]
        })

    return render_template("inbox.html", tasks=tasks)


@app.route("/complete/<int:task_id>")
def complete(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("UPDATE tasks SET status='Completed' WHERE id=?", (task_id,))
    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/undo/<int:task_id>")
def undo(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("UPDATE tasks SET status='Pending' WHERE id=?", (task_id,))
    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)