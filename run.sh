#!/bin/bash

echo "Building flask and mysql image for two tier application...🛠️✨🚀"

sleep 2

docker image build -t two-tier-app:v.1 .

echo "Image Build Successfully...🎯✅📷"

sleep 1

echo "Building container and deploying it...🐋⚡⚛️"

sleep 2

docker run -d -p 5000:5000 two-tier-app:v.1
