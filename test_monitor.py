import tkinter as tk

from event_monitor import EventMonitor

root = tk.Tk()
root.title("Event Monitor Test")
root.geometry("500x300")

text = tk.Text(root)
text.pack(fill="both", expand=True)

monitor = EventMonitor(
    output_callback=lambda msg:
    text.insert("end", msg + "\n")
)

root.bind(
    "<Key>",
    monitor.handle_keypress
)

root.mainloop()