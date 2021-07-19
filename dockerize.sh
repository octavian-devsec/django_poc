#!/usr/bin/bash
docker build -t musicrate:latest .

if [ $? -ne 0 ]
then
    echo "Error building image. You may need to remove temporary containers created during image building"
    exit 1
else
    echo "Image successfully built."
fi

docker run -idt -p 9090:9090 --name musicrate_container musicrate

if [ $? -ne 0 ]
then
    echo "Error running container"
    exit 1
fi
echo "Container is now running. Use docker ps -a to verify its status"
exit 0
