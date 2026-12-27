"""Application window menu bar."""
import tkinter as tk

from .. import __version__


def build_window_menu(app):
    menu_bar = tk.Menu(app.root)
    help_menu = tk.Menu(menu_bar, tearoff=False)
    help_menu.add_command(label=f"Version {__version__}", state="disabled")
    menu_bar.add_cascade(label="Help", menu=help_menu)
    app.root.configure(menu=menu_bar)