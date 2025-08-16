#! python3
import os, tkinter as tk
os.chdir(r"C:\Users\mrmin\Documents\Coding\Python\plan_prompts_automation")


def get_user_input():
    window = tk.Tk()
    window.geometry("300x140")
    window.title("PlanPrompts")
    window.config(background="#d4d4d4")

    role_label = tk.Label(window, text="Role:", font="bold", bg="#d4d4d4")
    role_label.place(x=10, y=20)
    role = tk.Entry(font="bold")
    role.place(x=55,y=22)

    company_label = tk.Label(window, text="Company:", font="bold", bg="#d4d4d4")
    company_label.place(x=10, y=60)
    company = tk.Entry(font="bold")
    company.place(x=90,y=62)

    result = {"role_name":None, "company_name":None}

    def submit(event=None):
        role_name = role.get()
        company_name = company.get()
        print(role_name)
        result["role_name"] = role_name
        print(company_name)
        result["company_name"] = company_name
        window.destroy()

    def focus_on_company_widget(event=None):
        company.focus_set()
        return

    role.bind("<Return>", focus_on_company_widget)
    company.bind("<Return>", submit)

    role.focus_set()
    window.mainloop()
    return result["role_name"], result["company_name"]
