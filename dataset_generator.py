import numpy as np
import pandas as pd
import os

def generate_synthetic_data(file_path="dataset.csv", num_samples=2000):
    """
    Generates a synthetic dataset for the Air Traffic Congestion Prediction System.
    Uses physical airport behavior principles (e.g., flight volume vs runway capacity,
    weather penalties, peak hours) to simulate delays and congestion.
    """
    print(f"Generating synthetic dataset with {num_samples} samples...")
    
    # Set random seed for reproducibility
    np.random.seed(42)

    # 1. Feature Generation
    # Arriving flights per hour (5 to 60)
    arriving_flights = np.random.randint(5, 60, size=num_samples)
    
    # Departing flights per hour (5 to 60)
    departing_flights = np.random.randint(5, 60, size=num_samples)
    
    # Active runways (1 to 4), weighted to reflect common airport configurations
    active_runways = np.random.choice([1, 2, 3, 4], size=num_samples, p=[0.1, 0.4, 0.4, 0.1])
    
    # Weather conditions (weighted probabilities)
    weather_conditions = np.random.choice(
        ['Sunny', 'Rainy', 'Foggy', 'Snowy', 'Windy'],
        size=num_samples,
        p=[0.5, 0.2, 0.12, 0.03, 0.15]
    )
    
    # Peak hour binary flag (0 = No, 1 = Yes)
    peak_hours = np.random.choice([0, 1], size=num_samples, p=[0.65, 0.35])
    
    # Day of week
    days_of_week = np.random.choice(
        ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
        size=num_samples
    )

    # 2. Base Rules and Modifiers
    # Weather-based delay penalties (in minutes)
    weather_penalties = {
        'Sunny': 0.0,
        'Windy': 8.0,
        'Rainy': 15.0,
        'Foggy': 22.0,
        'Snowy': 38.0
    }

    # Day-based delay penalties (weekends and Friday have higher volumes/delays)
    day_penalties = {
        'Monday': 2.0,
        'Tuesday': 0.0,
        'Wednesday': 0.0,
        'Thursday': 2.0,
        'Friday': 5.0,
        'Saturday': 3.0,
        'Sunday': 6.0
    }

    delays = []
    
    # 3. Simulate Target Values (Delay Minutes)
    for i in range(num_samples):
        arr = arriving_flights[i]
        dep = departing_flights[i]
        runways = active_runways[i]
        weather = weather_conditions[i]
        is_peak = peak_hours[i]
        day = days_of_week[i]
        
        # Calculate Traffic-to-Capacity Ratio
        # Assuming a single runway can comfortably handle ~22 operations (arrivals+departures) per hour.
        capacity = runways * 22
        total_traffic = arr + dep
        ratio = total_traffic / capacity
        
        # Base delay increases exponentially as traffic exceeds capacity
        base_delay = 10.0 * (ratio ** 1.8)
        
        # Fetch modifier values
        weather_p = weather_penalties[weather]
        peak_p = 15.0 if is_peak else 0.0
        day_p = day_penalties[day]
        
        # Random environmental noise (variance in operations)
        noise = np.random.normal(0, 4.0)
        
        # Total delay calculation
        delay = base_delay + weather_p + peak_p + day_p + noise
        
        # Clamping delays to be non-negative
        delay = max(0.0, delay)
        delays.append(round(delay, 2))

    # 4. Define Congestion Level Class
    # If delay is 25 minutes or more, it is categorized as High congestion, otherwise Low.
    congestion_levels = ["High" if d >= 25.0 else "Low" for d in delays]

    # 5. Create DataFrame and Save
    df = pd.DataFrame({
        'Arriving_Flights_Per_Hour': arriving_flights,
        'Departing_Flights_Per_Hour': departing_flights,
        'Active_Runways': active_runways,
        'Weather_Condition': weather_conditions,
        'Peak_Hour': peak_hours,
        'Day_of_Week': days_of_week,
        'Predicted_Delay_Minutes': delays,
        'Congestion_Level': congestion_levels
    })

    df.to_csv(file_path, index=False)
    print(f"Dataset saved successfully to: {os.path.abspath(file_path)}")
    print(df.head())

if __name__ == "__main__":
    generate_synthetic_data()
