The tiers of your stack 
- There are two tiers,which are;
- Application tier:It run the python app and receive requests from the user and handles the application logic.
- Database tier:Has the PostgresSQL database for storing and retrieving the entries.

who talks to whom
- The broswer send requests to the application and displays the website.
- The application sends the information to the database to save or retrieve entries.

The architecture drawing 
      User's Browser
            |
            | HTTP(web)
            v
     FastAPI Application
            |
            | Database connection
            v
    PostgreSQL Database
            |
            v
     postgres_data
     (Named Volume)

![Hand-drawn architecture][def]

[def]: architecture.jpg.jpeg