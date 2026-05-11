import tkinter as tk    # GUI generator
from tkinter import messagebox  # Messagebox module loading for tkinter
import time     # Python Time module
import threading    # Javascript style thread model
import pygame   # Audio generator
import random   # Import random module for generating the number

class MetronomeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Metronome Timer")

        # Window Icon
        root.iconbitmap('metronome.ico')
        
        # Initialize pygame mixer
        pygame.mixer.init()

        # Load the tick sound
        self.tick_sound = pygame.mixer.Sound('tick.mp3')  # Replace with your audio file path

        # BPM input
        tk.Label(root, text="Beats Per Minute (BPM):").grid(row=0, column=0)
        self.bpm_entry = tk.Entry(root)
        self.bpm_entry.grid(row=0, column=1)
        
        # Duration input
        tk.Label(root, text="Duration (seconds):").grid(row=1, column=0)
        self.duration_entry = tk.Entry(root)
        self.duration_entry.grid(row=1, column=1)
        
        # Start button
        self.start_button = tk.Button(root, text="Start Metronome", command=self.start_metronome)
        self.start_button.grid(row=2, columnspan=2)
        
        # Generate number button
        self.random_number_button = tk.Button(root, text="Generate Number", command=self.generate_random_number)
        self.random_number_button.grid(row=3, columnspan=2)
        
        # Label to display the generated number and iterations
        self.number_display = tk.Label(root, text="", fg="blue")
        self.number_display.grid(row=4, columnspan=2)
        
        # Status label
        self.status_label = tk.Label(root, text="", fg="green")
        self.status_label.grid(row=5, columnspan=2)

    def start_metronome(self):
        try:
            bpm = int(self.bpm_entry.get())
            duration = int(self.duration_entry.get())
            
            if bpm <= 0 or duration <= 0:
                raise ValueError("BPM and duration must be positive integers.")
            
            self.status_label.config(text="Metronome running...")
            self.start_button.config(state="disabled")
            
            # Run the metronome in a separate thread
            threading.Thread(target=self.run_metronome, args=(bpm, duration), daemon=True).start()
            
        except ValueError as e:
            messagebox.showerror("Invalid Input", str(e))

    def generate_random_number(self):
        try:
            duration = int(self.duration_entry.get())
            if duration <= 0:
                raise ValueError("Duration must be a positive integer.")
            
            random_number = random.randint(100, 999)
            iterations = [random_number - (i * 3) for i in range(duration)]
            iteration_text = ', '.join(map(str, iterations))
            
            self.number_display.config(text=f"Number: {random_number}\nIterations: {iteration_text}")
        
        except ValueError as e:
            messagebox.showerror("Invalid Input", "Please enter a valid duration before generating a number.")

    def run_metronome(self, bpm, duration):
        interval = 60 / bpm  # Calculate time between beats in seconds
        end_time = time.time() + duration

        while time.time() < end_time:
            self.play_tick_sound()  # Play the tick sound
            time.sleep(interval)  # Wait for the next interval

        self.root.after(0, self.metronome_complete)

    def play_tick_sound(self):
        # Play the sound
        self.tick_sound.play()

    def metronome_complete(self):
        self.status_label.config(text="Metronome finished")
        self.start_button.config(state="normal")
        messagebox.showinfo("Finished", "Metronome timer has ended!")

# Run the GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = MetronomeApp(root)
    root.mainloop()
