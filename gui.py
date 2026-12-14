"""
Rohith Pulyala
rspulyala@dmacc.edu
Space Station Log For Cargo and Maintenance
Data Structures Final - CIS 153

Data Structures:
 - Stack: The stack is used to push maintenance logs so they can be handled by the space crew and popped when done.
 - Hash Table: The hash table is used so cargo can be kept track of based on the serial number. If it is past 
   its expiration date, it must be removed.
Sorting Algorithm:
 - Insertion Sort is used to order maintenance logs based on priority.
"""

import datetime
import tkinter as tk
from tkinter import ttk, messagebox
from station_module import StationModule
from cargo_supply import CargoSupply
from cargo_manager import CargoManager
from maintenance_log import MaintenanceLog, priority_sorting
from maintenance_log_stack import MaintenanceLogStack

class SpaceLogApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Space Station Log ")
        self.geometry("800x700")

        self.station_modules = {} # Dictionary for station modules.
        self.stack = MaintenanceLogStack() # Stack for maintenance logs
        self.cargo_table = CargoManager() # Hash Table for Cargo Supply initialized

        # Tab Control
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        #TODO: Initialize Station Module Tab
        self.create_station_module_tab()
        self.create_cargo_tab()
        self.create_maintenance_tab()

    def create_station_module_tab(self):
        oxygen_options = ["Nominal", "Low", "Critical"]

        station_module_frame = ttk.Frame(self.notebook, padding=12)
        self.notebook.add(station_module_frame, text="Station Module")

        form_frame = ttk.LabelFrame(station_module_frame, text="Add/Update Station Module", padding=10)
        form_frame.pack(fill="x", pady=(0, 10))

        name_var = tk.StringVar()
        power_var = tk.StringVar(value="100%")
        oxygen_var = tk.StringVar(value="Nominal")

        # Field 1: Station Module Name
        ttk.Label(form_frame, text="Module Name:").grid(row=1, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(form_frame, textvariable=name_var).grid(row=2, column=0, sticky="ew")

        # Field 2: Power Level
        ttk.Label(form_frame, text="Power Level:").grid(row=3, column=0, sticky="w", pady=(8, 0))
        ttk.Entry(form_frame, textvariable=power_var).grid(row=4, column=0, sticky="ew")

        # Field 3: Oxygen Status
        ttk.Label(form_frame, text="Oxygen Status:").grid(row=5, column=0, sticky="w", pady=(8, 0))
        oxygen_box = ttk.Combobox(form_frame, textvariable=oxygen_var, values=oxygen_options, state="readonly")
        oxygen_box.grid(row=6, column=0, sticky="ew")
        
        module_listbox = tk.Listbox(station_module_frame, height=6)
        module_listbox.pack(fill="both", expand=True)

        # Boolean value to trigger Alert for Sub-Nominal Oxygen Status
        def is_below_nominal(o2_status):
            return o2_status.strip().lower() != "nominal"

        def on_save_module():
            o2_status = oxygen_var.get().strip() or "Nominal"
            self.add_or_update_module(
                name_var.get(),
                power_var.get(),
                o2_status,
            )
            module_listbox.delete(0, tk.END)
            for module_name, module in self.station_modules.items():
                #o2_alert = " [ALERT: Below Nominal]" if is_below_nominal(module.oxygen_status) else "" # Alert to be triggered if status is sub-nominal
                if is_below_nominal(module.oxygen_status):
                    log = MaintenanceLog(module_name, 1, "Oxygen Status is Below Nominal, leak detection required.")
                    self.stack.push(log)
                    self.refresh_stack_view(highlight_top=True)
                    o2_alert = " [ALERT: Below Nominal]"
                else:
                    o2_alert = ""

                module_listbox.insert(
                    tk.END, f"[{module_name}] [Power: {module.power_level}] [O2: {module.oxygen_status}{o2_alert}]"
                )
            name_var.set("")
            power_var.set("100%")
            oxygen_var.set("Nominal")
        save_btn = ttk.Button(form_frame, text="Save Module", command=on_save_module)
        save_btn.grid(row=8, column=0, sticky="w", pady=(4, 0))

    def add_or_update_module(self, name, power_level, oxygen_status):
        module_name = name.strip() or "General"
        self.station_modules[module_name] = StationModule(module_name, power_level, oxygen_status) # Module to be added or updated based on name.
        return module_name

    def create_cargo_tab(self):
        cargo_supply_frame = ttk.Frame(self.notebook, padding=12)
        self.notebook.add(cargo_supply_frame, text="Cargo Supply")

        form_frame = ttk.LabelFrame(cargo_supply_frame, text="Add New Cargo", padding=10)
        form_frame.pack(fill="x", pady=(0, 10))

        # Field 1: Category
        ttk.Label(form_frame, text="Category:").grid(row=0, column=0, sticky="w", padx=(0, 6), pady=4)
        self.category_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.category_var, width=18).grid(row=0, column=1, sticky="ew", padx=(0,12), pady=4)

        # Field 2: Weight
        ttk.Label(form_frame, text="Weight (kg):").grid(row=0, column=2, sticky="w", padx=(0, 6), pady=2)
        self.weight_var = ttk.Entry(form_frame, width=14)
        self.weight_var.grid(row=0, column=3, sticky="ew", pady=4)

        # Field 3: Expiration Date
        ttk.Label(form_frame, text="Expiration Date (YYYY-MM-DD):").grid(row=1, column=0, sticky="w", padx=(0, 6), pady=4)
        self.expiration_var = ttk.Entry(form_frame, width=18)
        self.expiration_var.insert(0, "2027-12-11")
        self.expiration_var.grid(row=1, column=1, padx=(0,12), pady=6, sticky="ew")
        
        #TODO: Add Button
        ttk.Button(form_frame, text="Add Cargo", command=self.handle_add_cargo).grid(row=1, column=2, columnspan=2, sticky="e", pady=4)

        #TODO: Remove and Lookup
        lookup_frame = ttk.LabelFrame(cargo_supply_frame, text="Lookup/Remove by Serial Number", padding=10)
        lookup_frame.pack(fill="x", pady=(0, 10))

        ttk.Label(lookup_frame, text="Serial Number:").pack(side="left", padx=(0, 6))
        self.serial_var = ttk.Entry(lookup_frame, width=16)
        self.serial_var.pack(side="left", padx=(0, 8))

        ttk.Button(lookup_frame, text="Lookup", command=self.handle_get_cargo).pack(side="left", padx=(0, 6))
        ttk.Button(lookup_frame, text="Jettison", command=self.handle_remove_cargo).pack(side="left")

        self.cargo_listbox = tk.Listbox(cargo_supply_frame, height=8)
        self.cargo_listbox.pack(fill="both", expand=True)

    # Builds Cargo Supply item
    def build_cargo_item(self, category, weight, expiration_date):
        return CargoSupply(category, weight, expiration_date)

    def handle_add_cargo(self): # Input Handling for adding cargo
        category = self.category_var.get().strip()
        weight_raw = self.weight_var.get().strip()
        expiration_date_raw = self.expiration_var.get().strip()

        if not category:
            messagebox.showwarning("Missing Input", "Please enter cargo category.")
            return

        try:
            weight = float(weight_raw)
            if weight <= 0:
                raise ValueError("Weight must be positive.")
        except ValueError:
            messagebox.showerror("Invalid Weight", "Weight must be positive (e.g., 45.1).")
            return

        try:
            expiration_date = datetime.date.fromisoformat(expiration_date_raw)
        except ValueError:
            messagebox.showerror("Invalid Date Format", "Use YYYY-MM-DD format for expiration date (e.g., 2027-12-11).")
            return

        if expiration_date < datetime.date.today():
            messagebox.showinfo("Expired Cargo", "Cargo must be jettisoned.")

        cargo_item = self.build_cargo_item(category, weight, expiration_date)
        self.cargo_table.add_cargo(cargo_item)
        self.refresh_cargo_list()

        self.category_var.set("")
        self.weight_var.delete(0, tk.END)
        self.expiration_var.delete(0, tk.END)
        self.expiration_var.insert(0, "2027-12-11")
        self.serial_var.delete(0, tk.END)
        self.serial_var.insert(0, cargo_item.serial_num)

    def handle_get_cargo(self): # Input Handling for cargo lookup
        serial_num = self.serial_var.get().strip()
        if not serial_num:
            messagebox.showwarning("Missing Serial Num", "Enter a Serial Number to look up.")
            return

        cargo_item = self.cargo_table.get_cargo(serial_num)
        if cargo_item is None:
            messagebox.showinfo("Cargo Not Found", f"No cargo matches Serial Number '{serial_num}'.")
            return

        messagebox.showinfo("Cargo Found", str(cargo_item))

    def handle_remove_cargo(self): # Input Handling for jettisoning cargo
        serial_num = self.serial_var.get().strip()
        if not serial_num:
            messagebox.showwarning("Missing Serial Num", "Enter a Serial Number to remove.")
            return
        
        removed = self.cargo_table.remove_cargo(serial_num)
        if removed is None:
            messagebox.showinfo("Cargo Not Found", f"No cargo matches Serial Number '{serial_num}'.")
            return

        self.refresh_cargo_list()
        self.expiration_var.delete(0, tk.END)
        self.expiration_var.insert(0, "2027-12-11")
        self.serial_var.delete(0, tk.END)
        messagebox.showinfo("Jettison", f"Jettisoned cargo:\n{removed}")

    def refresh_cargo_list(self):
        self.cargo_listbox.delete(0, tk.END)
        for cargo_item in self.cargo_table.inventory():
            self.cargo_listbox.insert(tk.END, str(cargo_item))

    def create_maintenance_tab(self):
        maintenance_log_frame = ttk.Frame(self.notebook, padding=12)
        self.notebook.add(maintenance_log_frame, text="Maintenance Log")

        ttk.Label(maintenance_log_frame, text="Maintenance Log").pack(anchor="w")

        form_frame = ttk.Frame(maintenance_log_frame)
        form_frame.pack(fill="x", pady=(0, 8))

        # Field 1: Component Name
        ttk.Label(form_frame, text="Component Name:").grid(row=0, column=0, sticky="w", padx=(0, 6), pady=2)
        self.component_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.component_var, width=18).grid(row=0, column=1, sticky="w", pady=2)

        # Field 2: Priority Level
        ttk.Label(form_frame, text="Priority (1-5):").grid(row=0, column=2, sticky="w", padx=(12, 6), pady=2)
        self.priority_var = tk.StringVar(value="5")
        ttk.Spinbox(
            form_frame,
            from_=1,
            to=5,
            textvariable=self.priority_var,
            width=6
        ).grid(row=0, column=3, sticky="w", pady=2)

        # Field 3: Description
        ttk.Label(form_frame, text="Description:").grid(row=1, column=0, sticky="w", padx=(0, 6), pady=2)
        self.description_var = tk.StringVar()
        desc_entry = ttk.Entry(form_frame, textvariable=self.description_var)
        desc_entry.grid(row=1, column=1, columnspan=3, sticky="ew", pady=2)
        desc_entry.bind("<Return>", lambda _event: self.handle_push())

        form_frame.columnconfigure(1, weight=1)

        # Buttons for handling push, pop, and peek.
        btn_frame = ttk.Frame(maintenance_log_frame)
        btn_frame.pack(fill="x", pady=(4, 8))
        ttk.Button(btn_frame, text="Push", command=self.handle_push).pack(side="left", padx=(0, 4))
        ttk.Button(btn_frame, text="Pop", command=self.handle_pop).pack(side="left", padx=(0, 4))
        ttk.Button(btn_frame, text="Peek", command=self.handle_peek).pack(side="left")
        ttk.Button(btn_frame, text="Sort by Priority", command=self.show_priority_sorting).pack(side="left", padx=(12, 4)) # Button to sort by priority.
        ttk.Button(btn_frame, text="Show Stack (LIFO)", command=self.refresh_stack_view).pack(side="left") # Stack order

        # Status bar and stack list
        self.status_var = tk.StringVar()
        ttk.Label(maintenance_log_frame, textvariable=self.status_var).pack(anchor="w", pady=(0, 6))

        list_frame = ttk.Frame(maintenance_log_frame)
        list_frame.pack(fill="both", expand=True)

        self.stack_listbox = tk.Listbox(list_frame, font=("TkDefaultFont", 10))
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=self.stack_listbox.yview)
        self.stack_listbox.configure(yscrollcommand=scrollbar.set)

        self.stack_listbox.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def build_log_item(self, component_name, priority_level, description):
        return MaintenanceLog(component_name, priority_level, description)

    def handle_push(self):
        component_name = self.component_var.get().strip()
        priority = self.priority_var.get().strip()
        description = self.description_var.get().strip()

        if not component_name or not description:
            messagebox.showwarning("Missing Input", "Please enter the name of the space station component and the description.")
            return
        try:
            priority_level = int(priority)
        except ValueError:
            messagebox.showwarning("Invalid Priority", "Priority must be a whole number from 1 to 5.")
            return

        if not (1 <= priority_level <= 5):
            messagebox.showwarning("Out of Range", "Priority must be a whole number between 1 and 5")
            return

        log_item = self.build_log_item(component_name, priority_level, description)
        self.stack.push(log_item)

        self.component_var.set("")
        self.priority_var.set("5")
        self.description_var.set("")
        self.refresh_stack_view(highlight_top=True)

    def handle_pop(self):
        if self.stack.is_empty():
            messagebox.showinfo("Empty Stack", "The maintenance stack is already empty.")
            return
        
        popped = self.stack.pop()
        self.refresh_stack_view()
        messagebox.showinfo("Popped Top Log", f"Removed:\n{popped}")

    def handle_peek(self):
        if self.stack.is_empty():
            messagebox.showinfo("Empty Stack", "Nothing to peek, the stack is empty.")
            return

        top_item = self.stack.peek()
        self.refresh_stack_view(highlight_top=True)
        messagebox.showinfo("Peek", f"Top item:\n{top_item}")

    def refresh_stack_view(self, highlight_top=False):
        self.stack_listbox.delete(0, tk.END)
        
        items = self.stack.to_list()

        top_to_bottom = list(reversed(items))

        for idx, item in enumerate(top_to_bottom):
            prefix = "[TOP] " if idx == 0 else f"[Log: {len(top_to_bottom) - idx}]    "
            self.stack_listbox.insert(tk.END, f"{prefix}{item}")

        if top_to_bottom:
            self.stack_listbox.itemconfig(0, bg="#e8f1ff")
            if highlight_top:
                self.stack_listbox.selection_clear(0, tk.END)
                self.stack_listbox.selection_set(0)
                self.stack_listbox.see(0)

        if self.stack.is_empty():
            self.status_var.set("Size: 0 | Empty: True | Top: None")
        else:
            self.status_var.set(
                f"Size: {self.stack.size()} | Empty: {self.stack.is_empty()} | Top: {self.stack.peek()}"
            )

    def get_priority_sorting(self):
        shallow_copy = self.stack.to_list()
        return priority_sorting(shallow_copy)

    def show_priority_sorting(self):
        sorted_items = self.get_priority_sorting()
        self.stack_listbox.delete(0, tk.END)
        for idx, item in enumerate(sorted_items, start=1):
            self.stack_listbox.insert(tk.END, f"[Log: {idx}] {item}")
        

if __name__ == "__main__":
    app = SpaceLogApp()
    app.mainloop()