import streamlit as st
from streamlit_extras.let_it_rain import rain

# 1. Set Page Title
st.set_page_config(page_title="Happy Birthday Mahek!", page_icon="👑")

# 2. Moving Emojis (The "Rain" effect)
def run_animation():
    rain(
        emoji="🌸",
        font_size=54,
        falling_speed=5,
        animation_length="infinite",
    )

run_animation()

# 3. Main Content
st.title("🎂 Happy Birthday, Mahek!")

# Display Rapunzel Image
# If your image file name is different, change 'rapunzel.jpg' below
try:
    st.image("Rapunzel edition.jpg", caption="Live your dream!", use_container_width=True)
except:
    st.warning("Make sure your Rapunzel image is in the same folder as this script!")

# 4. Personal Message
st.balloons() # This triggers a one-time balloon pop on load
st.header("Hope your day is as magical as a tower escape!")
st.write("Best wishes on your special day.")

# Adding a cute button
if st.button("Click for a Surprise"):
    st.snow()
    st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3") # Placeholder music
    st.success("You are the best, Mahek!")
