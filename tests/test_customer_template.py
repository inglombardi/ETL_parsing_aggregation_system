from classes.customer_template import Customer
import unittest
from classes.support_functions import *


# c1 = Customer(name="Nicola", surname="Lombardi", domain="cisco.com")

class TestContactInsertion(unittest.TestCase):
    # __________________________________________
    #       Sample definitions
    # __________________________________________
    def setUp(self):
        """Set up test data"""

        ##############################################
        # First Sample (valid) : validation model
        ##############################################

        """ Sample for test_valid_contact_insertion just to check if the Module create the data structure  """
        # Self here -> This is the local context of the TestContactInsertion (GETTER AND SETTERN MISSING AND NOT NEEDED)
        self.valid_name = "Nicola"
        self.valid_surname = "Lombardi"
        self.valid_domain = "gmail.com"

        #####################################################################
        # Other Sample ( Emulating the customer's mistakes )
        #####################################################################
        self.invalid_domain = ".com" # '.' forgotten the Second Level Domain (SLD)
        self.invalid_name = "Nicola007" # name with digits
        self.invalid_surname = "Lombardi@#" # surname correct but email with '#'

        """ Sample for test_name_surname_length just to check if the Module checks for wrong lengths """
        self.long_name = "N" * 256 # > 255
        self.long_surname = "L" * 256


    def test_valid_creation(self):
        c_sample_correct = Customer(name=self.valid_name,
                                    surname=self.valid_surname,
                                    domain=self.valid_domain)
        # Do the check with the CORRECT SAMPLE
        self.assertEqual(c_sample_correct.name, self.valid_name)
        self.assertEqual(c_sample_correct.surname, self.valid_surname)
        temp = f"{self.valid_name}.{self.valid_surname}@{self.valid_domain}"
        self.assertEqual(c_sample_correct.email, temp)

    def test_name_surname_length(self):
        """Test that name and surname cannot exceed 255 characters"""
        with self.assertRaises(ValueError): # LONG NAME CASE --> FAILURE
            Customer(name=self.long_name, surname=self.valid_surname, domain=self.valid_domain)

        with self.assertRaises(ValueError): # LONG SURNAME CASE --> FAILURE
            Customer(name=self.valid_name, surname=self.long_surname, domain=self.valid_domain)

if __name__ == '__main__':
    unittest.main()