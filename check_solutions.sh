#!/bin/bash

for file in new_instances/*.dat; do

    name=$(basename "$file" .dat)

    solution="Logs & Solutions/$name.sol"

    echo "Checking $name..."

    if [ -f "$solution" ]; then

        if python3 checker.py "$file" "$solution"; then
            echo "PASS"
        else
            echo "FAIL"
        fi

    else
        echo "No corresponding solution found"
    fi

    echo "--------------------------------"

done