# Fuel Price Analysis API
FastAPI-based REST API for analyzing Retail Selling Prices (RSP) of Petrol and Diesel in Metro Cities of India.
# DataSet
This API uses the Retail Selling Price dataset from NITI Aayog's National Data and Analytics Platform, covering petrol and diesel prices in metro cities (Delhi, Mumbai, Chennai, Kolkata).
# Tech Stack

- **Python 3.9+**
- **FastAPI** - Modern web framework for building APIs
- **Pandas** - Data analysis and manipulation
- **Uvicorn** - ASGI server

# Project Structure
```
fuel_price_analysis_api/
│
├── app/
│   ├── routers/
│   │   └── analysis.py         # API routes for fuel price analysis
│   │
│   ├── utils/
│   │   ├── data_loader.py      # Loads and preprocesses CSV data
│   │
│   ├── main.py                 # FastAPI application entry point
│   ├── schema.py               # Pydantic models for request/response validation
│   ├── requirements.txt        # Project dependencies
│
├── Data/
│   └── Petrol_Diesel_Prices.csv  # Dataset containing fuel prices
│
├── readme.md                   # Project documentation
```

# Setup Instructions

# Prerequisites

- Python 3.9 or higher

