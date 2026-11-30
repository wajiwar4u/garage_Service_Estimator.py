import tkinter as tk
from tkinter import ttk, messagebox, filedialog

services = {
    "Oil change": 1500,
    "General service": 3000,
    "Brake service": 2500,
    "Pick & Drop": 500
}

selected_services = []
total = 0

def add_service():
    global total

    service = service_choice.get()
    price = services[service]

    selected_services.append((service, price))
    service_list.insert(tk.END, f"{service} - ₹{price}")

    total += price
    total_label.config(text=f"Total estimate: ₹{total}")

def save_bill():
    customer = customer_entry.get().strip()
    car = car_entry.get().strip()

    if not customer or not car:
        messagebox.showerror("Missing details", "Enter Customer Name and at least 1 Service")
        return

    if not selected_services:
        messagebox.showerror("No service", "Add Atlest 1 Service.")
        return

    bill = [
        "GARAGE SERVICE ESTIMATE",
        "-----------------------",
        f"Customer: {customer}",
        f"Car: {car}",
        "",
        "Services:"
    ]

    for service, price in selected_services:
        bill.append(f"{service} - ₹{price}")

    bill.extend(["", f"Total estimate: ₹{total}"])

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        initialfile="garage_bill.txt",
        filetypes=[("Text files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write("\n".join(bill))

        messagebox.showinfo(
            "Bill saved",
            "Bill saved successfully."
        )

window = tk.Tk()
window.title("Garage Service Estimator")
window.geometry("420x500")

tk.Label(window, text="Garage Service Estimator",
         font=("Arial", 18, "bold")).pack(pady=12)

tk.Label(window, text="Customer name").pack()
customer_entry = tk.Entry(window, width=35)
customer_entry.pack(pady=4)

tk.Label(window, text="Car details (make/model)").pack()
car_entry = tk.Entry(window, width=35)
car_entry.pack(pady=4)

tk.Label(window, text="Choose a service").pack(pady=(12, 2))
service_choice = tk.StringVar(value="Oil change")

service_menu = ttk.Combobox(
    window,
    textvariable=service_choice,
    values=list(services.keys()),
    state="readonly",
    width=30
)
service_menu.pack(pady=4)

tk.Button(window, text="Add service", command=add_service).pack(pady=8)

service_list = tk.Listbox(window, width=42, height=8)
service_list.pack(pady=8)

total_label = tk.Label(
    window,
    text="Total estimate: ₹0",
    font=("Arial", 14, "bold")
)
total_label.pack(pady=8)

tk.Button(window, text="Save bill", command=save_bill).pack(pady=10)

window.mainloop()