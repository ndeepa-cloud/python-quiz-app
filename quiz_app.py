
import json
import tkinter as tk
from tkinter import messagebox

with open("questions.json") as f:
    QUESTIONS = json.load(f)

class QuizApp:
    def __init__(self, root):
        self.root = root
        root.title("Python Quiz App")
        self.score = 0
        self.index = 0
        self.var = tk.IntVar(value=-1)

        self.question_lbl = tk.Label(root, text="", font=("Arial", 14), wraplength=480, justify="left")
        self.question_lbl.pack(padx=16, pady=12, anchor="w")

        self.radio_buttons = []
        for i in range(4):
            rb = tk.Radiobutton(root, text="", variable=self.var, value=i, anchor="w", justify="left")
            rb.pack(fill="x", padx=24, pady=4)
            self.radio_buttons.append(rb)

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=12, fill="x")
        self.prev_btn = tk.Button(btn_frame, text="Previous", command=self.prev_q)
        self.prev_btn.pack(side="left", padx=6)
        self.submit_btn = tk.Button(btn_frame, text="Submit", command=self.submit)
        self.submit_btn.pack(side="right", padx=6)
        self.next_btn = tk.Button(btn_frame, text="Next", command=self.next_q)
        self.next_btn.pack(side="right", padx=6)

        self.status = tk.Label(root, text="", fg="gray")
        self.status.pack(padx=16, pady=6, anchor="w")

        self.selections = [-1] * len(QUESTIONS)
        self.render()

    def render(self):
        q = QUESTIONS[self.index]
        self.question_lbl.config(text=f"Q{self.index+1}. {q['q']}")
        for i, choice in enumerate(q["choices"]):
            self.radio_buttons[i].config(text=choice)
        self.var.set(self.selections[self.index])
        self.status.config(text=f"Question {self.index+1} of {len(QUESTIONS)}")

    def next_q(self):
        self.selections[self.index] = self.var.get()
        if self.index < len(QUESTIONS)-1:
            self.index += 1
            self.render()

    def prev_q(self):
        self.selections[self.index] = self.var.get()
        if self.index > 0:
            self.index -= 1
            self.render()

    def submit(self):
        self.selections[self.index] = self.var.get()
        if -1 in self.selections:
            if not messagebox.askyesno("Incomplete", "Some questions are unanswered. Submit anyway?"):
                return
        score = 0
        for i, q in enumerate(QUESTIONS):
            if self.selections[i] == q["answer"]:
                score += 1
        messagebox.showinfo("Result", f"You scored {score}/{len(QUESTIONS)}")
        self.root.quit()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
