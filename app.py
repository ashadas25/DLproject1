import streamlit as st
import cv2
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Digital Image Processing Simulator",
    page_icon="🖼️",
    layout="wide"
)

# Application title
st.title("Digital Image Processing Simulator")

st.write("Upload an image to explore Digital Image Processing.")

# Image Upload
st.header("Step 1: Upload Image")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    # Read the uploaded image
    image = Image.open(uploaded_file)

    # Convert image into RGB format
    rgb_image = image.convert("RGB")

    # Display original RGB image
    st.subheader("Original RGB Image")
    st.image(rgb_image, caption="Original RGB Image")
        # Convert RGB image to grayscale
    grayscale_image = cv2.cvtColor(
        np.array(rgb_image),
        cv2.COLOR_RGB2GRAY
    )

    # Display grayscale image
    st.subheader("Grayscale Image")
    st.image(grayscale_image, caption="Grayscale Image", channels="GRAY")

        # Display image information
    st.subheader("Image Information")

    width, height = rgb_image.size
    channels = len(rgb_image.getbands())

    st.write("Width:", width, "pixels")
    st.write("Height:", height, "pixels")
    st.write("Color Channels:", channels)

    # Display pixel values
    st.subheader("Pixel Values")

    pixel_x = st.number_input(
        "Enter X coordinate",
        min_value=0,
        max_value=width - 1,
        value=0
    )

    pixel_y = st.number_input(
        "Enter Y coordinate",
        min_value=0,
        max_value=height - 1,
        value=0
    )

    pixel_value = rgb_image.getpixel((pixel_x, pixel_y))

    st.write("RGB Pixel Value:", pixel_value)

        # Module 2: Bits and Bytes Analyzer
    st.header("Module 2: Bits and Bytes Analyzer")

    # Get image dimensions
    width, height = rgb_image.size

    # Calculate total number of pixels
    total_pixels = width * height

    st.write("Red Channel:", pixel_value[0])
    st.write("Green Channel:", pixel_value[1])
    st.write("Blue Channel:", pixel_value[2])

    # Display image dimensions
    st.subheader("Image Dimensions")

    st.write("Width:", width, "pixels")
    st.write("Height:", height, "pixels")

    # Display total pixels
    st.subheader("Total Pixels")

    st.write("Total Number of Pixels:", total_pixels) 
        # Calculate bits per pixel
    bits_per_pixel = channels * 8

    st.subheader("Bits Per Pixel")
    st.write("Bits Per Pixel:", bits_per_pixel)     

        # Calculate image memory size
    memory_bytes = total_pixels * bits_per_pixel // 8
    memory_kb = memory_bytes / 1024

    st.subheader("Image Memory Size")
    st.write("Memory Size:", memory_bytes, "Bytes")
    st.write("Memory Size:", round(memory_kb, 2), "KB")   

        # Module 3: Image Sampling
    st.header("Module 3: Image Sampling")

    sampling_factor = st.selectbox(
        "Choose Sampling Factor",
        [2, 4, 8]
    )

        # Perform image sampling
    sampled_image = rgb_image.resize(
        (width // sampling_factor, height // sampling_factor)
    )

    # Display sampled image
    st.subheader("Sampled Image")
    st.image(sampled_image, caption="Sampled Image")

    # Display sampled image dimensions
    sampled_width, sampled_height = sampled_image.size

    st.write("Sampled Width:", sampled_width, "pixels")
    st.write("Sampled Height:", sampled_height, "pixels")
    st.write(
        "Sampled Total Pixels:",
        sampled_width * sampled_height
    )    

        # Compare original and sampled images
    st.subheader("Original vs Sampled Image Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.image(rgb_image, caption="Original Image")

    with col2:
        st.image(sampled_image, caption=f"Sampled Image (Factor {sampling_factor})")  

        # Module 4: Image Quantization
    st.header("Module 4: Image Quantization")

    quantization_levels = st.selectbox(
        "Choose Number of Intensity Levels",
        [2, 4, 8, 16]
    )

        # Convert RGB image to grayscale
    gray_image = cv2.cvtColor(
        np.array(rgb_image),
        cv2.COLOR_RGB2GRAY
    )

    # Perform image quantization
    quantization_step = 256 // quantization_levels

    quantized_image = (
        gray_image // quantization_step
    ) * quantization_step

    # Display quantized image
    st.subheader("Quantized Image")
    st.image(
        quantized_image,
        caption=f"Quantized Image ({quantization_levels} Levels)",
        channels="GRAY"
    )

        # Compare grayscale and quantized images
    st.subheader("Original Grayscale vs Quantized Image")

    col1, col2 = st.columns(2)

    with col1:
        st.image(gray_image, caption="Original Grayscale Image")

    with col2:
        st.image(
            quantized_image,
            caption=f"Quantized Image ({quantization_levels} Levels)",
            channels="GRAY"
        )

        # Analyze intensity level reduction
    st.subheader("Intensity Level Analysis")

    original_levels = len(np.unique(gray_image))
    reduced_levels = len(np.unique(quantized_image))

    st.write("Original Intensity Levels:", original_levels)
    st.write("Quantized Intensity Levels:", reduced_levels)

    reduction_percentage = (
        (original_levels - reduced_levels) / original_levels
    ) * 100

    st.write(
        "Intensity Level Reduction:",
        round(reduction_percentage, 2),
        "%"
    )
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              