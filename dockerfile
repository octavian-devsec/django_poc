# set base image
FROM ubuntu:20.04

# specify maintainer
MAINTAINER Deck451

# update system
RUN apt update

# install python3-pip
RUN apt install -y python3-pip

# copy application onto the image
COPY . /music_library

# change directory into /src
WORKDIR /music_library

# install required packages for app
RUN pip3 install -r requirements

# entrypoint
ENTRYPOINT ["python3", "manage.py", "runserver", "0.0.0.0:9090"]
