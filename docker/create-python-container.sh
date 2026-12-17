#!/bin/bash

WORKING_DIR=$(pwd)/../
INTERNAL_DIR=/app
IMAGE=python:3.12-alpine
START_COMMAND=sh

docker run -di -v $WORKING_DIR:$INTERNAL_DIR -t $IMAGE $START_COMMAND
