import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import numpy as np
import pickle
import os

class AirTrafficGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ATC - Air Traffic Congestion Prediction System")
        self.root.geometry("880x640")
        self.root.resizable(False, False)
        
        # Load Models and Preprocessors
        self.model_path = "models.pkl"
        self.load_models()
        
        # Setup Theme and Styling
        self.setup_styles()
        
        # Build Dashboard UI
        self.create_widgets()
        
    def load_models(self):
        """Loads serialized models, scalers, and encoders from pickle."""
        if not os.path.exists(self.model_path):
            messagebox.showerror(
                "Model Loading Error",
                f"Trained model file '{self.model_path}' not found.\n"
                "Please run train_model.py first to train and serialize the models."
            )
            self.root.destroy()
            return
            
        try:
            with open(self.model_path, 'rb') as f:
                model_data = pickle.load(f)
                
            self.preprocessor = model_data['preprocessor']
            self.lr_model = model_data['lr_model']
            self.log_reg_model = model_data['log_reg_model']
            self.numerical_features = model_data['numerical_features']
            self.categorical_features = model_data['categorical_features']
            print("Models and preprocessors loaded successfully.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load model file: {str(e)}")
            self.root.destroy()

    def setup_styles(self):
        """Configures colors, fonts, and ttk styles to give an aviation/FIDS look."""
        # Color Palette
        self.bg_dark = "#0F172A"       # Deep slate navy (main background)
        self.bg_card = "#1E293B"       # Slate gray (cards)
        self.bg_input = "#334155"      # Lighter slate (input backgrounds)
        self.fg_white = "#F8FAFC"      # Off-white (main text)
        self.fg_gold = "#F59E0B"       # Amber/Gold (aviation warning/labels)
        self.fg_muted = "#94A3B8"      # Grayish blue (labels)
        self.color_green = "#10B981"   # Emerald (low congestion)
        self.color_red = "#EF4444"     # Rose red (high congestion)
        
        self.root.configure(bg=self.bg_dark)
        
        # Tkinter TTK Styling
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # TTK Frames
        self.style.configure("TFrame", background=self.bg_dark)
        self.style.configure("Card.TFrame", background=self.bg_card, relief="raised", borderwidth=1)
        
        # TTK Labels
        self.style.configure("TLabel", background=self.bg_dark, foreground=self.fg_white, font=("Segoe UI", 10))
        self.style.configure("Card.TLabel", background=self.bg_card, foreground=self.fg_white, font=("Segoe UI", 10))
        self.style.configure("Title.TLabel", background=self.bg_dark, foreground=self.fg_gold, font=("Segoe UI Semibold", 18, "bold"))
        self.style.configure("Sub.TLabel", background=self.bg_dark, foreground=self.fg_muted, font=("Segoe UI", 9, "italic"))
        self.style.configure("FidsHeader.TLabel", background=self.bg_card, foreground=self.fg_gold, font=("Courier New", 14, "bold"))
        
        # TTK Combobox
        self.style.configure("TCombobox", fieldbackground=self.bg_input, background=self.bg_card, foreground="white")
        self.style.map("TCombobox", fieldbackground=[('readonly', self.bg_input)], foreground=[('readonly', 'white')])
        
        # TTK Entry / Spinbox
        self.style.configure("TEntry", fieldbackground=self.bg_input, foreground="white")
        self.style.configure("TSpinbox", fieldbackground=self.bg_input, foreground="white")
        
        # TTK Button
        self.style.configure("Action.TButton", 
                             background=self.fg_gold, 
                             foreground=self.bg_dark, 
                             font=("Segoe UI", 11, "bold"),
                             borderwidth=0,
                             focusthickness=0)
        self.style.map("Action.TButton", 
                       background=[('active', '#D97706'), ('pressed', '#B45309')], 
                       foreground=[('active', self.bg_dark)])

    def create_widgets(self):
        """Assembles all frames, input widgets, and prediction displays."""
        # --- HEADER SECTION ---
        header_frame = ttk.Frame(self.root, style="TFrame")
        header_frame.pack(fill=tk.X, padx=25, pady=(15, 10))
        
        title_lbl = ttk.Label(header_frame, text="✈  AIR TRAFFIC CONGESTION & DELAY SYSTEM", style="Title.TLabel")
        title_lbl.pack(anchor=tk.W)
        sub_lbl = ttk.Label(header_frame, text="Real-time Airport Analytics & Machine Learning Decision Support", style="Sub.TLabel")
        sub_lbl.pack(anchor=tk.W, pady=(2, 0))
        
        # Separator line
        sep = ttk.Separator(self.root, orient="horizontal")
        sep.pack(fill=tk.X, padx=25, pady=(0, 15))
        
        # --- MAIN BODY FRAME (Two Columns) ---
        main_frame = ttk.Frame(self.root, style="TFrame")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=5)
        
        # Column 1: Input Panel (Left)
        input_frame = ttk.Frame(main_frame, style="Card.TFrame", padding=20)
        input_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10), pady=10)
        
        input_title = ttk.Label(input_frame, text="OPERATIONAL INPUTS", style="Card.TLabel", font=("Segoe UI", 12, "bold"))
        input_title.pack(anchor=tk.W, pady=(0, 15))
        
        # 1. Arriving Flights
        ttk.Label(input_frame, text="Arriving Flights Per Hour (5 - 60):", style="Card.TLabel").pack(anchor=tk.W)
        self.arr_spin = ttk.Spinbox(input_frame, from_=5, to=60, width=28)
        self.arr_spin.pack(anchor=tk.W, pady=(5, 12))
        self.arr_spin.set(30) # default value
        
        # 2. Departing Flights
        ttk.Label(input_frame, text="Departing Flights Per Hour (5 - 60):", style="Card.TLabel").pack(anchor=tk.W)
        self.dep_spin = ttk.Spinbox(input_frame, from_=5, to=60, width=28)
        self.dep_spin.pack(anchor=tk.W, pady=(5, 12))
        self.dep_spin.set(25)
        
        # 3. Active Runways
        ttk.Label(input_frame, text="Active Runways:", style="Card.TLabel").pack(anchor=tk.W)
        self.runway_combo = ttk.Combobox(input_frame, values=["1", "2", "3", "4"], state="readonly", width=26)
        self.runway_combo.pack(anchor=tk.W, pady=(5, 12))
        self.runway_combo.set("2")
        
        # 4. Weather Condition
        ttk.Label(input_frame, text="Weather Condition:", style="Card.TLabel").pack(anchor=tk.W)
        self.weather_combo = ttk.Combobox(input_frame, values=["Sunny", "Windy", "Rainy", "Foggy", "Snowy"], state="readonly", width=26)
        self.weather_combo.pack(anchor=tk.W, pady=(5, 12))
        self.weather_combo.set("Sunny")
        
        # 5. Peak Hour
        ttk.Label(input_frame, text="Is Peak operational hour?:", style="Card.TLabel").pack(anchor=tk.W)
        self.peak_combo = ttk.Combobox(input_frame, values=["No", "Yes"], state="readonly", width=26)
        self.peak_combo.pack(anchor=tk.W, pady=(5, 12))
        self.peak_combo.set("No")
        
        # 6. Day of Week
        ttk.Label(input_frame, text="Day of Week:", style="Card.TLabel").pack(anchor=tk.W)
        self.day_combo = ttk.Combobox(input_frame, values=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], state="readonly", width=26)
        self.day_combo.pack(anchor=tk.W, pady=(5, 18))
        self.day_combo.set("Monday")
        
        # Predict Button
        self.predict_btn = ttk.Button(input_frame, text="CALCULATE PREDICTIONS", style="Action.TButton", command=self.perform_prediction)
        self.predict_btn.pack(fill=tk.X, ipady=8)
        
        # Column 2: Results Display Panel (Right)
        results_frame = ttk.Frame(main_frame, style="Card.TFrame", padding=20)
        results_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        
        # FIDS Layout Style Header
        fids_header = ttk.Label(results_frame, text="✈ FLIGHT STATUS BOARD", style="FidsHeader.TLabel")
        fids_header.pack(anchor=tk.CENTER, pady=(0, 20))
        
        # Outer border for results (FIDS digital panel)
        self.fids_panel = tk.Frame(results_frame, bg="black", bd=2, relief="sunken")
        self.fids_panel.pack(fill=tk.BOTH, expand=True)
        
        # FIDS Interior
        fids_inner = tk.Frame(self.fids_panel, bg="#0A0A0C", padx=15, pady=25)
        fids_inner.pack(fill=tk.BOTH, expand=True)
        
        # Sub-title
        sys_status_lbl = tk.Label(fids_inner, text="METRIC INTERPRETATION DISPLAY", fg="#A1A1AA", bg="#0A0A0C", font=("Courier New", 10, "bold"))
        sys_status_lbl.pack(pady=(0, 25))
        
        # 1. Predicted Delay Display
        tk.Label(fids_inner, text="ESTIMATED ARRIVAL/DEPARTURE DELAY", fg=self.fg_gold, bg="#0A0A0C", font=("Courier New", 11, "bold")).pack(anchor=tk.W)
        self.delay_val_lbl = tk.Label(fids_inner, text="--.-- MIN", fg="#FFFFFF", bg="#0A0A0C", font=("Courier New", 26, "bold"))
        self.delay_val_lbl.pack(anchor=tk.W, pady=(5, 20))
        
        # 2. Congestion Status Display
        tk.Label(fids_inner, text="CLASSIFIED CONGESTION LEVEL", fg=self.fg_gold, bg="#0A0A0C", font=("Courier New", 11, "bold")).pack(anchor=tk.W)
        self.status_val_lbl = tk.Label(fids_inner, text="STANDBY", fg="#E4E4E7", bg="#27272A", padx=12, pady=6, font=("Courier New", 16, "bold"), relief="ridge")
        self.status_val_lbl.pack(anchor=tk.W, pady=(5, 20))
        
        # 3. Congestion Probability Display
        tk.Label(fids_inner, text="CONGESTION RISK PROBABILITY", fg=self.fg_gold, bg="#0A0A0C", font=("Courier New", 11, "bold")).pack(anchor=tk.W)
        self.prob_val_lbl = tk.Label(fids_inner, text="--.- %", fg="#FFFFFF", bg="#0A0A0C", font=("Courier New", 22, "bold"))
        self.prob_val_lbl.pack(anchor=tk.W, pady=(5, 0))
        
        # Footer
        footer_lbl = ttk.Label(self.root, text="Developed for B.Tech Viva Project | ML Engine: Scikit-Learn (Linear & Logistic Regression)", style="Sub.TLabel")
        footer_lbl.pack(pady=(10, 15))

    def validate_inputs(self):
        """Validates all form fields, showing popup alerts on error."""
        try:
            arr = int(self.arr_spin.get())
            if arr < 0 or arr > 200:
                raise ValueError("Arriving flights must be between 0 and 200.")
        except ValueError:
            messagebox.showwarning("Validation Error", "Please enter a valid integer (0-200) for Arriving Flights.")
            return None

        try:
            dep = int(self.dep_spin.get())
            if dep < 0 or dep > 200:
                raise ValueError("Departing flights must be between 0 and 200.")
        except ValueError:
            messagebox.showwarning("Validation Error", "Please enter a valid integer (0-200) for Departing Flights.")
            return None
            
        return arr, dep

    def perform_prediction(self):
        """Extracts input features, preprocesses them, and runs predictions."""
        # 1. Input Validation
        validation_res = self.validate_inputs()
        if not validation_res:
            return
            
        arr, dep = validation_res
        
        # 2. Extract and format other inputs
        runways = int(self.runway_combo.get())
        weather = self.weather_combo.get()
        peak_hour = 1 if self.peak_combo.get() == "Yes" else 0
        day = self.day_combo.get()
        
        # 3. Construct Input DataFrame (must match the training feature structure and order)
        input_data = pd.DataFrame([{
            'Arriving_Flights_Per_Hour': arr,
            'Departing_Flights_Per_Hour': dep,
            'Active_Runways': runways,
            'Peak_Hour': peak_hour,
            'Weather_Condition': weather,
            'Day_of_Week': day
        }])
        
        try:
            # 4. Preprocess features using the trained standard scaler and one-hot encoder
            input_processed = self.preprocessor.transform(input_data)
            
            # 5. Predict Delay (Linear Regression)
            pred_delay = self.lr_model.predict(input_processed)[0]
            pred_delay = max(0.0, pred_delay) # Clamp delay to 0 (no negative delays)
            
            # 6. Predict Congestion Level and Probability (Logistic Regression)
            # Class: 0 = Low, 1 = High
            pred_class = self.log_reg_model.predict(input_processed)[0]
            # Probabilities: [Prob(Low), Prob(High)]
            pred_probs = self.log_reg_model.predict_proba(input_processed)[0]
            high_prob = pred_probs[1] * 100
            
            # 7. Update UI Display with Colors and Text
            self.delay_val_lbl.config(text=f"{pred_delay:.2f} MIN")
            self.prob_val_lbl.config(text=f"{high_prob:.1f} %")
            
            if pred_class == 1:
                self.status_val_lbl.config(
                    text="HIGH CONGESTION", 
                    fg="white", 
                    bg=self.color_red
                )
            else:
                self.status_val_lbl.config(
                    text="LOW CONGESTION", 
                    fg="white", 
                    bg=self.color_green
                )
                
        except Exception as e:
            messagebox.showerror("Prediction Error", f"An error occurred during prediction:\n{str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AirTrafficGUI(root)
    root.mainloop()
