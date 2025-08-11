"""
NewsGenie - AI-Powered News Assistant
Main application entry point
"""
import streamlit as st
import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from ui.streamlit_app import main

if __name__ == "__main__":
    main() 