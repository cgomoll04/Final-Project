import ee
import geemap
import os
import json
from xee import helpers
import xarray as xr
import shapely
from shapely.geometry import shape
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import geopandas as gpd
from scipy import stats

def select_county(county_boundaries,counties):
    '''
    This function takes the GeoJSON of county boundaries and a list of county names. The function prints the list of county names and accepts a user input for a county. 
    The function checks to make sure the county is within the list and repeats the prompt for user input if the county is not in the list. Once an acceptable county is
    selected, the function retrieves the geometry of the county (county_boundary) and the county area in acres (county_acres). The function then tells the user that the
    correct county has been found and returns the county geometry, county area in acres, and county name to the parent function. 

    Inputs
    ---------------------------------
    county_boundaries - Open GeoJSON file that contains the county names, geometries, area in acres, and many other properties
    counties - List of county names

    Outputs
    ---------------------------------
    county_boundary - Geometry of the user selected county
    county_acres - Area of the user selected county [units: acres]
    county - Name of the user selected county
    
    '''

    # Setting the index for the while-loop to the initial state
    correct_county = -1

    # Printing the list of counties for the user to choose from
    print(f"Please choose one of the following counties to analyze: \n{counties}")

    # While-loop: Retrieves a county name from the user and gets the county geometry and area in acres from the GeoJSON
    while correct_county == -1:
        # Prompting the user to enter a county
        county = input("Enter the county: ")

        # If-function: If the user input county is an acceptable county, continue retrieving county values
        if county in counties:
            
            # For-loop that goes through the GeoJSON of counties to find the matching county
            for i in range(0,len(county_boundaries["features"])):
                
                # Retrieving the county name from the open GeoJSON
                county_name = county_boundaries["features"][i]["properties"]["countyname"] #[1] 

                # If-loop: Retrieves the county geometry and area in acres for the matching county
                if county_name == county:

                    # Retrieving the county geometry (county_boundary)
                    county_boundary = county_boundaries["features"][i]["geometry"]

                    # Retrieiving the county area in acres (county_acres)
                    county_acres = county_boundaries["features"][i]["properties"]["gis_acres"]

                    # Changing the while-loop index in order to stop the while-loop
                    correct_county = 1

                    # Displaying to the user that a correct county was found
                    print("County found! Thank you for selecting a county.")
        else:

            # Displaying to the user that the input county could not be found
            print("Sorry, could not find that county! Please enter the county name correctly.")

    # Returning the county geometry, area in acres, and county name to the main function 
    return(county_boundary, county_acres, county)

def annual_class_counter(annual_nlcd, ds_county, year, nlcd_classes):
    '''
    This function accepts an image from one year in the clipped image collection for a county (annual_nlcd). The function then goes through each class in the image and
    calculates the total number of pixels in the image with that classification. The function saves this to the dataset for the county (ds_county). This function also
    calculates the total number of null valued pixels in the image and saves it to the dataset for the county under the variable "null_count", this is repeated for the
    sum of null valued pixels and pixels in the image with known classification values, this is saved to the county dataset under the variable "all_count". This is done 
    to check if there are classified pixels with unexpected values, if there are improperly classified pixels in a given year, then "all_count" will differ. This function
    does not technically return a variable but the variables "class_count", "null_count", and "all_count" are updated in the county dataset. 

    Inputs
    ---------------------------------
    annual_nlcd - Data array from dataset for county, for a single time (year) coordinate
    ds_county - Empty data array for county, includes the data variables: "class_count", "null_count", and "all_count"
    year - Index for the time coordinate (year) that was used to retrieve annual_nlcd
    nlcd_classes - List of assumed possible classes 

    Outputs
    ---------------------------------
    ds_county["class_count"] - Total count of pixels for each class in a given year for the county
    ds_county["null_count"] - Total count of null valued pixels in a given year for the county 
    ds_county["all_count"] - Total count of null valued pixels and correctly classified pixels in a given year for the county 
    
    '''
    # The number of NLCD classes that are in the dataset
    num_classes = len(nlcd_classes)

    # For-loop: Goes through each NLCD class and calculates the total pixels of that class in the image
    # this is then saves to the county dataset
    for i in range(0,num_classes):
        class_id = nlcd_classes[i]
        count = (annual_nlcd == class_id).sum() # [24]
        ds_county.isel(time = year, classification = i)["class_count"] += count["b1"]

    # Counting and saving the number of null pixels in the image to the county dataset
    ds_county.isel(time = year)["null_count"] += int(annual_nlcd["b1"].isnull().sum()) # [21] [24]

    # Counting and saving the number of null pixels and correctly classified pizels in the image to the county dataset
    ds_county.isel(time = year)["all_count"] += (int(annual_nlcd["b1"].isnull().sum()) + int(ds_county.isel(time = year)["class_count"].sum())) # [21] [24]

    # Returning to the main function
    return