import tkinter as tk
from tkinter import messagebox
import requests

def get_weather():
    city = city_entry.get().strip()
    if not city:
        messagebox.showwarning("Input Error", "Enter a city name")
        return

    try:
        url = f"https://wttr.in/{city}?format=3"
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            result_label.config(text=response.text)
        else:
            result_label.config(text="Could not fetch weather")

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("Simple Weather")
root.geometry("400x220")

tk.Label(root, text="Enter City", font=("Arial", 16)).pack(pady=10)
city_entry = tk.Entry(root, font=("Arial", 14), width=25)
city_entry.pack(pady=10)

tk.Button(root, text="Get Weather", command=get_weather).pack(pady=10)
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=20)

root.mainloop()