# Use an official Python runtime as a parent image
From python:3.13.13

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install any needed packages in the requirements .txt
RUN pip install --no-cache-dir -r requirements.txt

# Make port 5000 availiable to world outside this container
EXPOSE 5000

# Define enviorment variable
ENV FLASK_APP=app.py

# Run app.py when the container launches
CMD ["flask", "run", "--host=0.0.0.0"]
