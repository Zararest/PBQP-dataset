#!/bin/bash

# Simple version - copy files maintaining directory structure

if [ $# -ne 2 ]; then
    echo "Usage: $0 <source_dir> <dest_dir>"
    exit 1
fi

SOURCE_DIR="$1"
DEST_DIR="$2"

if [ ! -d "$SOURCE_DIR" ]; then
    echo "Error: Source directory '$SOURCE_DIR' not found!"
    exit 1
fi

mkdir -p "$DEST_DIR"

echo "Copying .pbqpgraph and .solution files from $SOURCE_DIR to $DEST_DIR"

cd "$SOURCE_DIR"

# Copy .pbqpgraph files
find . -name "*.pbqpgraph" -type f -exec cp --parents {} "$DEST_DIR" \;

# Copy .solution files  
find . -name "*.solution" -type f -exec cp --parents {} "$DEST_DIR" \;

echo "Copy completed!"