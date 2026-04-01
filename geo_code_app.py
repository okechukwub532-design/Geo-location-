import streamlit as st 
import requests 
import pandas as pd 

# Configuratioin 
API_KEY = "pk.e6be2c70e160458d83a0ac054145335b"
BASE_URL = "https://us1.locationiq.com/v1/search.php"

st.set_page_config(page_title="Geo Locator pro", layout="centered")

# UI Element 
st.title("simple Geocoding Map")
st.subheader("cover address to coordinates")

# Input the Address 
address_input = st.text_input("enter a location(e.g., ESUT, Enugu):",
                              placeholder="Type address here ...")

if st.button("Geocode & Map"):
    if address_input:
        params = {
            'key': API_KEY,
        'q': address_input,
        'format': 'json',
        'limit': 1 
        }

        with st.spinner("Fetching  coordinates..."):
            response = requests.get(BASE_URL, params=params)

            if response.status_code ==200:
                data = response.json()[0]
                lat = float(data['lat'])
                lon = float(data['lon'])
                full_address = data['display_name']


                # 1 Display metrics 
                col1, col2 = st.columns(2)
                col1.metric("Latitude", lat)
                col2.metric("longitude", lon)

                st.success(f"**found:** {full_address}")

                # Prepare data for map 
                # Streamlit needs a dataframe with 'lat' and 'lon' columns
                map_data = pd.DataFrame({'lat': [lat], 'lon': [lon]})

                # Render Map 
                st.map(map_data, zoom=14)

            elif response.status_code == 404:
                st.error("Address not found. try adding a city or country.")
            else:
                st.error(f"error: {response.status_code}.check your API KEY.")
    else:
        st.warning("please enter an address first.")

# Footer 
st.divider()
st.caption("powered by LocationIQ & Streamlit")




































































