"""
app.py
Main GUI Application
Keystroke Event Visualizer
"""

import tkinter as tk
from tkinter import ttk, messagebox

from database import (
    create_database,
    get_total_keystrokes,
    get_all_keystrokes,
    delete_history
)

from event_monitor import EventMonitor

from report_generator import (
    export_csv,
    export_text_report
)

# Create Database
create_database()


class KeystrokeVisualizer:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Keystroke Event Visualizer"
        )

        self.root.geometry(
            "1000x700"
        )

        self.monitor = EventMonitor(
            output_callback=self.add_event,
            counter_callback=self.update_counter
        )

        self.create_widgets()

        self.root.bind(
            "<Key>",
            self.monitor.handle_keypress
        )

    def create_widgets(self):

        title = tk.Label(
            self.root,
            text="Keystroke Event Visualizer",
            font=("Arial", 18, "bold")
        )

        title.pack(pady=10)

        stats_frame = tk.Frame(
            self.root
        )

        stats_frame.pack(pady=5)

        self.total_label = tk.Label(
            stats_frame,
            text="Total Events: 0",
            font=("Arial", 12)
        )

        self.total_label.pack()

        self.event_box = tk.Text(
            self.root,
            width=120,
            height=25
        )

        self.event_box.pack(
            padx=10,
            pady=10
        )

        button_frame = tk.Frame(
            self.root
        )

        button_frame.pack(
            pady=10
        )

        csv_btn = tk.Button(
            button_frame,
            text="Export CSV",
            command=self.export_csv_report
        )

        csv_btn.grid(
            row=0,
            column=0,
            padx=5
        )

        txt_btn = tk.Button(
            button_frame,
            text="Export TXT",
            command=self.export_txt_report
        )

        txt_btn.grid(
            row=0,
            column=1,
            padx=5
        )

        history_btn = tk.Button(
            button_frame,
            text="Load History",
            command=self.load_history
        )

        history_btn.grid(
            row=0,
            column=2,
            padx=5
        )

        clear_btn = tk.Button(
            button_frame,
            text="Clear History",
            command=self.clear_history
        )

        clear_btn.grid(
            row=0,
            column=3,
            padx=5
        )

        info_label = tk.Label(
            self.root,
            text=(
                "Click inside this window and press keys.\n"
                "Only keystrokes within this application are recorded."
            ),
            fg="blue"
        )

        info_label.pack(
            pady=10
        )

    def add_event(self, message):

        self.event_box.insert(
            tk.END,
            message + "\n"
        )

        self.event_box.see(
            tk.END
        )

    def update_counter(self, count):

        self.total_label.config(
            text=f"Total Events: {count}"
        )

    def load_history(self):

        self.event_box.delete(
            1.0,
            tk.END
        )

        records = get_all_keystrokes()

        if not records:

            self.event_box.insert(
                tk.END,
                "No history found.\n"
            )

            return

        for row in records:

            self.event_box.insert(
                tk.END,
                f"ID: {row[0]} | "
                f"Key: {row[1]} | "
                f"Time: {row[2]}\n"
            )

    def clear_history(self):

        confirm = messagebox.askyesno(
            "Confirm",
            "Delete all history?"
        )

        if not confirm:
            return

        delete_history()

        self.event_box.delete(
            1.0,
            tk.END
        )

        self.total_label.config(
            text="Total Events: 0"
        )

        self.monitor.reset_counter()

        messagebox.showinfo(
            "Success",
            "History Deleted"
        )

    def export_csv_report(self):

        filename = export_csv()

        messagebox.showinfo(
            "Export Complete",
            f"CSV Saved:\n{filename}"
        )

    def export_txt_report(self):

        filename = export_text_report()

        messagebox.showinfo(
            "Export Complete",
            f"TXT Saved:\n{filename}"
        )


if __name__ == "__main__":

    root = tk.Tk()

    app = KeystrokeVisualizer(
        root
    )

    root.mainloop()