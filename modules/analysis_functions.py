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

def get_correct_classes(group_classes, correct_classes, ds_county):
    '''

    This function accepts a list of class ids associated with a broader group (group_classes), a list of the classes found to be in the county
    dataset (correct_classes), and the county dataset (ds_county). The function goes through the class ids in the group and checks if the class
    id is within the class ids found in the county dataset. The function adds the class id to a list of verified class ids and counts the number
    of verified class ids. If the number of verified class ids is greater than 0, then the sum of the class id pixel counts for classes in the 
    group is found. 

    Inputs
    ---------------------------------
    group_classes - List of class ids for classes within the defined group
    correct_classes - List of classes that have been stated to be in the county dataset
    ds_county - County dataset, includes the data variables: "class_count", "null_count", and "all_count"

    Outputs
    ---------------------------------
    ds_grouped - Data array with the variable: "class_count"
    
    '''

    # List of classes in the group that are present in the dataset
    present_classes = []

    # Number of classes in the group that are present in the dataset
    present_classes_count = 0

    # For-loop: Goes through each class within the given group, checks if it is present in the data, and adds
    # the class id to a list of verified classes
    for i in range(0, len(group_classes)):

        # Retrieving the class id from the group
        group_class = group_classes[i]

        # If-loop: Goes through the classes present in the county dataset and checks if the group class is present
        if group_class in correct_classes:

            # Adds class id to list of verified class ids that are in the county dataset
            present_classes.append(group_class)

            # Increases the number of verified class ids that are in the county dataset
            present_classes_count += 1

        # If class id is not in the county dataset, prints a warning
        else:
            
            # Displaying a warning to the user that the class id from the group is not in the county dataset 
            print(f"Warning! Class {group_class} was not found in the dataset")

    # Displays the list of group classes that are verified to be present in the county dataset
    print(f"Grouping classes: {present_classes}")

    # If-statement: if the number of verfied class ids is greater than zero, sum the class pixel counts 
    if present_classes_count > 0:

        # Retrieving the class count for the 1st class id in the list of verified class ids
        ds_grouped = ds_county.sel(classification = present_classes[0])["class_count"]

        # If the number of verified class ids is greater than 1, add aditional class counts
        if present_classes_count > 1:

            # Goes through the remaining verified class ids and adds class count to total sum
            for j in range(1,present_classes_count):

                # Retrieiving the class count for the class id and adding it to the group total
                ds_grouped += ds_county.sel(classification = present_classes[j])["class_count"]
    
    # If no class ids from the group are found in the county dataset, prints a warning 
    else:

        # Displays that no class ids from the group were found in the county dataset
        print("Could not perform grouping! Correct classes were not found!")

        # Setting a false value to return
        ds_grouped = -1
    

    # Returns the dataset with the group classified pixel total
    return(ds_grouped)

def SLR_model(X, Y, alpha):
    '''
    
    Creating the Simple Linear Regression (SLR) model: Y ~ X (also defined as Y = beta_0 + beta_1*X). The function accepts a data array of observed 
    X values and a data array of observed Y values, where each observation is a year with (X,Y). The function also accepts the significance level
    (alpha). The model parameters are estimated as b1 for beta_1 (slope), b0 for beta_0 (intercept), Mean Squared Error (MSE) for sigma^2 (variance), 
    and the standard deviation of the slope estimate b1 (sigma{beta_1}). The function calculates the predicted Y values (Y_hat) based on the observed
    X values. The function then performed a two-sided t-test for signficance of the slope estimate (b1). The test operates under the null hypothesis
    H0: beta_1 = 0 and the alternative hypothesis Ha: beta_1 != 0. The function states if the null hypothesis is rejected or not. The function also 
    calculates the correlation coffficent and displays it. The estimated b0 and b1, the fitted Y values (Y_hat), and the residuals are returned to
    the parent function

    Inputs
    ---------------------------------
    X - Data array of observed X values [units: pixels]
    Y - Data array of observed Y values [units: pixels]
    alpha - the signficance level used in the two-sided t-test

    Outputs
    ---------------------------------
    b0 - estimate for the intercept parameter
    b1 - estimate for the slope coefficient parameter
    Y_hat - fitted Y values based on the model and observed X values: Y_hat = b0 + b1*X [units: pixels]
    residual - difference in observed Y and fitted Y: residuals = Y - Y_hat
    
    '''

    # Calculating the mean of X and Y 
    X_mean = X.mean()
    Y_mean = Y.mean()

    # Calculating the Sum of Squares for X (SSX), for Y (SSY), and X & Y (SSXY)
    SSX = ((X - X_mean)**2).sum()
    SSY = ((Y - Y_mean)**2).sum()
    SSXY = ((X - X_mean)*(Y - Y_mean)).sum()

    # Estimated slope (b1) and intercept (b0)
    b1 = float(SSXY / SSX)
    b0 = float(Y_mean - X_mean*b1)

    # Printing the SLR model with the estimated values
    print(f"The SLR Model is: \nY ~ {b0:.3f}+{b1:.3f}*X")

    # Fitting the Y values based on the model and observed X values
    Y_hat = b0 + X*b1

    # Calculating the residual
    residuals = Y - Y_hat

    # Calculating the number of observation
    n = len(X)

    # Calculating the degrees of freedom for the two-sided t-test
    df = n - 2

    # Calculating the Mean Square Error
    MSE = float(((residuals**2).sum())/df)

    # Calculating the estimated standard deviation of the slope 
    s_b1 = np.sqrt(MSE/SSX)

    # Calculating the critical t-value and conducting the two-sided t-test
    crit_t = stats.t.ppf(1-alpha/2, df) # [10]
    t = abs(b1/s_b1)
    probability = 2*(1- stats.t.cdf(t, df=df)) # [11]

    # Displaying the results of the hypothesis test
    if t > crit_t:
        # Displays a message rejecting the null hypothesis if the t-value is greater than the critical t-value
        print(f"Reject H0, there is sufficient evidence (P = {probability:3f}) to reject the null hypothesis.")
    else:
        # Otherwise, displays a message that the null hypothesis was failed to be rejected
        print(f"Fail to reject H0, there is insufficient evidence (P = {probability:3f}) to reject the null hypothesis.")

    # Calculating the estimate for the pearson's correlation coefficient
    r = SSXY / np.sqrt(SSX*SSY)

    # Displaying the estimate for the pearson's correlation coefficient
    print(f"The correlation coefficient is: {r:3f}")

    # Returning the estimated b0 and b1, the fitted Y values (Y_hat), and the residuals
    return b0,b1,Y_hat,residuals

def SLR_model_iterative(X, Y, alpha):
    '''

    Creating the Simple Linear Regression (SLR) model: Y ~ X (also defined as Y = beta_0 + beta_1*X). The function accepts a data array of observed 
    X values and a data array of observed Y values, where each observation is a year with (X,Y). The function also accepts the significance level
    (alpha). The model parameters are estimated as b1 for beta_1 (slope), b0 for beta_0 (intercept), Mean Squared Error (MSE) for sigma^2 (variance), 
    and the standard deviation of the slope estimate b1 (sigma{beta_1}). The function calculates the predicted Y values (Y_hat) based on the observed
    X values. The function then performed a two-sided t-test for signficance of the slope estimate (b1). The test operates under the null hypothesis
    H0: beta_1 = 0 and the alternative hypothesis Ha: beta_1 != 0. The function states if the null hypothesis is rejected or not. The function also 
    calculates the correlation coffficent and displays it. The estimated b0 and b1, the fitted Y values (Y_hat), and the residuals are returned to
    the parent function. Unlike the SLR_model function, which is vectorized, this function uses for-loops for calculations at each observation.

    Inputs
    ---------------------------------
    X - Data array of observed X values [units: pixels]
    Y - Data array of observed Y values [units: pixels]
    alpha - the signficance level used in the two-sided t-test

    Outputs
    ---------------------------------
    b0 - estimate for the intercept parameter
    b1 - estimate for the slope coefficient parameter
    Y_hat - fitted Y values based on the model and observed X values: Y_hat = b0 + b1*X [units: pixels]
    residual - difference in observed Y and fitted Y: residuals = Y - Y_hat
    
    '''
    # Calculating the number of observation
    n = len(X)

    # Calculating the mean of X and Y 
    X_mean = X.mean()
    Y_mean = Y.mean()

    # Calculating the Sum of Squares for X (SSX)
    SSX = 0
    for i in range(0, n):
        SSX += (X[i] - X_mean)**2

    # Calculating the Sum of Squares for Y (SSY)
    SSY = 0
    for j in range(0, n):
        SSY += (Y[j] - Y_mean)**2

    # Calculating the Sum of Squares for X & Y (SSXY)
    SSXY = 0
    for k in range(0, n):
        SSXY += (X[k] - X_mean)*(Y[k] - Y_mean)

    # Estimated slope (b1) and intercept (b0)
    b1 = float(SSXY / SSX)
    b0 = float(Y_mean - X_mean*b1)

    # Printing the SLR model with the estimated values
    print(f"The SLR Model is: \nY ~ {b0:.3f}+{b1:.3f}*X")

    # Fitting the Y values based on the model and observed X values
    Y_hat = []
    for i2 in range(0,n):
        Y_hat.append(b0 + X[i2]*b1)

    # Calculating the residual
    residuals = []
    for j2 in range(0,n):
        residuals.append(Y[j2] - Y_hat[j2])

    # Calculating the degrees of freedom for the two-sided t-test
    df = n - 2

    # Calculating the Mean Square Error
    MSE = 0
    for k2 in range(0,n):
        MSE += residuals[k2]**2
    MSE = MSE / df

    # Calculating the estimated standard deviation of the slope 
    s_b1 = np.sqrt(MSE/SSX)

    # Calculating the critical t-value and conducting the two-sided t-test
    crit_t = stats.t.ppf(1-alpha/2, df) # [10]
    t = abs(b1/s_b1)
    probability = 2*(1- stats.t.cdf(t, df=df)) # [11]

    # Displaying the results of the hypothesis test
    if t > crit_t:
        # Displays a message rejecting the null hypothesis if the t-value is greater than the critical t-value
        print(f"Reject H0, there is sufficient evidence (P = {probability:3f}) to reject the null hypothesis.")
    else:
        # Otherwise, displays a message that the null hypothesis was failed to be rejected
        print(f"Fail to reject H0, there is insufficient evidence (P = {probability:3f}) to reject the null hypothesis.")

    # Calculating the estimate for the pearson's correlation coefficient
    r = SSXY / np.sqrt(SSX*SSY)

    # Displaying the estimate for the pearson's correlation coefficient
    print(f"The correlation coefficient is: {r:3f}")

    # Returning the estimated b0 and b1, the fitted Y values (Y_hat), and the residuals
    return b0,b1,Y_hat,residuals