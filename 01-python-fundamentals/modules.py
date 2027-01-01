import math  #import math  # import the entire math module
from math import sqrt, pi # only import sqrt and pi from math module
import random 
import datetime
import os
import pandas as pd # alias for pandas library
import pydantic
import matplotlib
sqrt(16)
number = random.randint(1, 10)
choice = random.choice(['apple', 'banana', 'cherry'])
today = datetime.date.today()
print(today)
now = datetime.datetime.now()
print(now)
current_directory = os.getcwd()
print(current_directory)
print(pd.__version__)
print(pydantic.__version__)