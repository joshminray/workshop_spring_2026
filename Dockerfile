# Dockerfile
# Official Python runtime should be used as the parent image
FROM python:3.10-slim

#Set your working directory
WORKDIR usr/src/app

#Copy dependency file and install
COPY requirements.txt ./

#Install NumPy and PyYAML
RUN pip3 install --no-cache-dir -r requirements.txt

#Copy the rest of the app code and config
COPY . .

#Command to run the app
CMD ["python", "dataaverager.py"]
