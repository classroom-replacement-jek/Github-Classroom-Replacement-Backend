# How to Host on Docker

_*Note that there is existing documentation on https://www.docker.com/blog/how-to-dockerize-django-app/, but this will summarize that information._
<br>

## Installations
You need to install the following to work on the project (installation commands can be found on various documentation sites):

1) Docker Desktop + Docker Compose: tools to work with your containerized database. Docker Compose is a tool within Docker Desktop, so you only need to install the former.
2) Every installation you need to run the project from `README.md`.

__Additionally, create a Docker Hub account. I suggest signing up/logging in with Github. These are used to store/access Docker images.__

# Dockerization

1) __Initializing a Dockerfile__ 
<br>
For future projects, you will have to make a Dockerfile in order to run the project on Docker. For this case, I have already created a Dockerfile. The break down of what that file does is in comments of the file.

2) __Building/Containerizing__
<br>
Build the Django Docker container with the following.

```terminal
docker build -t django-docker .
```

See your image with:
```terminal
docker image list
```

This is meant for containerizing the application, but production requires some improvements which we will get into.

3) __Initializing a Docker Compose File__
Docker Compose files are used to manage multi-container applications. Multiple containers are good for modularization and redundancy (so small bugs don't crash the app). In this case, I have made the Docker Compose file. 

4) __Environment Variables__
By the time I am gone, everyone would have at least a basic knowledge of Django, so this section is only partially necessary. Make a new file, `.env` on the project root directory (at the same level as manage.py), and place the real environment variables inside of it. I already have a `.env.example` file with placeholder data, so simply replace the variables I marked as with `(replace this)` with the real variables.

Remember, above all:
### PLEASE DO NOT COMMIT ENVIRONMENT VARIABLES
If you do, the security of the entire project rolls off the hill.

5) __Getting it Running/Commands__
Now, everything is in place to make it start running. Here are some commands you need:

_Build/rebuild the Docker images_
```
docker compose up --build
```

_Starts the containers of existing images (does not automatically rebuild)_
```
docker compose up 
```

_Stops/removes containers_
```
docker compose down
```

_Test/access the application_
```	
docker compose run django-web python manage.py migrate
```
* optional flag of "--remove-orphans" if you get that warn