#!/bin/bash

echo "--- Creating models directory ---"
mkdir -p models

echo "--- Downloading Mistral 7B model (approx. 4.4GB) ---"
wget -O models/mistral-7b-instruct-v0.2.Q4_K_M.gguf https://huggingface.co/TheBloke/Mistral-7B-Instruct-v0.2-GGUF/resolve/main/mistral-7b-instruct-v0.2.Q4_K_M.gguf

echo "--- Setup complete! ---"