#!/bin/bash
docker-compose up --build --exit-code-from tester
docker-compose down
