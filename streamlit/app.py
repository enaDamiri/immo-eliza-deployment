import streamlit as st
import pandas as pd
import requests
import json
import pgeocode
from streamlit_toggle import st_toggle_switch



st.title("🏡 Immo Eliza Price Prediction")
st.write("Fill in property details and get a predicted price.")

# CATEGORY - AREA RANGES

category_ranges = {
    "Compact": (12, 59),
    "Standard": (60, 110),
    "Spacious": (111, 210),
    "Premium": (211, 450),
    "Luxury": (451, 5000)
}


# CATEGORY → ROOM RANGES
room_ranges = {
    "Compact": (0, 2),
    "Standard": (1, 5),
    "Spacious": (2, 8),
    "Premium": (3, 12),
    "Luxury": (4, 20)
}
# --------------------Initialize can_submit flag-------------------------------------------
can_submit = True
#-------------- postal code -----------------------------------------------------------------#

st.write("### Postal Code Information")
# Initialize pgeocode for Belgium
nomi = pgeocode.Nominatim('BE')
postal_input = st.text_input("Postal Code (e.g., 1000)")
postal_code = None

if postal_input:
    info = nomi.query_postal_code(postal_input)

    if pd.isna(info.place_name):
        st.error(" Invalid or unknown Belgian postal code.")
        can_submit = False
    else:
        postal_code = int(postal_input)
        st.success(" Valid postal code!")
        st.write("**City:**", info.place_name)
        st.write("**Province:**", info.state_name)
else:
    st.error("Please enter a postal code.")
    can_submit = False

# ---------------PROPERTY TYPE----------------------------------------------------

type_property = st.selectbox(
    "Type of Property",
    ["house", "apartment"]
)
#----------- CATEGORY SELECTOR (drives area + rooms)-----------------------

selected_category = st.selectbox(
    "Property Size Category",
    list(category_ranges.keys())
)
# ---------- Subtype of Property -------------------------------------------------
subtype_property = st.selectbox(
    "Subtype of Property",
    [
        "Villa", "House", "Flat", "Apartment", "MasterHouse", "Cottage",
        "MixedBuilding", "FlatStudio", "Bungalow", "Duplex", "Triplex",
        "Penthouse", "GroundFloor", "Chalet", "Loft", "Mansion"
    ]
)
#---------------- state of building --------------------------------
state_building = st.selectbox(
    "State of Building",
    ["renovate", "excellent","new", "good",'normal', "not renovated",'to be renovated', "to restore"]
)
# ---------------LIVING AREA (dynamic min/max)-----------------------#
min_area, max_area = category_ranges[selected_category]
living_area = st.number_input(
    "Living Area (m²)",
    min_value=min_area,
    max_value=max_area,
    value=min_area
)
# ---------------number of rooms (dynamic min/max)-----------------------#

min_rooms, max_rooms = room_ranges[selected_category]
rooms = st.number_input(
    "Number of Rooms",
    min_value=min_rooms,
    max_value=max_rooms,
    value=min_rooms
)
# -----------number of facades LIST [1,2,3,4]-----------------------------#
facades = st.selectbox(
    "Number of Facades",
    options=[1, 2, 3, 4],
    index=1  # default selected = 2
)

# ================================@@@@@@@@@@=================================

# ------------------------- Garden -----------------------------------------#
garden = st.radio("Does it have a garden?", ("Yes", "No"))
garden_value = 1 if garden == "Yes" else 0

garden_surface = st.number_input(
    "Garden Surface (m²)",
    min_value=0,
    max_value=1000,
    value=0
)
# Show warning if user said "Yes" but surface is 0
if garden_value == 1 and garden_surface == 0:
    st.warning("You selected that there is a garden. Please enter the garden surface!")
    can_submit = False

# --------------------------------Terrace -------------------------------------------#
terrace = st.radio("Does it have a terrace?", ("Yes", "No"))
terrace_value = 1 if terrace == "Yes" else 0

terrace_surface = st.number_input(
    "Terrace Surface (m²)",
    min_value=0,
    max_value=500,
    value=0
)
# Show warning if user said "Yes" but surface is 0
if terrace_value == 1 and terrace_surface == 0:
    st.warning("You selected that there is a terrace. Please enter the terrace surface!")
    can_submit = False
# ---------------------------Other toggles converted to 0/1 ----------------------------------#
equipped_kitchen = 1 if st_toggle_switch("Equipped Kitchen?", default_value=False) else 0
furnished = 1 if st_toggle_switch("Furnished?", default_value=False) else 0
open_fire = 1 if st_toggle_switch("Open Fire?", default_value=False) else 0
swimming_pool = 1 if st_toggle_switch("Swimming Pool?", default_value=False) else 0
# -------------------------------- -------------------------------------------#



input_data = {
    "Postal_code": postal_code,
    "Locality_name": info.place_name, 
    "Type_of_property": type_property,
    "Subtype_of_property": subtype_property,
    "State_of_building": state_building,
    "Property_Category": selected_category,
    "Living_area": living_area,
    "Number_of_rooms": rooms,
    "Garden": garden_value,
    "Garden_Surface": garden_surface,
    "Terrace": terrace_value,
    "Terrace_Surface": terrace_surface,
    "Number_of_facades": facades,
    "Equipped_kitchen": equipped_kitchen,
    "Furnished": furnished,
    "Open_fire": open_fire,
    "Swimming_pool": swimming_pool   
}

st.write("### Input sent to API:")
st.json(input_data)

# API REQUEST

if st.button("Predict Price") and can_submit:
    try:
        # MOCK response
        result = {"prediction": 350000}  #  example prediction
        st.success(f" Predicted Price: €{result['prediction']:,.2f}")
    except Exception as e:
        st.error("Connection to API failed.")
        st.write(e)