import cv2
import streamlit as st
import numpy as np
from PIL import Image


st.title("Filters Application")

def blackwhite(img):
    gray_image = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    return gray_image

def pencil_sketch(img, ksize=5):
    blur_image = cv2.GaussianBlur(img,(ksize,ksize), 0,0)
    sketch, _ = cv2.pencilSketch(blur_image)
    return sketch

def HDR(img, sigma_s=15, sigma_r=0.1):
    hd_image = cv2.detailEnhance(img,sigma_s=sigma_s, sigma_r=sigma_r)
    return hd_image

def brightness(img, level):
    bright = cv2.convertScaleAbs(img, level)
    return bright

upload = st.file_uploader("Chosse an Image", type=['png', 'jpg', 'jpeg'])
if upload is not None:
    image = Image.open(upload)
    image = np.array(image)
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    original_image, filter_image = st.columns(2)

    with original_image:
        st.header("Original")
        st.image(image, channels="BGR", use_container_width=True)

    st.header("Filter list")
    options = st.selectbox("chosse a filter", ("None", "BlackWhite", "pencil_sketch", "HDR", "brigth_image"))

    output_flag = 1
    color = "BGR"

    if options == "None":
        output_flag=0
        output=image
    elif options == "BlackWhite":
        output = blackwhite(image)
        color = "GRAY"
    elif options == "pencil_sketch":
        ksize = st.slider("Kernal size", 1,9,4,step=1)
        output = pencil_sketch(image, ksize)
        color = "GRAY"
    elif options == "HDR":
        output = HDR(image)
    elif options == "brigth_image":
        level = st.slider("Level", -50,50,10, step=5)
        output = brightness(image, level)
    with filter_image:
        st.header("Output")
        if color == "BGR":
            output = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        st.image(output, use_container_width=True)