import pandas as pd
from utils.data_loader import loadData
from schema import (FuelPriceTrendRequest, FuelPriceTrendResponse,  
                    CitywiseFuelPriceAnalysisRequest, CitywiseFuelPriceAnalysisResponse,
                    FuelGapAnalysisRequest, FuelGapAnalysisResponse, DataCorrelationrequest, DataCorrelationResponse, 
                    VolatilityAnalysisRequest, VolatilityAnalysisResponse, 
                    DataLoadCheckResponse,
                    MovingAverageRequest, MovingAverageResponse
                    )
from fastapi import APIRouter, HTTPException
from typing import Any, Optional


router = APIRouter()
data = loadData(r"../Data/Petrol_Diesel_Prices.csv")


@router.post("/data_load_check", response_model=DataLoadCheckResponse)
def data_load_check():
    """ Basic endpoint to check if the API is working and data is loaded. """
    if data.shape[0]:
        return {"message": "success", "rows_loaded": data.shape[0]}
    return {"message": "data not loaded", "rows_loaded": 0}


@router.post("/trend_analysis", response_model=FuelPriceTrendResponse)
def trend_analysis(request: FuelPriceTrendRequest):
    """ Analyze fuel price trends over a specified date range for each city and fuel type. citywise trend analysis. 
    Returns whether the fuel prices are increasing, decreasing, or stable. """
    start_date = request.start_date
    end_date = request.end_date
    city = request.city

    filtered_data = data[(data['Calendar Day'] >= start_date) & (data['Calendar Day'] <= end_date)]
    if city:
        filtered_data = filtered_data[filtered_data['Metro Cities'] == city]
    
    start_date_fuel_price = filtered_data[filtered_data['Calendar Day'] == start_date]
    end_date_fuel_price = filtered_data[filtered_data['Calendar Day'] == end_date]

    final_df = pd.merge(start_date_fuel_price, end_date_fuel_price,on=['Metro Cities','Products '], how='inner', suffixes=('_start', '_end'))
    final_df['trend'] = final_df.apply(lambda row: 'increasing' if row['PD RSP_end'] > row['PD RSP_start'] else ('decreasing' if row['PD RSP_end'] < row['PD RSP_start'] else 'stable'), axis=1)
    final_df.rename(columns={"Metro Cities":"city","Calendar Day_start":"start_date",
                             "Calendar Day_end":"end_date","PD RSP_start":"start_price",
                             "PD RSP_end":"end_price","Products ":"fuel_type"}, inplace=True)
    
    # filtered_df = data[(data['PD RSP'] > min_price) & (data['PD RSP'] < max_price)]
    return{
        "trends": final_df[["city","fuel_type","start_date","end_date","start_price","end_price","trend"]].to_dict(orient='records')
    }

@router.post("/citywise_analysis", response_model=CitywiseFuelPriceAnalysisResponse)
def citywise_analysis(request: CitywiseFuelPriceAnalysisRequest):
    """ Calculate average fuel prices for each city within a date range and rank them. rank 1 being the highest average price.  
     Returns a list of cities with their average fuel prices and ranks. """
    start_date = request.start_date
    end_date = request.end_date
    fuel_type = request.fuel_type
    filtered_df = data[(data['Calendar Day'] >= start_date) & (data['Calendar Day'] <= end_date)]
    if fuel_type:
        filtered_df = filtered_df[filtered_df['Products '] == fuel_type]
    
    average_prices = filtered_df.groupby(['Products ', 'Metro Cities'],as_index=False).agg({'PD RSP': 'mean'}).sort_values(by='PD RSP', ascending=False)
    average_prices['rank'] = average_prices.groupby(['Products '],as_index=False).cumcount() + 1
    average_prices.rename(columns={"Metro Cities":"city","Products ":"fuel_type","PD RSP":"average_price"}, inplace=True)
    return CitywiseFuelPriceAnalysisResponse.model_validate({
        "analysis": average_prices[["city","fuel_type","average_price","rank"]].to_dict(orient='records')
    }).model_dump()

@router.post("/moving_average", response_model=Any)
def calculate_moving_average(request: MovingAverageRequest):
    """ Calculate the moving average and moving median of fuel prices with a specified window size. using get method and query parameter."""
    # df = pd.read_csv(r"C:\Users\Lenovo\Downloads\project\fuel_price_analysis_api\Data\Petrol_Diesel_Prices.csv") 
    city = request.city
    fuel_type = request.fuel_type
    start_date = request.start_date
    end_date = request.end_date
    filtered_data = data[(data['Calendar Day'] >= start_date) & (data['Calendar Day'] <= end_date)]
    if city:
        filtered_data = filtered_data[filtered_data['Metro Cities'] == city]    
    if fuel_type:
        filtered_data = filtered_data[filtered_data['Products '] == fuel_type]   
    filtered_data = filtered_data.sort_values(by=['Calendar Day'])
    filtered_data['moving_average'] = filtered_data['PD RSP'].rolling(window=request.window_size).mean()
    filtered_data['moving_median'] = filtered_data['PD RSP'].rolling(window=request.window_size).median()
    return MovingAverageResponse.model_validate({
        "analysis": filtered_data[['Metro Cities', 'Products ', 'Calendar Day', 'PD RSP', 'moving_average', 'moving_median']].rename(columns={
            'Metro Cities': 'city',
            'Products ': 'fuel_type',
            'Calendar Day': 'date',
            'PD RSP': 'price'
        }).to_dict(orient='records')}).model_dump()    


@router.post("/fuel_type_gap_analysis", response_model=FuelGapAnalysisResponse)
def fuel_type_gap_analysis(request: FuelGapAnalysisRequest):
    """ Analyze the price gap between petrol and diesel for each city over a specified date range.
    Returns the price gap along with petrol and diesel prices for each city and date. """
    start_date = request.start_date
    end_date = request.end_date
    city = request.city

    filtered_df = data[(data['Calendar Day'] >= start_date) & (data['Calendar Day'] <= end_date)]
    if city:
        filtered_df = filtered_df[filtered_df['Products '] == city]
    petrol_df = filtered_df[filtered_df['Products '] == 'Petrol'][['Metro Cities', 'Calendar Day', 'PD RSP']].rename(columns={'PD RSP':'petrol_price'})
    diesel_df = filtered_df[filtered_df['Products '] == 'Diesel'][['Metro Cities', 'Calendar Day', 'PD RSP']].rename(columns={'PD RSP':'diesel_price'})
    merged_df = pd.merge(petrol_df, diesel_df, on=['Metro Cities', 'Calendar Day'])
    merged_df['price_gap'] = merged_df['petrol_price'] - merged_df['diesel_price'] 
    merged_df.rename(columns={'Calendar Day':'date', 'Metro Cities': 'city'}, inplace=True)
    return FuelGapAnalysisResponse.model_validate({ 
        "gap": merged_df[['city', 'date', 'petrol_price', 'diesel_price', 'price_gap']].to_dict(orient='records')
    }).model_dump()

@router.post("/volatility_analysis", response_model=VolatilityAnalysisResponse)
def volatility_analysis(request: VolatilityAnalysisRequest):
    """ Analyze the volatility of fuel prices for each city and fuel type over a specified date range.
    Volatility is measured as the standard deviation of fuel prices. #volatility means standard deviation of prices"""
    start_date = request.start_date
    end_date = request.end_date 
    fuel_type = request.fuel_type

    filtered_data = data[(data['Calendar Day'] >= start_date) & (data['Calendar Day'] <= end_date)]
    if fuel_type:
        filtered_data = filtered_data[filtered_data['Products '] == fuel_type]
    volatility_df = filtered_data.groupby(['Products ', 'Metro Cities'],as_index=False).agg({'PD RSP': 'std'})
    volatility_df.rename(columns={"Metro Cities":"city","Products ":"fuel_type","PD RSP":"volatility"}, inplace=True)
    return  {"analysis":volatility_df[["city","fuel_type","volatility"]].sort_values(['fuel_type', 'volatility']).to_dict(orient='records')}


@router.post("/correlation_analysis", response_model=Any)
def correlation_analysis(request: DataCorrelationrequest):
    """ Analyze the correlation between petrol and diesel prices for each city over a specified date range.
    Returns the correlation coefficient for each city. correlation means how closely the prices of petrol and diesel move together."""
    start_date = request.start_date
    end_date = request.end_date
    city = request.city

    filtered_data = data[(data['Calendar Day'] >= start_date) & (data['Calendar Day'] <= end_date)]
    if city:
        filtered_data = filtered_data[filtered_data['Metro Cities'] == city] 
    
    petrol_df = filtered_data[filtered_data['Products '] == 'Petrol'][['Metro Cities', 'Calendar Day', 'PD RSP']].rename(columns={'PD RSP':'petrol_price'})
    diesel_df = filtered_data[filtered_data['Products '] == 'Diesel'][['Metro Cities', 'Calendar Day', 'PD RSP']].rename(columns={'PD RSP':'diesel_price'})
    filtered_data = pd.merge(petrol_df, diesel_df, on=['Metro Cities', 'Calendar Day'])
    filtered_data = filtered_data.groupby(['Metro Cities'])[['petrol_price', 'diesel_price']].corr().reset_index()
    corr_result = []
    for city_name in filtered_data['Metro Cities'].unique():
        corr_value = filtered_data[
            (filtered_data['Metro Cities'] == city_name) &
            (filtered_data['level_1'] == 'diesel_price') &
            (filtered_data['petrol_price'].notna())
        ]['petrol_price'].values

        if len(corr_value) > 0:
            corr_result.append({
                "city": city_name,
                "correlation_petrol_diesel": float(corr_value[0])
            })

    return corr_result

    # filtered_data['correlation_coefficient'] = filtered_data[['petrol_price', 'diesel_price']].corr()
    # return filtered_data[['petrol_price', 'diesel_price']].corr().to_dict(orient='records')
    # filtered_data.rename(columns={"Metro Cities":"city"}, inplace=True)

    # return DataCorrelationResponse.model_validate({
    #     "correlations": filtered_data.to_dict(orient='records')
    # }).model_dump()