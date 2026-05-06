import customtkinter as ctk

from tkinter import messagebox

from threading import Thread

from mail_sender import send_product_plan_mails

# =========================================
# APP SETTINGS
# =========================================

ctk.set_appearance_mode("dark")

ctk.set_default_color_theme("blue")

# =========================================
# CREATE APP
# =========================================

app = ctk.CTk()

app.geometry("800x600")

app.title("Product Plan Mail Automation")

# =========================================
# HEADER
# =========================================

header = ctk.CTkLabel(
    app,
    text="Product Plan Mail Automation",
    font=("Arial", 28, "bold")
)

header.pack(pady=20)

# =========================================
# STATUS LABEL
# =========================================

status_label = ctk.CTkLabel(
    app,
    text="System Ready",
    font=("Arial", 16)
)

status_label.pack(pady=10)

# =========================================
# LOG BOX
# =========================================

log_box = ctk.CTkTextbox(
    app,
    width=700,
    height=350,
    font=("Arial", 14)
)

log_box.pack(pady=20)

# =========================================
# ADD LOG FUNCTION
# =========================================

def add_log(message):

    log_box.insert(
        "end",
        message + "\n"
    )

    log_box.see("end")

# =========================================
# START MAIL PROCESS
# =========================================

def start_mail_process():

    send_button.configure(
        state="disabled"
    )

    status_label.configure(
        text="Sending Emails..."
    )

    add_log("===================================")

    add_log("Starting Mail Automation Process")

    add_log("===================================")

    try:

        send_product_plan_mails(add_log)

        add_log("===================================")

        add_log("Process Completed Successfully")

        add_log("===================================")

        status_label.configure(
            text="Completed Successfully"
        )

        messagebox.showinfo(
            "Success",
            "All Emails Sent Successfully"
        )

    except Exception as e:

        add_log(str(e))

        status_label.configure(
            text="Error Occurred"
        )

        messagebox.showerror(
            "Error",
            str(e)
        )

    send_button.configure(
        state="normal"
    )

# =========================================
# THREADING
# =========================================

def threaded_start():

    Thread(
        target=start_mail_process
    ).start()

# =========================================
# SEND BUTTON
# =========================================

send_button = ctk.CTkButton(
    app,
    text="Send Product Plan Mail",
    width=300,
    height=60,
    font=("Arial", 18, "bold"),
    command=threaded_start
)

send_button.pack(pady=20)

# =========================================
# FOOTER
# =========================================

footer = ctk.CTkLabel(
    app,
    text="Developed for Product & CS Automation",
    font=("Arial", 12)
)

footer.pack(pady=10)

# =========================================
# RUN APPLICATION
# =========================================

app.mainloop()