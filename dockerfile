FROM python:3.13

#instal SSH Client
RUN apt-get update && apt-get install -y openssh-client


#set up environment variables
ENV PYTHONUNBUFERED 1

#Set the working directory
WORKDIR /app

#copy requirements.txt file
COPY requirements.txt /app/requirements.txt

#isntall requirements
RUN pip install -r requirements.txt

#copy the app to the directory
COPY . /app

# Start SSH tunel
CMD python manage.py runserver 0.0.0.0:8000