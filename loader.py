# loader.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy.stats import chi2

# Load the datasets
intake_data = pd.read_csv("Austin_Animal_Center_Intakes-10-23-26.csv")
outcome_data = pd.read_csv("Austin_Animal_Center_Outcomes-10-23-26.csv")