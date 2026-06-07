from dotenv import load_dotenv
load_dotenv() ## load all the environment variables

import streamlit as st
import os 
import sqlite3

import google.generativeai as genai

## configure our API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

for m in genai.list_models():
    print(m.name)