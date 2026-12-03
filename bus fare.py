import tkinter as tk
from tkinter import ttk, messagebox
# Calculations
BASE_FARE = 10
BASE_KM = 5
PER_KM_RATE = 1.5 
PEAK_SURCHARGE = 0.20 # 20% extra in peak hours
DISCOUNTS = {"Regular": 0.0, "Student": 0.50}
def calculate_fare(distance, category, peak):
    if distance <= BASE_KM:
        base = BASE_FARE
    else:
        base = BASE_FARE + (distance - BASE_KM) * PER_KM_RATE
    surcharge = base * PEAK_SURCHARGE if peak else 0
    subtotal = base + surcharge
    discount = subtotal * DISCOUNTS[category]
    final = subtotal - discount
    return base, surcharge, discount, final
#GUI
def on_calculate():
    try:
        distance = float(distance_entry.get())
        if distance <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid input", "Enter a valid distance in km.")
        return
    category = category_box.get()
    peak = peak_var.get() == 1
    base, surcharge, discount, final = calculate_fare(distance, category, peak)
     
    result_text.set(
        f"Base fare: Rs. {base:.2f}\n"
        f"Peak charge: Rs. {surcharge:.2f}\n"
        f"Discount: Rs. {discount:.2f}\n"
        f"-----------------------------\n"
        f"PAYABLE: Rs. {final:.2f}"
    )
def on_clear():
    distance_entry.delete(0, tk.END)
    category_box.current(0)
    peak_var.set(0)
    result_text.set("")
root = tk.Tk()
root.title("KSRTC Bus Fare & Concession Calculator")
root.geometry("420x430")
root.resizable(False, False)

tk.Label(root, text="Fare & Concession Calculator",
         font=("Arial", 16, "bold")).pack(pady=12)
tk.Label(root, text="Distance (km):").pack()
distance_entry = tk.Entry(root, font=("Arial", 12), justify="center")
distance_entry.pack(pady=4)

tk.Label(root, text="Passenger type:").pack()
category_box = ttk.Combobox(root, values=list(DISCOUNTS.keys()),
 state="readonly", justify="center")

category_box.current(0)
category_box.pack(pady=4)

peak_var = tk.IntVar()
tk.Checkbutton(root, text="Peak hour travel", variable=peak_var).pack(pady=6)

tk.Button(root, text="Calculate Fare", command=on_calculate,
          bg="#2e7d32", fg="white", width=16).pack(pady=4)
tk.Button(root, text="Clear", command=on_clear, width=16).pack(pady=2)

result_text = tk.StringVar()
tk.Label(root, textvariable=result_text, font=("Courier", 12),
 justify="left", bg="#f2f2f2", width=34, height=7).pack(pady=14)

root.mainloop()
