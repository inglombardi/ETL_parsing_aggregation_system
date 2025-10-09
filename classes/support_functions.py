import datetime                   # useful to obtain hour
import os
#import numpy as np                # chosen as Standard Approach to do Linear Algebra computation
#import pandas as pd               # chosen as Standard Approach to analyse data or do computation with sheet from Excel/CSV
#import matplotlib.pyplot as plt


N_sec_in_1_min = 60
N_sec_in_1_hour = N_sec_in_1_min**2

def describe_obj(d: dict):
  """
  :param d: self.__dict__
  :return: dict converted into macro string
  """
  return '\n'.join(f"{key}: {val}" for key, val in d.items())



def display_status_msg(string):
  print("**********************************************************************************************************************************************************************************")
  print(f"\t\t\t\t\t\t\t*****{string}*****")
  print("**********************************************************************************************************************************************************************************")



def generate_log(header=None):
  """ Generate a log for each attempt to do a stability """
  start_time = datetime.datetime.now()
  filename = f"Test_{start_time.strftime('%Y%m%d_%H%M%S')}__{header}.txt"
  return filename


def initialize_log(log_file):
  """ This functions just writes the header on the log file """
  # log_file = 'test_log.txt'
  # if not os.path.exists(log_file):
  with open(log_file, 'w') as file:
    file.write(
      f"--------------------------------------------------------------------------------------------------------------------------------------------------------------\n"
      "@Main Author of this test: Nicola Lombardi -SW Engineer - Senior Python Developer – DevOps\n"
      "--------------------------------------------------------------------------------------------------------------------------------------------------------------\n"
      "@TestPlan: present \n"
      "@Purpose: Development of a Software emulating a Contact Insertion in a Back Storage System with items in a Online cart.\n"
      f"@DateCreated: {datetime.date.today()}\n"
      "@Patterns: \n\t\t\tSOLID, OOP, Modularity, Strategy Patterns, Single Responsibility Principle, State Patterns\n"
      "--------------------------------------------------------------------------------------------------------------------------------------------------------------\n"
    )


def create_and_write_log(header=None):
  """Create a log file inside the 'logs' directory and return its path."""
  # Ensure 'logs' directory exists
  log_dir = os.path.join(os.getcwd(), "logs")
  os.makedirs(log_dir, exist_ok=True)

  # Generate log filename
  log_filename = generate_log(header=header)
  total_path = os.path.join(log_dir, log_filename)

  # Initialize it with header information
  initialize_log(log_file=total_path)

  print(f"[LOG] Created: {total_path}")
  return total_path
