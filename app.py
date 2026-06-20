import streamlit as st
import cv2
import tempfile
import smtplib
import sqlite3
import hashlib
import numpy as np
import os
from email.message import EmailMessage
from ultralytics import YOLO

# --- CONFIGURATION (loaded from environment / .env file) ---
# Create a .env file from .env.example and fill in your credentials.
# Never hardcode credentials here.
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv is optional; environment vars can be set directly

SENDER_EMAIL    = os.environ.get("SENDER_EMAIL", "")
SENDER_PASSWORD = os.environ.get("SENDER_PASSWORD", "")
ROAD_DEPT_EMAIL = os.environ.get("ROAD_DEPT_EMAIL", "")

# --- DATABASE MANAGEMENT FUNCTIONS ---
def make_hashes(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def check_hashes(password, hashed_text):
    return make_hashes(password) == hashed_text

def create_usertable():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS userstable(username TEXT, password TEXT)')
    conn.commit()
    conn.close()

def add_userdata(username, password):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('INSERT INTO userstable(username,password) VALUES (?,?)', (username, password))
    conn.commit()
    conn.close()

def login_user(username, password):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('SELECT * FROM userstable WHERE username =? AND password = ?', (username, password))
    data = c.fetchall()
    conn.close()
    return data

# --- POTHOLE APP LOGIC ---
def pothole_detection_interface():
    st.markdown(f"### Welcome back, {st.session_state['username']}!")
    st.markdown("---")

    try:
        model = YOLO("best.pt")
    except Exception as e:
        st.error(f"Could not load model. Error: {e}")
        return

    # --- EMAIL REPORT FUNCTION ---
    def send_email_report(file_path, location):
        if not SENDER_EMAIL or not SENDER_PASSWORD or not ROAD_DEPT_EMAIL:
            st.error("Email credentials not configured. Please set up your .env file.")
            return False

        msg = EmailMessage()
        msg['Subject'] = f"🚨 URGENT: Critical Road Defect Detected at {location}"
        msg['From'] = SENDER_EMAIL
        msg['To'] = ROAD_DEPT_EMAIL

        maps_link = f"https://www.google.com/maps/search/?api=1&query={location}"

        email_body = f"""
        Dear Road Maintenance Department,

        Our automated InfraVision AI system has detected a critical pothole requiring immediate attention.

        📍 Location Coordinates: {location}
        🗺️ Google Maps Link: {maps_link}
        ⏰ Detection Status: Verified by AI

        Please find the attached photographic evidence with bounding box coordinates for your review and necessary action.

        Regards,
        InfraVision AI Automated Reporting System
        """
        msg.set_content(email_body)

        with open(file_path, 'rb') as f:
            file_data = f.read()
            msg.add_attachment(file_data, maintype='image', subtype='jpeg', filename="pothole_evidence.jpg")

        try:
            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(SENDER_EMAIL, SENDER_PASSWORD)
                smtp.send_message(msg)
            return True
        except Exception as e:
            st.error(f"Email Error: {e}")
            return False

    # --- MAIN INTERFACE ---
    st.subheader("🚧 Report a Road Defect")

    input_type = st.radio("Select Input Mode:", ("Live Camera / Video", "Image"))

    if input_type == "Image":
        uploaded_file = st.file_uploader("Take Photo or Upload", type=['jpg', 'png', 'jpeg'])
        if uploaded_file:
            file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
            img = cv2.imdecode(file_bytes, 1)

            if st.button("Analyze Image"):
                results = model.predict(img, conf=0.5)
                res_plotted = results[0].plot()
                st.image(res_plotted, channels="BGR", caption="Processed Output")

                if len(results[0].boxes) > 0:
                    cv2.imwrite("evidence.jpg", res_plotted)
                    st.warning("Sending Official Report to Road Department...")

                    if send_email_report("evidence.jpg", "17.3913, 78.3206"):
                        st.success("✅ Critical Pothole Reported Successfully!")

    elif input_type == "Live Camera / Video":
        uploaded_video = st.file_uploader("Record or Upload Video", type=['mp4', 'mov'])

        if uploaded_video:
            tfile = tempfile.NamedTemporaryFile(delete=False)
            tfile.write(uploaded_video.read())
            video_path = tfile.name

            st.info("📍 Location Detected: 17.3913, 78.3206")

            if st.button("Analyze Video"):
                cap = cv2.VideoCapture(video_path)

                st_frame = st.empty()
                critical_found = False
                evidence_saved = False

                while cap.isOpened():
                    ret, frame = cap.read()
                    if not ret:
                        break

                    results = model.predict(frame, conf=0.5, verbose=False)
                    annotated_frame = results[0].plot()

                    st_frame.image(annotated_frame, channels="BGR")

                    if not critical_found and len(results[0].boxes) > 0:
                        for box in results[0].boxes.xywh:
                            w, h = box[2], box[3]
                            # Mark as critical if pothole covers >5% of the frame
                            if (w * h) / (frame.shape[0] * frame.shape[1]) > 0.05:
                                critical_found = True
                                cv2.imwrite("video_frame_evidence.jpg", annotated_frame)
                                evidence_saved = True

                cap.release()

                if evidence_saved:
                    st.warning("Critical Defect Found! Sending Evidence Frame to Road Dept...")
                    if send_email_report("video_frame_evidence.jpg", "17.3913, 78.3206"):
                        st.success("✅ Video Analyzed & Complaint Filed Successfully!")
                else:
                    st.success("Analysis Complete. No critical defects found.")

    if st.sidebar.button("Logout"):
        st.session_state['logged_in'] = False
        st.rerun()

# --- MAIN AUTHENTICATION FLOW ---
def main():
    st.title("Infra Vision AI 🚧")
    create_usertable()

    if 'logged_in' not in st.session_state:
        st.session_state['logged_in'] = False

    if st.session_state['logged_in']:
        pothole_detection_interface()
    else:
        menu = ["Login", "SignUp"]
        choice = st.sidebar.selectbox("Menu", menu)

        if choice == "Login":
            st.subheader("Login Section")
            username = st.text_input("User Name")
            password = st.text_input("Password", type='password')
            if st.button("Login"):
                hashed_pswd = make_hashes(password)
                result = login_user(username, hashed_pswd)
                if result:
                    st.session_state['logged_in'] = True
                    st.session_state['username'] = username
                    st.success(f"Logged In as {username}")
                    st.rerun()
                else:
                    st.warning("Incorrect Username/Password")

        elif choice == "SignUp":
            st.subheader("Create New Account")
            new_user = st.text_input("Username")
            new_password = st.text_input("Password", type='password')
            if st.button("SignUp"):
                create_usertable()
                add_userdata(new_user, make_hashes(new_password))
                st.success("Account Created! Go to Login Menu.")

if __name__ == '__main__':
    main()