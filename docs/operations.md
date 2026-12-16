Which services do you have, and what is each service for?
There are two services in Docker Compose:
- app: Runs the python app.It allows users to add and view entries through a web browser.
- db: Runs PostgreSQL database,which stores the entries submitted through the application.

Where does the data live, and why does it survive `docker compose down` and `up`?
- The data live in the PostgreSQL database.The database uses a docker volume called postgres_data
- The data survives because it stored in the volume separate from the  database container when we run `docker compose down` the containers are removed but the data in the volume remains.
- When we run `docker compose up -d` the data of previously saved entries are available.
NOTE: `docker compose down -v` deletes the volume and the data.

Where do the passwords come from? Explain the method, not the actual values. 
- Passwords are read from environment variables in a local .env file.
The .env file is exluded from Git and the actual credentials are not commited into the image. .env.example shows the variable
names without real values. Each person creates their own .env.