sports_text = "Let's go to the baseball game and watch some sports!"
finance_text = "The stock market was way down today, I'm going to lose money!"

query = "How did the stock market do today?"
import boto3

import json

import os




json_request = {"inputText": "this is where you place your input text"} 
body = json.dumps(json_request)
print(body)

