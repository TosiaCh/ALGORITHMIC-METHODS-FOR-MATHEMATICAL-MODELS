#!/bin/bash
shopt -s nullglob

for file in instance_N*.dat; do

    name="${file%.dat}"

    echo "Solving $file..."

    rm -f output.sol "$name.sol"
    
    if oplrun ilp.mod "$file" > "$name.log" 2>&1; then
        if [ -f output.sol ]; then
            mv output.sol "$name.sol"

            grep "OBJECTIVE:" "$name.log"
            grep "Total (root+branch&cut)" "$name.log"
        else
            echo "No solution generated"
        fi
    else
        echo "CPLEX failed. Check $name.log"
    fi

    echo "--------------------------------"

done