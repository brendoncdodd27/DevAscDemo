#!/bin/bash

PORTS=80:80
NGINX_CACHE_DIR=$(pwd)/nginx-cache
NGINX_CACHE_INTERNAL_DIR=/var/cache/nginx
PID_DIR=$(pwd)/nginx-pid
PID_INTERNAL_DIR=/var/run
IMAGE=nginx

docker run -d -p $PORTS -v $NGINX_CACHE_DIR:$NGINX_CACHE_INTERNAL_DIR -v $PID_DIR:$PID_INTERNAL_DIR $IMAGE
