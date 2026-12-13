JENKINS + PYTEST + PLAYWRIGHT WINDOWS DEMO

WHAT IS INCLUDED
- tests/test_login.py: two XPath-only Playwright tests
- requirements.txt: Python packages
- Jenkinsfile: Windows Jenkins Pipeline example

IMPORTANT
This demo uses page.set_content(), so the tests do not need an external website.
The browser still launches and performs real Playwright interactions.

RUN LOCALLY FIRST (Windows CMD)
1. Open Command Prompt in this project folder.
2. Run:
   python -m pip install -r requirements.txt
   python -m playwright install chromium
   python -m pytest -v --browser chromium --headed

JENKINS FREESTYLE JOB (beginner-friendly)
1. Create a Freestyle project.
2. Under Build Steps, select "Execute Windows batch command".
3. Use these commands, replacing the folder and Python paths if needed:

   cd /d "C:\PATH\TO\Jenkins_Playwright_Windows_Demo"
   "C:\PATH\TO\python.exe" -m pip install -r requirements.txt
   "C:\PATH\TO\python.exe" -m playwright install chromium
   "C:\PATH\TO\python.exe" -m pytest -v --browser chromium --html=report.html --self-contained-html

4. Under Post-build Actions, add "Archive the artifacts".
5. Files to archive: report.html
6. Save and click Build Now.

PYTHON PATH
Find the Python executable using this command in CMD:
   where python

JENKINS SERVICE ACCOUNT NOTE
Jenkins runs jobs using the Windows account configured for its service/agent.
That account must be able to read this project folder and run the chosen Python.
If Jenkins cannot find Python, use the full python.exe path in the commands above,
or configure the Jenkins service to run under an account with the required access.

JENKINS PIPELINE NOTE
The included Jenkinsfile is for a Pipeline job after the project files have been
checked out into the Jenkins workspace (normally from source control). For a first
local test without Git, use the Freestyle custom-folder method above.

TEST DATA
Valid demo credentials: demo / demo123
These are fake local demo credentials, not real application credentials.
