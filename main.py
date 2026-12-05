# Load the GUI toolkit and our system information functions
import customtkinter as ctk
from system_info import (
    get_computer_name,
    get_os_version,
    get_cpu_model,
    get_logical_cpu_count,  
    get_display_adapters, 
)

# Create the main window and set its starting size
app = ctk.CTk()
app.title("Endpoint Performance Manager")
app.geometry("640x400")

# Display the System Overview heading
heading = ctk.CTkLabel(
    app,
    text="System Overview",
    font=("Segoe UI", 24, "bold"),
)
heading.pack(padx=24, pady=24, anchor="w")

# Display the computer name
computer_label = ctk.CTkLabel(app, text=f"Computer name: {get_computer_name()}")
computer_label.pack(padx=24, pady=4, anchor="w")

# Display the OS release and version below the computer name
os_label = ctk.CTkLabel(app, text=f"Operating system: {get_os_version()}")
os_label.pack(padx=24, pady=4, anchor="w")

# Show the logical processor count, or "Unknown" if it is unavailable
cpu_count = get_logical_cpu_count()
cpu_text = str(cpu_count) if cpu_count is not None else "Unknown"

cpu_label = ctk.CTkLabel(app, text=f"Logical processors: {cpu_text}")
cpu_label.pack(padx=24, pady=4, anchor="w")

# Display the CPU model above the logical processor count
model_label = ctk.CTkLabel(app, text=f"CPU model: {get_cpu_model()}")
model_label.pack(padx=24, pady=4, anchor="w")

# Display each adapter alongside its installed driver version
for adapter in get_display_adapters():
    name = adapter.get("Name") or "Unknown adapter"
    driver = adapter.get("DriverVersion") or "Unknown"

    adapter_label = ctk.CTkLabel(app, text=f"{name} | Driver: {driver}")
    adapter_label.pack(padx=24, pady=4, anchor="w")

# Keep the window open and respond to user input
app.mainloop()

