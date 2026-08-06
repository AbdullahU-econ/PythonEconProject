from cProfile import label
import requests
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

TR_inflation=requests.get("http://api.worldbank.org/v2/country/TUR/indicator/FP.CPI.TOTL.ZG?date=2010:2024&format=json")
TR_GDP=requests.get("http://api.worldbank.org/v2/country/TUR/indicator/NY.GDP.MKTP.KD.ZG?date=2010:2024&format=json")

def getdata(data):
    if data == 200:
        print("success")
    else:
        print("error")

getdata(TR_inflation.status_code)
getdata(TR_GDP.status_code)

#datas.json
tr_inflation_data = TR_inflation.json()
tr_gdp_data=TR_GDP.json()

#Countable datas
print(len(tr_inflation_data))
print(len(tr_gdp_data))

#date and valuables lists
#print(len(tr_inflation_data[1])) #15
#print(len(tr_gdp_data[1]))     #15

#x
x=pd.DataFrame(tr_inflation_data[1])
pd_inflation_tr=x[["date","value"]]
pd_inflation_tr.columns = ['Year', 'inflation']
#y
y=pd.DataFrame(tr_gdp_data[1])
pd_gsyih=y[["date","value"]]
pd_gsyih.columns = ['Year', 'GDP Growth Rate']

print(pd_inflation_tr)
print(pd_gsyih)

new_list=pd.merge(pd_inflation_tr,pd_gsyih,on='Year')
print(new_list)

x=pd_inflation_tr['Year'].unique()[::-1]
y=pd_gsyih['GDP Growth Rate'].unique()[::-1]
z=pd_inflation_tr['inflation'].unique()[::-1]

def graph():
    (my_fig, my_axe) = plt.subplots()
    my_axe.set_title("Türkiye Inflation and GDP Growth Rate")
    my_axe.set_xlabel("Years")
    my_axe.set_ylabel("Percentage (%)")
    my_axe.plot(x, z, color="red", alpha=1,label="Inflation")
    my_axe.plot(x, y, color="blue", alpha=0.9,label="GDP Growth Rate")
    my_axe.legend()
    plt.show()

graph()