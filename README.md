# British Airways Data Science Projects

This repository contains two data science projects completed for British Airways as part of a virtual experience program. The projects demonstrate skills in data analysis, predictive modeling, and business intelligence.

## Project Structure

```
BA/
├── Task1/                          # Lounge Eligibility Lookup
│   ├── Lookup.py                   # Main Python script
│   ├── flight_schedule.xlsx         # Input data
│   ├── flight_schedule.csv         # Input data (CSV)
│   ├── lounge_eligibility_lookup.xlsx  # Generated output
│   ├── BA_Lounge_Lookup_Table.xlsx # Reference table
│   └── Lounge Eligibility Lookup Template - Task 1.xlsx
│
├── Task2/                          # Customer Booking Prediction
│   ├── Getting Started.ipynb       # Jupyter notebook with full analysis
│   ├── customer_booking.csv        # Dataset (50,000 records)
│   ├── feature_importances.png     # Feature importance visualization
│   └── booking_model_summary.pptx  # Executive summary presentation
│
└── README.md
```

## Projects Overview

### Task 1: Lounge Eligibility Lookup Table

**Objective:** Create a lookup table to determine lounge eligibility based on flight routes, aircraft type, and tier status.

**Process:**
1. Load flight schedule data from Excel
2. Group flights by Haul type (SHORT/LONG), Region, and Aircraft Type
3. Calculate tier passenger percentages (Tier 1, Tier 2, Tier 3)
4. Generate eligibility lookup table

**Run:**
```bash
cd Task1
python Lookup.py
```

### Task 2: Customer Booking Prediction

**Objective:** Build a predictive model to forecast booking completion.

**Key Components:**
- Exploratory Data Analysis (EDA) on 50,000 customer records
- Feature engineering (group indicators, purchase timing, stay duration)
- Random Forest classification with 5-fold cross-validation
- Feature importance analysis
- PowerPoint summary presentation

**Model Performance:**
- Accuracy: ~85%
- ROC AUC: ~0.67
- Top Features: Flight duration, length of stay, purchase lead time

**Open notebook:**
```bash
cd Task2
jupyter notebook "Getting Started.ipynb"
```

## Key Findings

- Booking completion rate: ~15% (significant class imbalance)
- Flight duration and trip characteristics are strong predictors
- Customer preferences (baggage, seats, meals) correlate with completion

## License

This project is for educational purposes as part of the British Airways Virtual Experience Program.
