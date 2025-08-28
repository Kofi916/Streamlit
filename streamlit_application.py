from pathlib import Path
import json
import streamlit as st
from streamlit_lottie import st_lottie
from streamlit_extras.let_it_rain import rain

# Directories and the file paths

THIS_DIR = Path(__file__).parent
CSS_FILE = THIS_DIR / "styles" / "styles.css"
ASSETS = THIS_DIR / "assets" 
LOTTIE_ANIMATION = ASSETS / "car_animation.json"

#function to display lottie animation
def load_lottie_animation(file_path):
    with open(file_path, "r") as f:
        return json.load(f)
    

#Apply effect
def run_show_animation():
    rain(emoji="❄", font_size=18, falling_speed=4, animation_length="infinite")



#function to get the name 
def getting_person_name():
    query_paramas = st.experimental_get_query_params()
    return query_paramas.get("name",["Mate"])[0]

#pg conf
st.set_page_config(page_title= "Happy Journey", page_icon="😍")

#running the snowfall animation
run_show_animation()


#applying css files
with open (CSS_FILE) as f:
    st.markdown(f"<styles>{f.read()}</styles>", unsafe_allow_html=True)


#Personalise name
PERSON_NAME = getting_person_name()
st.header(f"Happy Journey, {PERSON_NAME}!  🚙",anchor= False)

#display the animation
lottie_animation = load_lottie_animation(LOTTIE_ANIMATION)
st_lottie(lottie_animation, key ="lottie-holiday", height=320)


#Personal message 
st.markdown(f"Dear{PERSON_NAME}, I wish you and your family a great trip")