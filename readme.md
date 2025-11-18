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

# Local Setup

1. **Clone the repository**

    ```
    git clone https://github.com/SavinaSheoran/Fuel_Price_Analysis.git
    ```
2. **Download the Dataset**

    - Download the Petrol and Diesel RSP [Dataset](https://github.com/SavinaSheoran/Fuel_Price_Analysis/blob/main/Data/Petrol_Diesel_Prices.csv)
    - Place the CSV file in the `Data/` directory and rename it to `petrol_diesel_prices.csv`

3. **Activate virtual environment**
    - For Linux
        ```
        python -m venv venv 
        source venv/bin/activate
        ```

    - For Windows With CMD
        ```
        python -m venv venv 
        .\venv\Scripts\activate.bat
        ```
4. **Run the application**
    ```
    cd .\Fuel_Price_Analysis/app
    python main.py
    ```

5. **Access the API**

API Base URL: http://localhost:8000
Swagger UI: http://localhost:8000/docs

**EndPoint**

1. data_load_check

    `GET /data_load_check`

    - Checks if the dataset is successfully loaded into the API.
    - Response:
        ```json
        {
            "message": "success",
            "rows_loaded": 0
        }
        ```

2. Fuel Price Trend Analysis

    `POST /trend_analysis`

    - Analyzes whether fuel prices are increasing, decreasing, or stable between two dates for each city and fuel type.
    - Request:
        ```json
        {
            "start_date": "string",
            "end_date": "string",
            "city": "string"
        }
        ```
    - Response:
        ```json
        {
            "trends": [
                {
                "city": "string",
                "fuel_type": "string",
                "start_date": "string",
                "end_date": "string",
                "start_price": 0,
                "end_price": 0,
                "trend": "string"
                }
            ]
        }
        ```



3. Citywise Fuel Price Analysis

    `POST /citywise_analysis`

    - Calculates average fuel prices for each city and assigns rank (1 = highest average price).
    - Request:
        ```json
        {
            "start_date": "string",
            "end_date": "string",
            "fuel_type": "string"
        }
        ```
    - Response:
        ```json
        {
            "analysis": [
            {
            "city": "string",
            "fuel_type": "string",
            "average_price": 0,
            "rank": 0
                    }
                ]
        }
        ```

4. Moving Average & Moving Median

    `GET /moving_average?window_size=3`

    - Computes moving average and moving median for fuel    prices (default window = 3).
    - Request:
        ```json
            {
                "city": "string",
                "fuel_type": "string",
                "window_size": 0,
                "start_date": "string",
                "end_date": "string"
            }
        ```
    - Response
        ```json 
        {
            "analysis": [
                {
                    "date": "string",
                    "moving_average": 0,
                    "moving_median": 0
                }
            ]
        }
        ```

5. Fuel Type Gap Analysis

    `POST /fuel_type_gap_analysis`

    - Finds the price gap between Petrol and Diesel for each city and date.
    - Request:
        ```json
        {
            "start_date": "string",
            "end_date": "string",
            "city": "string"
        }
        ```
    - Response:
        ```json
        {
            "gap": [
                {
                "city": "string",
                "date": "string",
                "petrol_price": 0,
                "diesel_price": 0,
                "price_gap": 0
                }
            ]
        }
        ```


6. Volatility Analysis

    `POST /volatility_analysis`

    - Volatility = Standard deviation of prices.
    - Shows how "unstable" fuel prices are during the date range.

    - Request:
        ```json
        {
            "start_date": "string",
            "end_date": "string",
            "fuel_type": "string"
        }
        ```
    - Response:
        ```json
        {
            "analysis": [
                {
                "city": "string",
                "fuel_type": "string",
                "volatility": 0
                }
            ]
        }
        ```

7. Correlation Between Petrol & Diesel Prices

    `POST /correlation_analysis`

    - Shows how closely petrol and diesel prices move together.
    - Correlation coefficient (range: -1 to +1):
    - +1 → move together, 0 → no relationship, –1 → opposite movement

    - Request:
        ```json
        {
            "start_date": "string",
            "end_date": "string",
            "city": "string"
        }
        ```
    - Response:
        ```json
        {
            [
                {
                    "city": "string",
                    "correlation_petrol_diesel": 0
                }
            ]
        }   
        ```

**Data Format**
The CSV file should have the following columns:

Country: Always "India"
Year: Financial year in descriptive format (example: Financial Year (Apr - Mar), 2025)
Month: Month and year in descriptive format (example: June, 2025)
Calendar Day: Actual date in YYYY-MM-DD format (used for filtering/range queries)
Products: Product type ("Petrol" or "Diesel")
Metro Cities: City name (Delhi, Mumbai, Chennai, Kolkata)
Retail Selling Price: Price in INR per litre (Retail Selling Price of Petrol or Diesel)
Missing values are treated as 0 as per requirements.