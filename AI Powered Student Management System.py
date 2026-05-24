from tkinter import *
from tkinter import ttk, messagebox
from datetime import datetime

# ========================= MAIN WINDOW ========================= #

root = Tk()

screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

root.geometry(f"{screen_width}x{screen_height}+0+0")

root.title("AI Powered Student Management System")

# ========================= MODERN PURPLE AI THEME ========================= #

# Light Mode
LIGHT_BG = "#f5f3ff"

LIGHT_FRAME = "#ffffff"

HEADER_LIGHT = "#6f42c1"

TITLE_COLOR = "#4b2e83"

BUTTON_GREEN = "#7b2cbf"

BUTTON_RED = "#e63946"

BUTTON_BLUE = "#6f42c1"

BUTTON_DARK = "#343a40"

TEXT_LIGHT = "#000000"

# Dark Mode
DARK_BG = "#1a1625"

DARK_FRAME = "#241b35"

HEADER_DARK = "#120f1a"

TEXT_DARK = "#ffffff"

ENTRY_DARK = "#312244"

TREE_DARK = "#2b203f"

dark_mode = False

root.configure(bg=LIGHT_BG)

# ========================= FUNCTIONS ========================= #

def calculate_grade(avg):

    if avg >= 90:
        return "A+"

    elif avg >= 75:
        return "A"

    elif avg >= 60:
        return "B"

    elif avg >= 40:
        return "C"

    else:
        return "Fail"

# ========================= AI WEAK SUBJECT DETECTION ========================= #

def detect_weak_subject(marks_dict):

    weak_subject = min(
        marks_dict,
        key=marks_dict.get
    )

    strong_subject = max(
        marks_dict,
        key=marks_dict.get
    )

    return weak_subject, strong_subject

# ========================= AI SUGGESTIONS ========================= #

def generate_ai_suggestion(avg, weak_subject):

    if avg >= 85:

        suggestion = (
            "Excellent performance. "
            f"Continue improving in {weak_subject}."
        )

    elif avg >= 70:

        suggestion = (
            "Good performance. "
            f"Focus more on {weak_subject} "
            "to improve your grades."
        )

    elif avg >= 50:

        suggestion = (
            "Average performance. "
            f"Practice {weak_subject} daily."
        )

    else:

        suggestion = (
            "Poor performance. "
            f"Need serious improvement in {weak_subject}."
        )

    return suggestion

# ========================= CLEAR FIELDS ========================= #

def clear_fields():

    roll_var.set("")
    name_var.set("")
    age_var.set("")
    course_var.set("")

    python_var.set("")
    daa_var.set("")
    ds_var.set("")
    wt_var.set("")
    toafl_var.set("")
    dbms_var.set("")
    cn_var.set("")

# ========================= ADD STUDENT ========================= #

def add_student():

    try:

        roll = roll_var.get()
        name = name_var.get()
        age = age_var.get()
        course = course_var.get()

        # ================= VALIDATIONS ================= #

        if not roll.isdigit():

            messagebox.showerror(
                "Invalid Input",
                "Roll Number must contain only numbers"
            )

            return

        if not name.replace(" ", "").isalpha():

            messagebox.showerror(
                "Invalid Input",
                "Name must contain only alphabets"
            )

            return

        if not age.isdigit():

            messagebox.showerror(
                "Invalid Input",
                "Age must contain only numbers"
            )

            return

        if not course.replace(" ", "").isalpha():

            messagebox.showerror(
                "Invalid Input",
                "Course must contain only alphabets"
            )

            return

        # ================= MARKS ================= #

        py = int(python_var.get())
        daa = int(daa_var.get())
        ds = int(ds_var.get())
        wt = int(wt_var.get())
        toafl = int(toafl_var.get())
        dbms = int(dbms_var.get())
        cn = int(cn_var.get())

        # ================= MARKS VALIDATION ================= #

        marks_list = [
            py,
            daa,
            ds,
            wt,
            toafl,
            dbms,
            cn
        ]

        for mark in marks_list:

            if mark < 0 or mark > 100:

                messagebox.showerror(
                    "Invalid Marks",
                    "Marks must be between 0 and 100"
                )

                return

        # ================= SUBJECT DICTIONARY ================= #

        marks_dict = {

            "Python": py,

            "DAA": daa,

            "Data Structure": ds,

            "Web Technology": wt,

            "TOAFL": toafl,

            "DBMS": dbms,

            "Computer Networks": cn
        }

        # ================= AI ANALYSIS ================= #

        weak_subject, strong_subject = detect_weak_subject(
            marks_dict
        )

        avg = round(
            (py + daa + ds + wt + toafl + dbms + cn) / 7,
            2
        )

        grade = calculate_grade(avg)

        ai_suggestion = generate_ai_suggestion(
            avg,
            weak_subject
        )

        created = datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )

        # ================= INSERT IN NUMERICAL ORDER ================= #

        all_items = tree.get_children()

        inserted = False

        for item in all_items:

            existing_roll = int(
                tree.item(item)["values"][0]
            )

            if int(roll) < existing_roll:

                tree.insert(
                    "",
                    tree.index(item),
                    values=(
                        roll,
                        name,
                        age,
                        course,
                        avg,
                        grade,
                        weak_subject,
                        strong_subject,
                        ai_suggestion,
                        created
                    )
                )

                inserted = True

                break

        if not inserted:

            tree.insert(
                "",
                END,
                values=(
                    roll,
                    name,
                    age,
                    course,
                    avg,
                    grade,
                    weak_subject,
                    strong_subject,
                    ai_suggestion,
                    created
                )
            )

        # ================= AI POPUP ================= #

        analysis_message = (
            f"Strongest Subject: {strong_subject}\n\n"
            f"Weakest Subject: {weak_subject}\n\n"
            f"AI Suggestion:\n{ai_suggestion}"
        )

        messagebox.showinfo(
            "AI Performance Analysis",
            analysis_message
        )

        clear_fields()

    except:

        messagebox.showerror(
            "Error",
            "Marks fields must contain only numbers"
        )

# ========================= DELETE STUDENT ========================= #

def delete_student():

    selected = tree.selection()

    if not selected:

        messagebox.showwarning(
            "Warning",
            "Please select a student"
        )

        return

    tree.delete(selected)

    messagebox.showinfo(
        "Deleted",
        "Student Deleted Successfully"
    )

# ========================= CLEAR ALL ========================= #

def clear_all():

    for item in tree.get_children():

        tree.delete(item)

    messagebox.showinfo(
        "Success",
        "All Records Cleared"
    )

# ========================= DARK MODE ========================= #

def toggle_dark_mode():

    global dark_mode

    dark_mode = not dark_mode

    if dark_mode:

        root.configure(bg=DARK_BG)

        main_frame.configure(bg=DARK_BG)

        left_container.configure(bg=DARK_BG)

        left_canvas.configure(bg=DARK_FRAME)

        left_frame.configure(bg=DARK_FRAME)

        right_frame.configure(bg=DARK_FRAME)

        tree_frame.configure(bg=DARK_FRAME)

        header_frame.configure(bg=HEADER_DARK)

        header.configure(
            bg=HEADER_DARK,
            fg=TEXT_DARK
        )

        student_info.configure(
            bg=HEADER_DARK,
            fg=TEXT_DARK
        )

        title.configure(
            bg=DARK_FRAME,
            fg=TEXT_DARK
        )

        button_frame.configure(bg=DARK_FRAME)

        dark_btn.configure(
            bg=BUTTON_BLUE,
            fg="white"
        )

        for widget in left_frame.winfo_children():

            if isinstance(widget, Label):

                widget.configure(
                    bg=DARK_FRAME,
                    fg=TEXT_DARK
                )

            elif isinstance(widget, Entry):

                widget.configure(
                    bg=ENTRY_DARK,
                    fg=TEXT_DARK,
                    insertbackground="white"
                )

        style.configure(
            "Treeview",
            background=TREE_DARK,
            foreground="white",
            fieldbackground=TREE_DARK
        )

    else:

        root.configure(bg=LIGHT_BG)

        main_frame.configure(bg=LIGHT_BG)

        left_container.configure(bg=LIGHT_BG)

        left_canvas.configure(bg=LIGHT_FRAME)

        left_frame.configure(bg=LIGHT_FRAME)

        right_frame.configure(bg=LIGHT_FRAME)

        tree_frame.configure(bg=LIGHT_FRAME)

        header_frame.configure(bg=HEADER_LIGHT)

        header.configure(
            bg=HEADER_LIGHT,
            fg="white"
        )

        student_info.configure(
            bg=HEADER_LIGHT,
            fg="white"
        )

        title.configure(
            bg=LIGHT_FRAME,
            fg=TITLE_COLOR
        )

        button_frame.configure(bg=LIGHT_FRAME)

        dark_btn.configure(
            bg=BUTTON_DARK,
            fg="white"
        )

        for widget in left_frame.winfo_children():

            if isinstance(widget, Label):

                widget.configure(
                    bg=LIGHT_FRAME,
                    fg=TEXT_LIGHT
                )

            elif isinstance(widget, Entry):

                widget.configure(
                    bg="white",
                    fg="black",
                    insertbackground="black"
                )

        style.configure(
            "Treeview",
            background="white",
            foreground="black",
            fieldbackground="white"
        )

# ========================= LOGIN SYSTEM ========================= #

def login():

    username = username_var.get()
    password = password_var.get()

    if username == "admin" and password == "1234":

        login_window.destroy()

        root.deiconify()

    else:

        messagebox.showerror(
            "Login Failed",
            "Invalid Username or Password"
        )

# Hide Main Window
root.withdraw()

# ========================= LOGIN WINDOW ========================= #

login_window = Toplevel()

login_window.title("Login System")

login_window.geometry("400x300")

login_window.configure(bg="white")

login_window.resizable(False, False)

x = (screen_width // 2) - (400 // 2)
y = (screen_height // 2) - (300 // 2)

login_window.geometry(f"400x300+{x}+{y}")

# Login Title
Label(
    login_window,
    text="Login System",
    font=("Arial", 22, "bold"),
    bg="white",
    fg=HEADER_LIGHT
).pack(pady=20)

username_var = StringVar()
password_var = StringVar()

# Username
Label(
    login_window,
    text="Username",
    font=("Arial", 12, "bold"),
    bg="white"
).pack(pady=5)

Entry(
    login_window,
    textvariable=username_var,
    font=("Arial", 12),
    width=25
).pack()

# Password
Label(
    login_window,
    text="Password",
    font=("Arial", 12, "bold"),
    bg="white"
).pack(pady=5)

Entry(
    login_window,
    textvariable=password_var,
    show="*",
    font=("Arial", 12),
    width=25
).pack()

# Login Button
Button(
    login_window,
    text="Login",
    font=("Arial", 12, "bold"),
    bg=BUTTON_BLUE,
    fg="white",
    width=15,
    command=login
).pack(pady=20)

# ========================= HEADER ========================= #

header_frame = Frame(
    root,
    bg=HEADER_LIGHT
)

header_frame.pack(fill=X)

# Project Title
header = Label(
    header_frame,
    text="AI Powered Student Management System",
    font=("Arial", 24, "bold"),
    bg=HEADER_LIGHT,
    fg="white",
    pady=10
)

header.pack()

# Student Details
student_info = Label(
    header_frame,
    text=(
        "Chirag Teotia\n"
        "2300320120083\n"
        "B-Tech (Computer Science)\n"
        "ABES Engineering College, Ghaziabad"
    ),
    font=("Arial", 11, "bold"),
    bg=HEADER_LIGHT,
    fg="white",
    justify=CENTER
)

student_info.pack(pady=(0, 10))

# ========================= MAIN FRAME ========================= #

main_frame = Frame(
    root,
    bg=LIGHT_BG
)

main_frame.pack(fill=BOTH, expand=True)

# ========================= LEFT CONTAINER ========================= #

left_container = Frame(
    main_frame,
    bg=LIGHT_BG
)

left_container.pack(
    side=LEFT,
    fill=Y,
    padx=10,
    pady=10
)

# Canvas
left_canvas = Canvas(
    left_container,
    width=430,
    height=700,
    bg="white",
    highlightthickness=0
)

left_canvas.pack(
    side=LEFT,
    fill=BOTH,
    expand=True
)

# Scrollbar
left_scrollbar = Scrollbar(
    left_container,
    orient=VERTICAL,
    command=left_canvas.yview
)

left_scrollbar.pack(
    side=RIGHT,
    fill=Y
)

left_canvas.configure(
    yscrollcommand=left_scrollbar.set
)

# ========================= LEFT FRAME ========================= #

left_frame = Frame(
    left_canvas,
    bg="white",
    bd=2,
    relief=RIDGE
)

left_canvas.create_window(
    (0, 0),
    window=left_frame,
    anchor="nw"
)

# ========================= SCROLLING ========================= #

def configure_scroll(event):

    left_canvas.configure(
        scrollregion=left_canvas.bbox("all")
    )

left_frame.bind(
    "<Configure>",
    configure_scroll
)

def on_mousewheel(event):

    left_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

left_canvas.bind_all(
    "<MouseWheel>",
    on_mousewheel
)

# ========================= RIGHT FRAME ========================= #

right_frame = Frame(
    main_frame,
    bg="white",
    bd=2,
    relief=RIDGE
)

right_frame.pack(
    side=RIGHT,
    fill=BOTH,
    expand=True,
    padx=10,
    pady=10
)

# ========================= TITLE ========================= #

title = Label(
    left_frame,
    text="Student Details",
    font=("Arial", 18, "bold"),
    bg="white",
    fg=TITLE_COLOR
)

title.pack(pady=15)

# ========================= DARK MODE BUTTON ========================= #

dark_btn = Button(
    left_frame,
    text="🌙 Toggle Dark Mode",
    font=("Arial", 11, "bold"),
    bg=BUTTON_DARK,
    fg="white",
    width=32,
    command=toggle_dark_mode
)

dark_btn.pack(pady=10)

# ========================= VARIABLES ========================= #

roll_var = StringVar()
name_var = StringVar()
age_var = StringVar()
course_var = StringVar()

python_var = StringVar()
daa_var = StringVar()
ds_var = StringVar()
wt_var = StringVar()
toafl_var = StringVar()
dbms_var = StringVar()
cn_var = StringVar()

# ========================= INPUT FIELDS ========================= #

fields = [

    ("Roll No", roll_var),
    ("Name", name_var),
    ("Age", age_var),
    ("Course", course_var),

    ("Python", python_var),

    ("Design and Analysis of Algorithm", daa_var),

    ("Data Structure", ds_var),

    ("Web Technology", wt_var),

    ("Theory of Automata and Formal Language", toafl_var),

    ("Database Management System", dbms_var),

    ("Computer Networks", cn_var)
]

for text, var in fields:

    Label(
        left_frame,
        text=text,
        font=("Arial", 11, "bold"),
        bg="white"
    ).pack(
        anchor="w",
        padx=20,
        pady=(8, 2)
    )

    Entry(
        left_frame,
        textvariable=var,
        font=("Arial", 11),
        width=32
    ).pack(
        padx=20,
        pady=4
    )

# ========================= BUTTON FRAME ========================= #

button_frame = Frame(
    left_frame,
    bg="white"
)

button_frame.pack(pady=20)

# Add Button
Button(
    button_frame,
    text="Add Student",
    font=("Arial", 11, "bold"),
    bg=BUTTON_GREEN,
    fg="white",
    width=15,
    command=add_student
).grid(row=0, column=0, padx=5, pady=5)

# Delete Button
Button(
    button_frame,
    text="Delete",
    font=("Arial", 11, "bold"),
    bg=BUTTON_RED,
    fg="white",
    width=15,
    command=delete_student
).grid(row=0, column=1, padx=5, pady=5)

# Clear Button
Button(
    button_frame,
    text="Clear All",
    font=("Arial", 11, "bold"),
    bg=BUTTON_BLUE,
    fg="white",
    width=32,
    command=clear_all
).grid(row=1, column=0, columnspan=2, pady=10)

# ========================= TREEVIEW FRAME ========================= #

tree_frame = Frame(
    right_frame,
    bg="white"
)

tree_frame.pack(fill=BOTH, expand=True)

# Scrollbars
tree_scroll_y = Scrollbar(
    tree_frame,
    orient=VERTICAL
)

tree_scroll_x = Scrollbar(
    tree_frame,
    orient=HORIZONTAL
)

# ========================= TREEVIEW ========================= #

tree = ttk.Treeview(
    tree_frame,
    columns=(
        "Roll",
        "Name",
        "Age",
        "Course",
        "Average",
        "Grade",
        "Weak",
        "Strong",
        "Suggestion",
        "Created"
    ),
    yscrollcommand=tree_scroll_y.set,
    xscrollcommand=tree_scroll_x.set
)

tree_scroll_y.config(command=tree.yview)
tree_scroll_x.config(command=tree.xview)

tree_scroll_y.pack(side=RIGHT, fill=Y)
tree_scroll_x.pack(side=BOTTOM, fill=X)

tree.pack(side=LEFT, fill=BOTH, expand=True)

# ========================= HEADINGS ========================= #

tree.heading("#0", text="")

tree.heading("Roll", text="Roll No")
tree.heading("Name", text="Name")
tree.heading("Age", text="Age")
tree.heading("Course", text="Course")
tree.heading("Average", text="Average")
tree.heading("Grade", text="Grade")
tree.heading("Weak", text="Weak Subject")
tree.heading("Strong", text="Strong Subject")
tree.heading("Suggestion", text="AI Suggestion")
tree.heading("Created", text="Created At")

# ========================= COLUMNS ========================= #

tree.column("#0", width=0, stretch=NO)

tree.column("Roll", width=100)
tree.column("Name", width=180)
tree.column("Age", width=80)
tree.column("Course", width=180)
tree.column("Average", width=100)
tree.column("Grade", width=100)
tree.column("Weak", width=160)
tree.column("Strong", width=160)
tree.column("Suggestion", width=500)
tree.column("Created", width=220)

# ========================= STYLE ========================= #

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    font=("Arial", 11),
    rowheight=35
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 12, "bold"),
    background=HEADER_LIGHT,
    foreground="white"
)

# ========================= RUN APPLICATION ========================= #

root.mainloop()