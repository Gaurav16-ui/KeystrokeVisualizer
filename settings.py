"""
settings.py
Configuration File for Keystroke Event Visualizer
"""

# Application Information
APP_NAME = "Keystroke Event Visualizer"
APP_VERSION = "1.0"

# Database Settings
DATABASE_PATH = "database/keystrokes.db"

# Report Settings
REPORT_FOLDER = "reports"
CSV_REPORT = "reports/keystrokes.csv"
TEXT_REPORT = "reports/keystroke_report.txt"

# Log Settings
LOG_FOLDER = "logs"
LOG_FILE = "logs/application.log"

# GUI Settings
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700

# Theme Settings
THEME = {
    "background": "#f5f5f5",
    "foreground": "#000000",
    "button_bg": "#4CAF50",
    "button_fg": "#FFFFFF",
    "text_bg": "#FFFFFF",
    "text_fg": "#000000"
}

# Statistics Settings
MAX_RECENT_EVENTS = 100

# Export Settings
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# Dashboard Labels
LABELS = {
    "total_keys": "Total Keystrokes",
    "recent_keys": "Recent Events",
    "database_status": "Database Status",
    "monitor_status": "Monitoring Status"
}

# Supported Special Keys
SPECIAL_KEYS = {
    "Return": "ENTER",
    "space": "SPACE",
    "BackSpace": "BACKSPACE",
    "Tab": "TAB",
    "Escape": "ESC",
    "Delete": "DELETE",
    "Shift_L": "SHIFT",
    "Shift_R": "SHIFT",
    "Control_L": "CTRL",
    "Control_R": "CTRL",
    "Alt_L": "ALT",
    "Alt_R": "ALT"
}