#!/bin/bash

# Run main.py and capture the output
echo "Running main.py..."
python_output=$(python main.py)

# Check if python execution was successful
if [ $? -ne 0 ]; then
    echo "Error: Failed to run main.py"
    exit 1
fi

echo "Python script executed successfully"

# Create the new JavaScript file
output_file="main_with_data.js"

echo "Creating ${output_file}..."

# Write the const dataList with the Python output
cat > "$output_file" << EOF
const dataList = $python_output;

EOF

# Append the content of main.js
cat main.js >> "$output_file"

echo "Successfully created ${output_file}"
echo "The file contains:"
echo "1. const dataList with data from main.py"
echo "2. All functions from main.js"
