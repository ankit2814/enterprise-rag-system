#!/bin/bash

echo "--- (1/2) UPDATING VECTOR DATABASE ---"
# This script will find any new documents in the /data folder,
# chunk them, and add them to ChromaDB.
python src/create_vector_db.py

echo "--- (2/2) LAUNCHING THE APPLICATION ---"
# Now that the database is up-to-date, launch the web app.
streamlit run app.py