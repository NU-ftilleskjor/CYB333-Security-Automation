# CYB333 Security Automation
Class Project

This will be a security automation coding project created to scan vulnerabilties in code. The code will contain two scripting languages called Python and Bash. Intent is to use both language's strengths accordingly for the best scanning results. After the coding project is completed, a vulnerbale code will be inputted to fully test the capabilities.

Project Objectives: The CI/CD pipeline is developed to automate linting using Flake8 and SAST scanning using Bandit against a custom redex pattern match to scan applicaion code for vulnerabilties via Bash and GitHub Actions. 

Prerequisites & Dependencies: flake8 and bandit are listed in the requirements.txt file
- Python 3.11+
- flake8==7.5.0
- bandit==1.9.4

Setup & Execution Instructions in own local terminal:
- Install requirements.txt using command "py -m pip install -r requirements.txt"
- Activate Python virtual environment using command "source ../.venv/Scripts/activate"
- Run security check using command "./scripts?Security_Checks.sh"

Testing Modes: The app/Test_Application.py script has been set up to have a Flawed Mode(shell=True) and a Safe Mode (shell=False) option. To toggle between both tests, comment out either section based on required results.
