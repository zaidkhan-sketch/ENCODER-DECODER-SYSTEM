SECRET MESSAGE ENCODER & DECODER
=================================

PROJECT DESCRIPTION
-------------------
This is a Python Streamlit application that encodes and decodes text
messages using a Caesar cipher with a shift value of 3.

The application includes password verification, a maximum of three
password attempts per session, message encoding, message decoding,
and an option to download the processed message.

FEATURES
--------
1. Password verification.
2. Three password attempts.
3. Encode messages.
4. Decode encoded messages.
5. Keeps uppercase and lowercase letters.
6. Preserves spaces, numbers, and special characters.
7. Download the output as a text file.
8. Streamlit web interface.

PROJECT FILES
-------------
app.py                         Main Streamlit application
encoder_decoder.py             Original command-line version
requirements.txt               Required Python package
README.txt                     Project documentation
.gitignore                     Files excluded from Git
.streamlit/secrets.toml.example Example password configuration

DEFAULT DEMO PASSWORD
---------------------
For local testing only, the default password is:

zaid123

IMPORTANT SECURITY NOTE
-----------------------
The default password is included only for easy local testing.
Before deploying publicly, set a strong APP_PASSWORD in Streamlit
Community Cloud under your app's Settings > Secrets.

Example secret:

APP_PASSWORD = "your-strong-password"

Do not upload your real secrets.toml file or password to GitHub.
This Caesar cipher is for learning purposes and is NOT secure
encryption for protecting confidential information.

RUN LOCALLY
-----------
1. Install Python.
2. Open a terminal in the project folder.
3. Install dependencies:

   pip install -r requirements.txt

4. Start the application:

   streamlit run app.py

5. Open the local URL shown in the terminal, usually:
   http://localhost:8501

UPLOAD TO GITHUB
----------------
1. Create a new repository on GitHub.
2. Give it a name such as:
   secret-message-encoder-decoder
3. Upload the project files and folders.
4. Make sure app.py is in the repository's root folder.
5. Do not upload your real secrets.toml file.

DEPLOY ON STREAMLIT COMMUNITY CLOUD
-----------------------------------
1. Visit https://share.streamlit.io/
2. Sign in using your GitHub account.
3. Click "Create app".
4. Select your GitHub repository.
5. Select the branch, usually main.
6. Set the main file path to:

   app.py

7. Open Advanced settings / Secrets and add:

   APP_PASSWORD = "your-strong-password"

8. Deploy the application.

After deployment, Streamlit will provide a public app URL.

HOW THE CIPHER WORKS
-------------------
The application shifts each English letter by 3 positions.

Example:
ABC becomes DEF
XYZ becomes ABC

Decoding shifts each letter backwards by 3 positions.

TECHNOLOGIES
------------
Python
Streamlit

AUTHOR
------
Add your name here.

LICENSE
-------
You may use and modify this project for educational purposes.
