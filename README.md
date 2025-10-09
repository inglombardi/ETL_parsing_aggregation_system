# A project as A proof of my Seniority with a simple task
This project was designed as a technical showcase of advanced Python development skills, simulating the architecture, debugging discipline, and 
software engineering mindset expected from a senior-level developer.



This project implements a complete simulation of a shopping cart system using advanced Object-Oriented Programming (OOP) and Software Engineering principles 
such as SOLID, SRP, and ETL (Extract, Transform, Load) design. The design pattern chosen for this scope are:
- Observer
- Strategy / Open Closed

Starting from the initial laboratory specifications (scope.txt), this project was developed to derive and implement a full software architecture for a modular shopping cart system.
From the textual requirements, the following engineering steps were executed:

Requirement derivation: the behavioral, functional, and testing needs were extracted and formalized from the original lab description, ensuring complete traceability between specification and implementation.

UML structural design: class diagrams and component relationships were created to define the system architecture, applying OOP and SOLID principles (Single Responsibility, Open/Closed, etc.).

Test plan definition: a structured validation approach was designed, covering all functional and edge cases of the cart–customer–product flow, including error handling and ETL logging verification.

This approach demonstrates a systematic software engineering process, where each development phase — from requirements to UML and validation — contributes to a coherent, testable, and extensible codebase.
The result is a project that not only meets the functional scope but also showcases advanced design maturity, traceability, and maintainability expected from a senior Python developer.


The project’s purpose is to:

1) Simulate an e-commerce workflow with customers, carts, and products.

2) Integrate data persistence, traceability via Git hashing, and unit testing.

3) Provide a debuggable Python environment to verify logic and trace execution flow through log files.

4) Apply design patterns (Strategy and Observer) and runtime behavior changes (e.g., Happy Hour price policy).



# Getting Started

To replicate the project and environment setup, refer to the following guides:

Installation process
Follow the wiki.

# Software dependencies
-	Linux or Windows Sub-system for Linux (optional) or Ubuntu Virtualbox machine
-	PyCharm + Python Interpreter 3.12 (mandatory, at least 3.10)
-	Docstrings extension on PyCharm
-	GitBash (mandatory) or Git GUI (optional)
-	Jupyter Notebook shell with Docker or not (optional to debug)
-	GitHub Account + mail (mandatory)
-	Atlassian Source Tree + login with GitHub (optional)



# Project Structure
Training_da_Senior/
│
├── classes/
│   ├── c_bronze.py, c_silver.py, c_gold.py   # Customer specialization (Strategy Pattern)
│   ├── cart_template.py                      # Manages registration, unregistration, and billing
│   ├── customer_template.py, item_template.py# Core entities
│   ├── parser.py                             # ETL component (Extract, Transform, Load)
│   ├── git_support_functions.py              # Git hash and version traceability
│   └── support_functions.py                  # Logging and test helpers
│
├── tests/
│   ├── test_b_customer.py                    # Unit test: customer lifecycle (Bronze example)
│   ├── test_customer_template.py, test_happy_hour.py
│
├── logs/                                     # Generated runtime logs and backups
│
├── debug_session/                            # Documentation on debugging
│   └── Complete_guide_to_debug.pdf
│
├── images/, structure_image/, notebook/      # Supporting media and notebooks
│
├── main.py                                   # Entry point for orchestrating classes
├── display_project.py                        # Utility for displaying structure
└── scope.txt                                 # Original software requirements (lab specification)

# Build and Test

The debug and test sequences are described in the document
Complete_guide_to_debug.pdf


To execute the Bronze customer validation test:

python tests/test_b_customer.py


This test will:

Initialize a log file under /logs/ with dynamic datetime.

Retrieve and store the Git commit hash for traceability.

Create Bronze customers, assign products, and populate the cart.

Test registration, unregistration, and item addition/removal.

Perform ETL export and generate spending statistics.

Example log output:

Git hash: ['b123abc']
Registered customers: Nicola Lombardi, Mauro Tizio
Cart dispatch executed.
ETL summary saved to backup_test_of_Test_20251009_xxxxxx.txt

Calibration and Measurement (System Overview)

The full physical measurement system (when interfacing with hardware) is composed of:

MCU Controller (STM32F413ZHT6) – SPI Master

ADE9430ARDZ Front-End (Analog Devices) – SPI Slave

M4M-40 Three-Phase Analog Source – Voltage and current input generator

Before measurements, the ADE front-end must be calibrated.
A block schematic and procedure are available in the first figure of:
ADE9430 build and debug steps

### Core Features and Design

Object-Oriented Programming following SOLID principles.

Strategy Pattern: different price computation algorithms for Bronze, Silver, and Gold customers.

Observer-like Cart dispatch: handles multi-customer billing.

ETL logging: Extracts, transforms, and loads customer-cart data into persistent log files.

Git integration: Automatic commit hash retrieval for traceability.

Unit Testing & TDD approach using unittest.

Happy Hour feature: dynamic runtime discount policy (-50%).

Jupyter Notebook compatibility for exploratory testing.

### Example Workflow (from test_b_customer.py)

Customer Creation

customer1 = CustomerBronze("Nicola", "Lombardi", "gmail.com")


Product Definition

item1 = Product("t-shirt", 7)
item2 = Product("sock", 3)


#### Cart Registration

cart = Cart()
cart.register_customer(customer1, [item1, item2])
cart.dispatch()


#### ETL Summary

parser = CartETL(cart)
parser.save("backup_log.txt")

Contribute

Contributions are welcome to enhance the architecture, extend product classes, or integrate real database storage.

To contribute:

Fork the repository.

Create a feature branch (git checkout -b feature-name).

Commit your changes with a clear message.

Push to your fork and submit a Pull Request.

References

UML and debugging details: debug_session/Complete_guide_to_debug.pdf

SW Lab requirements: scope.txt

GitHub repository: https://github.com/inglombardi
