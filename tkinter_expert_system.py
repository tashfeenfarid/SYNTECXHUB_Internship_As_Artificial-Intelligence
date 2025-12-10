"""
Tkinter GUI for Rule-Based Expert System (Forward Chaining)
Internship Project - Artificial Intelligence
"""
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox

class ExpertSystem:
    def __init__(self):
        self.facts = set()
        self.rules = []
        self.log = []

    def add_fact(self, fact):
        if fact:
            self.facts.add(fact)

    def add_rule(self, conditions, conclusion):
        self.rules.append({"conditions": set(conditions), "conclusion": conclusion})

    def forward_chain(self):
        new_fact_added = True
        while new_fact_added:
            new_fact_added = False
            for rule in self.rules:
                if rule["conclusion"] in self.facts:
                    continue
                if rule["conditions"].issubset(self.facts):
                    self.facts.add(rule["conclusion"])
                    new_fact_added = True
                    self.log.append(f"Rule Fired: IF {' AND '.join(rule['conditions'])} THEN {rule['conclusion']} (Added)")
        return self.facts

    def reset(self):
        self.facts = set()
        self.log = []

def build_medical_es(es):
    es.add_rule(["fever", "cough"], "flu")
    es.add_rule(["headache", "nausea"], "migraine")
    es.add_rule(["flu", "body_pain"], "severe_flu")
    es.add_rule(["severe_flu"], "need_doctor")
    es.add_rule(["migraine"], "rest_required")

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rule-Based Expert System - Forward Chaining")
        self.geometry("800x600")
        self.resizable(False, False)

        self.es = ExpertSystem()
        build_medical_es(self.es)

        self._build_ui()

    def _build_ui(self):
        frm = ttk.Frame(self, padding=12)
        frm.pack(fill=tk.BOTH, expand=True)

        # Facts entry
        lbl = ttk.Label(frm, text="Enter facts / symptoms (comma separated):")
        lbl.pack(anchor=tk.W)
        self.entry = ttk.Entry(frm, width=80)
        self.entry.pack(fill=tk.X, pady=4)

        btn_frame = ttk.Frame(frm)
        btn_frame.pack(fill=tk.X, pady=6)

        add_btn = ttk.Button(btn_frame, text="Add Facts", command=self.add_facts)
        add_btn.pack(side=tk.LEFT, padx=4)
        infer_btn = ttk.Button(btn_frame, text="Run Inference", command=self.run_inference)
        infer_btn.pack(side=tk.LEFT, padx=4)
        reset_btn = ttk.Button(btn_frame, text="Reset", command=self.reset_all)
        reset_btn.pack(side=tk.LEFT, padx=4)
        export_btn = ttk.Button(btn_frame, text="Export Log", command=self.export_log)
        export_btn.pack(side=tk.LEFT, padx=4)

        # Facts list
        facts_lbl = ttk.Label(frm, text="Current Facts:")
        facts_lbl.pack(anchor=tk.W, pady=(8,0))
        self.facts_box = scrolledtext.ScrolledText(frm, height=6, state='disabled')
        self.facts_box.pack(fill=tk.X, pady=4)

        # Inferred facts / Log
        infer_lbl = ttk.Label(frm, text="Inference Log:")
        infer_lbl.pack(anchor=tk.W, pady=(8,0))
        self.log_box = scrolledtext.ScrolledText(frm, height=12, state='disabled')
        self.log_box.pack(fill=tk.BOTH, expand=True, pady=4)

    def add_facts(self):
        text = self.entry.get().strip()
        if not text:
            messagebox.showinfo("Info", "Please enter at least one fact.")
            return
        facts = [f.strip().lower() for f in text.split(",") if f.strip()]
        for f in facts:
            self.es.add_fact(f)
        self.entry.delete(0, tk.END)
        self._refresh_facts_display()

    def run_inference(self):
        before = set(self.es.facts)
        conclusions = self.es.forward_chain()
        if conclusions == before:
            messagebox.showinfo("Result", "No new facts could be inferred.")
        self._refresh_facts_display()
        self._refresh_log_display()

    def reset_all(self):
        self.es.reset()
        build_medical_es(self.es)
        self._refresh_facts_display()
        self._refresh_log_display()
        messagebox.showinfo("Reset", "Facts and logs have been reset to initial state.")

    def _refresh_facts_display(self):
        self.facts_box.config(state='normal')
        self.facts_box.delete('1.0', tk.END)
        for f in sorted(self.es.facts):
            self.facts_box.insert(tk.END, f"- {f}\n")
        self.facts_box.config(state='disabled')

    def _refresh_log_display(self):
        self.log_box.config(state='normal')
        self.log_box.delete('1.0', tk.END)
        for entry in self.es.log:
            self.log_box.insert(tk.END, entry + "\n")
        self.log_box.config(state='disabled')

    def export_log(self):
        path = Path.home() / "expert_system_log.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write("Facts:\n")
            for fact in sorted(self.es.facts):
                f.write(f"- {fact}\n")
            f.write("\nInference Log:\n")
            for entry in self.es.log:
                f.write(entry + "\n")
        messagebox.showinfo("Exported", f"Log exported to: {path}")

if __name__ == "__main__":
    app = App()
    app.mainloop()
