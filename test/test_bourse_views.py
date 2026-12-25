
import customtkinter as ctk
from views.bourse_views import BourseView

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("Test - Gestion des bourses")
app.geometry("1450x850")
app.minsize(1100, 700)

vue = BourseView(app)
vue.pack(fill="both", expand=True)

app.mainloop()
