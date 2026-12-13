# README

This is a dockerized version of the Flask framework. 

## Running the project

To run a server with a Flask application for the first time, make sure you have docker installed and type:

`docker-compose up --build`

If you visit http://127.0.0.1:5000 you can see your application running.

Once the images have been built you can start and stop the containers using:

`docker-compose up`

and

`docker-compose stop`

## Testing the project

The Flask application comes with some basic tests written using pytest.
To run the test, you can open a shell inside the container using:

`docker exec -it flask-app bash`

then invoke:
  
  `pytest`

to run the tests and see the their results.
