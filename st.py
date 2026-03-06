import streamlit as st
import numpy as np
from PIL import Image

from cli.glitch import ALL_TECHNIQUES, create_glitch_art

st.title('py671')
st.write('Glitch art your image')

image = st.file_uploader('Upload an image')

number = st.slider('Select a number of glitches', min_value=1, max_value=100, step=1, value=5)
techniques = st.multiselect('Select techniques', options=ALL_TECHNIQUES, default=ALL_TECHNIQUES)

glitch = st.button('Glitch an image')


def array_from_image(image):
    return np.array(Image.open(image))


def image_from_array(array):
    return Image.fromarray(array)


if glitch and image is not None:
    st.image(image_from_array(create_glitch_art(array_from_image(image), number, techniques)))
