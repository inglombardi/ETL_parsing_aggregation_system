# A project as A proof of my Seniority with a simple task
This project was designed as a technical showcase of advanced Python development skills, simulating the architecture, debugging discipline, and 
software engineering mindset expected from a senior-level developer.



This project implements a complete simulation of a shopping cart system using advanced Object-Oriented Programming (OOP) and Software Engineering principles 
such as SOLID, SRP, and ETL (Extract, Transform, Load) design. The design pattern chosen for this scope are:
- Observer
- Strategy / Open Closed

Starting from the laboratory specification document (scope.txt), this project was designed to derive requirements, define UML structures, and implement a complete test plan, transforming textual functional descriptions into a working and fully traceable software system.

Beyond the code itself, the project demonstrates a senior-level engineering workflow — combining architecture, debugging, versioning, and testing under a unified development environment.
Each stage of the process follows a rigorous path:

Requirement derivation → interpretation of the lab scope into explicit software requirements.

UML modeling → class, interaction, and responsibility diagrams based on OOP and SOLID design principles.

Implementation and validation → incremental coding supported by TDD and ETL-based runtime verification.

To ensure reproducibility, transparency, and technical rigor, the following full-stack development environment was employed:

Linux / Windows Subsystem for Linux or Ubuntu VirtualBox environment for cross-platform execution.

PyCharm IDE with Python 3.12 interpreter (≥3.10) and the Docstrings extension for in-code documentation.

GitBash (mandatory) or Git GUI for direct repository versioning and commit traceability.

Jupyter Notebook shell (with or without Docker) for real-time debugging and exploratory development.

GitHub integration (mandatory account setup for remote synchronization).

Atlassian SourceTree (optional) for graphical Git branch and commit management.

## SW Requirements

Requirement derivation: the behavioral, functional, and testing needs were extracted and formalized from the original lab description, ensuring complete traceability between specification and implementation.

<img width="883" height="663" alt="image" src="https://github.com/user-attachments/assets/59b09189-a1fb-4130-a71e-f3d61477e225" />

## UML

UML structural design: class diagrams and component relationships were created to define the system architecture, applying OOP and SOLID principles (Single Responsibility, Open/Closed, etc.).

<img width="823" height="331" alt="image" src="https://github.com/user-attachments/assets/774a0670-4506-4f4d-b109-cd2bfc1d3057" />

<img width="880" height="635" alt="image" src="https://github.com/user-attachments/assets/26290994-971e-48d8-a724-1033eadd26eb" />


<img width="382" height="859" alt="image" src="https://github.com/user-attachments/assets/c92bf5fe-f7a3-4af8-a98f-6fb94a1db471" />

## Test Plan

Test plan definition using Unittest: a structured validation approach was designed, covering all functional and edge cases of the cart–customer–product flow, including error handling and ETL logging verification.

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
<img width="774" height="465" alt="image" src="https://github.com/user-attachments/assets/a0a239ee-f8ca-453b-ba80-678083fbc51f" />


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
