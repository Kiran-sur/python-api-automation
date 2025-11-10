from behave import given, when, then
import requests
from utilities.configuration import getconfig
from utilities.resorces import ApiResources

def after_scenario(context, scenario):
    if hasattr(context, 'Project'):
        print(f"Response Status Code: {context.response.status_code}")
        print(f"Response Body: {context.response.text}")
        
   
