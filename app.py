import streamlit as st
from openai import OpenAI
import base64
from PIL import Image
from io import BytesIO
import os

# Create OpenAI client (API key from environment variable)
client = OpenAI(api_key=os.getenv)

st.title("🖼️ AI Image Generation App")
st.write("Enter a prompt and click **Generate** to create an image")

prompt = st.text_input("Enter your image prompt:")

if st.button("Generate"):
    if not prompt.strip():
        st.error("Please enter a prompt to generate an image")
    else:
        try:
            with st.spinner("Generating image..."):
                response = client.images.generate(
                    model="gpt-image-1",
                    prompt=prompt,
                    size="1024x1024"
                )

            image_base64 = response.data[0].b64_json
            image_bytes = base64.b64decode(image_base64)
            image = Image.open(BytesIO(image_bytes))

            st.image(image, caption="Generated Image", use_container_width=True)

        except Exception as e:
            st.error(f"Error: {e}")
