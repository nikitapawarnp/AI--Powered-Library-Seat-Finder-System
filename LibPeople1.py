import streamlit as st
from ultralytics import YOLO
import cv2
import tempfile
import os
from PIL import Image
import pandas as pd

# Load the YOLOv8 model
model = YOLO("yolov8s.pt")

# Initialize session state to store room data
if "room_data" not in st.session_state:
    st.session_state.room_data = []

st.set_page_config(page_title="Library Seat Finder", layout="wide")
st.title("?? AI-Powered Library Seat Finder")

# Sidebar for adding rooms
st.sidebar.header("? Add New Room")
room_name = st.sidebar.text_input("Room Name")
capacity = st.sidebar.number_input("Room Capacity", min_value=1, value=30)
image_file = st.sidebar.file_uploader("Upload Room Image", type=["jpg", "jpeg", "png"])

# Detect people in image
def detect_people(image_path):
    results = model(image_path)
    person_detections = [box for box in results[0].boxes.cls if int(box) == 0]
    count = len(person_detections)
    return count, results[0]

# Add room on button click
if st.sidebar.button("Add Room"):
    if image_file and room_name:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp:
            temp.write(image_file.read())
            temp_path = temp.name

        count, result = detect_people(temp_path)
        occupancy = min(count, capacity)
        available = max(0, capacity - occupancy)

        st.session_state.room_data.append({
            "Room": room_name,
            "Capacity": capacity,
            "Occupancy": occupancy,
            "Available": available,
            "ImagePath": temp_path
        })

        st.sidebar.success(f"Room '{room_name}' added successfully!")
    else:
        st.sidebar.error("Please provide a room name and image.")

# Main Dashboard
st.subheader("?? Current Room Occupancy Dashboard")

if st.session_state.room_data:
    try:
        df = pd.DataFrame(st.session_state.room_data)
        if not df.empty and all(col in df.columns for col in ["Room", "Capacity", "Occupancy", "Available"]):
            st.dataframe(df[["Room", "Capacity", "Occupancy", "Available"]])

            selected_room = st.selectbox("?? View Room Image with Detections", df["Room"].dropna().tolist())
            room_info = next((r for r in st.session_state.room_data if r.get("Room") == selected_room), None)

            if room_info and room_info.get("ImagePath"):
                st.image(room_info["ImagePath"], caption=f"{selected_room}: {room_info.get('Occupancy', '?')} / {room_info.get('Capacity', '?')} occupied", use_column_width=True)
        else:
            st.warning("Room data is incomplete or missing required columns.")
    except Exception as e:
        st.error(f"Error displaying dashboard: {e}")
else:
    st.info("No rooms added yet. Use the sidebar to add rooms.")
