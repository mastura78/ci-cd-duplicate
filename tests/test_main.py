import pandas as pd
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
from main import load_and_process_data
def test_no_duplicates():
  df = load_and_process_data(
      "/content/sample_data/dataset.csv", 
      "/content/sample_data/test_processed_dataset.csv"
      )
assert df.duplicated().sum() == 0, "Duplicate rows were not fully removed"
