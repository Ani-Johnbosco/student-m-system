from tkinter import *
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import pymysql
import pymysql.cursors

# DB settings (match Signup.py)
DB_HOST = "localhost"
DB_USER = "root"
DB_PASSWORD = "house2121"
DB_NAME = "signup"

# Dark theme colors
_BG = "#220226"
_PANEL = "#070707"
_CARD = "#030303"
_ENTRY_BG = "#313335"
_ENTRY_FG = "#e6e6e6"
_TEXT_FG = "#e6e6e6"
_BUTTON_BG = "#0f1010"
_BUTTON_ACTIVE = "#505459"
_HEADING = "#1c1d1d"
_SELECTION = "#400234"
_FONT = ("Segoe UI", 10)


def get_conn():
    conn = pymysql.connect(host=DB_HOST, user=DB_USER, password=DB_PASSWORD,
                           charset="utf8mb4", cursorclass=pymysql.cursors.DictCursor,
                           autocommit=False)
    try:
        with conn.cursor() as cur:
            cur.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;")
            cur.execute(f"USE `{DB_NAME}`;")
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS students (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    age INT NULL,
                    gender VARCHAR(50),
                    course VARCHAR(255)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
                """
            )
            conn.commit()
    except Exception:
        conn.close()
        raise
    return conn


def load_students():
    try:
        conn = get_conn()
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, age, gender, course FROM students ORDER BY id;")
            rows = cur.fetchall()
        conn.close()
        return rows
    except Exception as e:
        messagebox.showerror("Database Error", f"Unable to load students:\n{e}")
        return []


def insert_student(s):
    try:
        conn = get_conn()
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO students (name, age, gender, course) VALUES (%s,%s,%s,%s);",
                (s.get("name"), s.get("age"), s.get("gender"), s.get("course"))
            )
            last = cur.lastrowid
        conn.commit()
        conn.close()
        return last
    except Exception as e:
        messagebox.showerror("Database Error", f"Unable to add student:\n{e}")
        return None


def update_student(s):
    try:
        conn = get_conn()
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE students SET name=%s, age=%s, gender=%s, course=%s WHERE id=%s;",
                (s.get("name"), s.get("age"), s.get("gender"), s.get("course"), s.get("id"))
            )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        messagebox.showerror("Database Error", f"Unable to update student:\n{e}")
        return False


def delete_student_by_id(sid):
    try:
        conn = get_conn()
        with conn.cursor() as cur:
            cur.execute("DELETE FROM students WHERE id=%s;", (sid,))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        messagebox.showerror("Database Error", f"Unable to delete student:\n{e}")
        return False


def apply_dark_theme(root):
    root.configure(bg=_BG)
    style = ttk.Style()
    try:
        style.theme_use("clam")
    except Exception:
        pass
    style.configure("Treeview",
                    background=_CARD,
                    fieldbackground=_CARD,
                    foreground=_TEXT_FG,
                    rowheight=22,
                    font=_FONT)
    style.configure("Treeview.Heading",
                    background=_HEADING,
                    foreground=_TEXT_FG,
                    font=(_FONT[0], 10, "bold"))
    style.map("Treeview",
              background=[("selected", _SELECTION)],
              foreground=[("selected", "white")])
    style.configure("TButton", background=_BUTTON_BG, foreground=_TEXT_FG)
    style.configure("TLabel", background=_BG, foreground=_TEXT_FG)


def _entry_config(e):
    e.configure(bg=_ENTRY_BG, fg=_ENTRY_FG, insertbackground=_ENTRY_FG, relief="flat", highlightthickness=0)


class StudentDialog(simpledialog.Dialog):
    def __init__(self, parent, title=None, initial=None):
        self.initial = initial or {}
        super().__init__(parent, title=title)

    def body(self, master):
        master.configure(bg=_BG)
        lbl = {"bg": _BG, "fg": _TEXT_FG}
        tk.Label(master, text="Name:", **lbl).grid(row=0, column=0, sticky="w", pady=4, padx=6)
        tk.Label(master, text="Age:", **lbl).grid(row=1, column=0, sticky="w", pady=4, padx=6)
        tk.Label(master, text="Gender:", **lbl).grid(row=2, column=0, sticky="w", pady=4, padx=6)
        tk.Label(master, text="Course:", **lbl).grid(row=3, column=0, sticky="w", pady=4, padx=6)

        self.e_name = tk.Entry(master)
        self.e_age = tk.Entry(master)
        self.e_gender = tk.Entry(master)
        self.e_course = tk.Entry(master)

        self.e_name.grid(row=0, column=1, pady=4, padx=6)
        self.e_age.grid(row=1, column=1, pady=4, padx=6)
        self.e_gender.grid(row=2, column=1, pady=4, padx=6)
        self.e_course.grid(row=3, column=1, pady=4, padx=6)

        for e in (self.e_name, self.e_age, self.e_gender, self.e_course):
            _entry_config(e)

        if self.initial:
            self.e_name.insert(0, self.initial.get("name", ""))
            age_val = self.initial.get("age", "")
            self.e_age.insert(0, "" if age_val is None else str(age_val))
            self.e_gender.insert(0, self.initial.get("gender", ""))
            self.e_course.insert(0, self.initial.get("course", ""))

        return self.e_name

    def validate(self):
        name = self.e_name.get().strip()
        age = self.e_age.get().strip()
        if not name:
            messagebox.showwarning("Validation", "Name is required.")
            return False
        if age:
            try:
                a = int(age)
                if a < 0:
                    raise ValueError()
            except Exception:
                messagebox.showwarning("Validation", "Age must be a positive integer.")
                return False
        return True

    def apply(self):
        self.result = {
            "name": self.e_name.get().strip(),
            "age": self.e_age.get().strip(),
            "gender": self.e_gender.get().strip(),
            "course": self.e_course.get().strip(),
        }


class DashboardApp:
    def __init__(self, root):
        self.root = root
        root.title("Student Management Dashboard")
        root.geometry("900x520")
        icon=PhotoImage(file="writing.png")
        root.iconphoto(False,icon)
        apply_dark_theme(root)
        self.students = []

        left = tk.Frame(root, bg=_PANEL)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=8, pady=8)

        cols = ("id", "name", "age", "gender", "course")
        self.tree = ttk.Treeview(left, columns=cols, show="headings", selectmode="browse")
        for c in cols:
            self.tree.heading(c, text=c.title())
            self.tree.column(c, width=120 if c != "name" else 220, anchor=tk.CENTER)
        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.tree.tag_configure("odd", background=_CARD, foreground=_TEXT_FG)
        self.tree.tag_configure("even", background=_PANEL, foreground=_TEXT_FG)

        btn_frame = tk.Frame(left, bg=_PANEL)
        btn_frame.pack(fill=tk.X, pady=6)
        bconf = {"bg": _BUTTON_BG, "fg": _TEXT_FG, "activebackground": _BUTTON_ACTIVE, "relief": "flat", "bd": 0, "cursor": "hand2"}
        tk.Button(btn_frame, text="Add New", command=self.add_student, **bconf).pack(side=tk.LEFT, padx=4)
        tk.Button(btn_frame, text="Edit", command=self.edit_student, **bconf).pack(side=tk.LEFT, padx=4)
        tk.Button(btn_frame, text="Delete", command=self.delete_student, **bconf).pack(side=tk.LEFT, padx=4)
        tk.Button(btn_frame, text="Refresh", command=self.refresh, **bconf).pack(side=tk.LEFT, padx=4)

        right = tk.Frame(root, bg=_BG, width=300)
        right.pack(side=tk.RIGHT, fill=tk.Y, padx=8, pady=8)

        tk.Label(right, text="Selected Student", font=(None, 12, "bold"), bg=_BG, fg=_TEXT_FG).pack(pady=(0, 6))
        self.detail_vars = {k: tk.StringVar() for k in ("id", "name", "age", "gender", "course")}

        for key in ("id", "name", "age", "gender", "course"):
            row = tk.Frame(right, bg=_BG)
            row.pack(fill=tk.X, pady=4, padx=6)
            tk.Label(row, text=key.title() + ":", width=10, anchor="w", bg=_BG, fg=_TEXT_FG).pack(side=tk.LEFT)
            state = "readonly" if key == "id" else "normal"
            e = tk.Entry(row, textvariable=self.detail_vars[key], state=state)
            _entry_config(e)
            if state == "readonly":
                e.configure(state="readonly", readonlybackground=_ENTRY_BG)
            e.pack(side=tk.LEFT, fill=tk.X, expand=True)

        tk.Button(right, text="Clear Selection", command=self.clear_selection, **bconf).pack(pady=8)

        self.refresh()

    def refresh(self):
        self.students = load_students()
        for r in self.tree.get_children():
            self.tree.delete(r)
        for idx, s in enumerate(self.students):
            age_val = s.get("age") if s.get("age") is not None else ""
            tag = "even" if idx % 2 == 0 else "odd"
            self.tree.insert("", tk.END, iid=str(s.get("id")), values=(s.get("id"), s.get("name"), age_val, s.get("gender"), s.get("course")), tags=(tag,))

    def on_select(self, event=None):
        sel = self.tree.selection()
        if not sel:
            return
        sid = int(sel[0])
        student = next((s for s in self.students if s.get("id") == sid), None)
        if student:
            for k, var in self.detail_vars.items():
                val = student.get(k, "")
                if val is None:
                    val = ""
                var.set(str(val))

    def clear_selection(self):
        for var in self.detail_vars.values():
            var.set("")
        for r in self.tree.selection():
            self.tree.selection_remove(r)

    def add_student(self):
        dialog = StudentDialog(self.root, title="Add Student")
        student = dialog.result
        if not student:
            return
        obj = {
            "name": student.get("name"),
            "age": int(student.get("age")) if student.get("age") else None,
            "gender": student.get("gender"),
            "course": student.get("course"),
        }
        if insert_student(obj):
            self.refresh()

    def edit_student(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Edit Student", "Please select a student to edit.")
            return
        sid = int(sel[0])
        student = next((s for s in self.students if s.get("id") == sid), None)
        if not student:
            return
        dialog = StudentDialog(self.root, title="Edit Student", initial=student)
        new = dialog.result
        if not new:
            return
        upd = {
            "id": sid,
            "name": new.get("name"),
            "age": int(new.get("age")) if new.get("age") else None,
            "gender": new.get("gender"),
            "course": new.get("course"),
        }
        if update_student(upd):
            self.refresh()

    def delete_student(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Delete Student", "Please select a student to delete.")
            return
        sid = int(sel[0])
        if not messagebox.askyesno("Confirm", "Delete selected student?"):
            return
        if delete_student_by_id(sid):
            self.refresh()


def run_dashboard():
    root = tk.Tk()
    app = DashboardApp(root)
    root.mainloop()


if __name__ == "__main__":
    run_dashboard()
 