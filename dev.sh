#!/bin/bash

# Start the application in the background
mvn spring-boot:run -Dspring-boot.run.jvmArguments="-Dspring.devtools.restart.enabled=true" &

# Function to handle termination
cleanup() {
    echo "Terminating..."
    kill $(jobs -p)
    exit 0
}

trap cleanup SIGINT SIGTERM

# Watch for changes in src directory and trigger mvn compile
while true; do
    inotifywait -r -e modify,create,delete,move ./src
    echo "Change detected, recompiling..."
    mvn compile
done
