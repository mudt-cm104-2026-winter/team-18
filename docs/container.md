Docker Questions

1.Why does the app run in a container at all?
The application runs inside a Docker container to provide an isolated and consistent environment. The container includes the software and dependencies needed to run the application.
This means the app can run in a similar way on different computers without depending too much on each computer's individual setup

2.Which base image, and why that one?
The base image used for this application is python:3.12-slim. I chose this image because the application is built using Python and 
therefore needs a Python environment to run

3.What does each step in your Dockerfile achieve?
The first instruction, FROM, selects the Python 3.12 slim image as the starting environment. WORKDIR sets the working directory 
inside the container to /srv. COPY requirements.txt . copies the requirements file into that directory, and RUN pip install 
--no-cache-dir -r requirements.txt installs all the Python packages needed by the application. The next COPY instruction transfers 
the app folder into the container. EXPOSE 8000 documents the port used by the application. Finally, CMD starts the application 
using uvicorn
