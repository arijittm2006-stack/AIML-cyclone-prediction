import streamlit as st
import pandas as pd
import random
import time
import hashlib

# 1. Page Configuration
st.title('AI/ML Tropical Cyclone Identification & Tracking System')
st.write("This is the prototype of the Smart India Hackathon Backend.")

# 2. Data Ingestion
st.markdown("<center>Satellite Data Ingestion</center>", unsafe_allow_html=True)
satellite_source = st.sidebar.selectbox("Select Data Source", ["INSAT-3D", "INSAT-3DR", "NOAA-HURSAT"])
uploaded_file = st.file_uploader('Upload Satellite Imagery (NetCDF/PNG format)', type=['png', 'jpg', 'nc'], 
                                   key='uploaded_file', help='Choose a satellite image (NetCDF/PNG format), e.g., from OCLP or NOAA-21 satellites.')

# 3. Main Dashboard Trigger
if uploaded_file is not None:
    st.sidebar.success(f"File '{uploaded_file.name}' loaded successfully!")

    if st.button("🚀 Run AI Identification & Prediction Engine") or st.session_state.get("analyzed", False):
        st.session_state["analyzed"] = True
        
        # Simulate data processing
        with st.spinner("Processing..."):
            time.sleep(2.5)  # Simulating CNN feature extraction
            
            # Hashing the file name for consistent predictions
            file_hash = int(hashlib.md5(uploaded_file.name.encode()).hexdigest(), 16)
            random.seed(file_hash)
            
            # Intensity classes
            intensities = ["Depression", "Deep Depression", "Cyclonic Storm", "Severe Cyclonic Storm", "Very Severe Cyclonic Storm", "Super Cyclonic Storm"]
            chosen_idx = random.randint(2, 5)
            intensity_class = intensities[chosen_idx]
            
            wind_speed = random.randint(85, 220)
            central_pressure = random.randint(920, 990)
            
            # Dynamic Warning Levels
            if wind_speed > 130:
                warning_level = "RED ALERT: Imminent Landfall Danger"
                warn_type = "error"
            elif wind_speed > 90:
                warning_level = "ORANGE ALERT: High preparedness required."
                warn_type = "warning"
            else:
                warning_level = "YELLOW ALERT: A Coastal Watch is in effect."
                warn_type = "info"
                
            # Layout Split
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("### Feature Extraction Matrix for AI")
                st.metric(label='Predicted Max Wind Speed', value=f'{wind_speed} km/h')
                st.metric(label="Estimated Central Pressure", value=f'{central_pressure} hPa')
                
                if warn_type == "error":
                    st.error(warning_level)
                elif warn_type == "warning":
                    st.warning(warning_level)
                else:
                    st.info(warning_level)
                    
            with col2:
                st.write('### 🗺️ AI Predicted Trajectory (Next 24 Hours)')
                
                # Generating mock trajectory data
                base_lat = random.uniform(12.0, 16.0)
                base_lon = random.uniform(82.0, 85.0)
                
                mock_track = pd.DataFrame({
                    'lat': [base_lat, base_lat + 0.8, base_lat + 1.7, base_lat + 2.6],
                    'lon': [base_lon, base_lon + 0.6, base_lon + 1.3, base_lon + 2.0]
                })
                st.map(mock_track)
else:
    st.session_state["analyzed"] = False
    st.sidebar.info("Please upload a satellite imagery file to simulate the AI response on the backend.")