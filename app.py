import streamlit as st
from googletrans import Translator
import torch
from diffusers import StableDiffusionPipeline

# -------------------------
# Translation Function
# -------------------------
def get_translation(text, dest_lang="en"):
    translator = Translator()
    translated_text = translator.translate(text, dest=dest_lang)
    return translated_text.text

# -------------------------
# Config Class
# -------------------------
class CFG:
    device = "cuda" if torch.cuda.is_available() else "cpu"
    seed = 42
    generator = torch.Generator(device).manual_seed(seed)

    image_gen_steps = 35
    image_gen_model_id = "stabilityai/stable-diffusion-2-1"
    image_gen_size = (768, 768)
    image_gen_guidance_scale = 9

# -------------------------
# Load Model (cached)
# -------------------------
@st.cache_resource
def load_model():
    model = StableDiffusionPipeline.from_pretrained(
        CFG.image_gen_model_id,
        torch_dtype=torch.float16 if CFG.device == "cuda" else torch.float32,
        revision="fp16" if CFG.device == "cuda" else None
    )
    model = model.to(CFG.device)
    return model

model = load_model()

# -------------------------
# Image Generation
# -------------------------
def generate_image(prompt):
    image = model(
        prompt,
        num_inference_steps=CFG.image_gen_steps,
        generator=CFG.generator,
        guidance_scale=CFG.image_gen_guidance_scale
    ).images[0]

    image = image.resize(CFG.image_gen_size)
    return image

# -------------------------
# Streamlit UI
# -------------------------
st.set_page_config(page_title="Multilingual Image Generator", layout="centered")

st.title("🌍 Multilingual Prompt to Image Generator")
st.write("Enter a prompt in any language and generate AI images!")

user_input = st.text_area("✏️ Enter your prompt:")

if st.button("🎨 Generate Image"):
    if user_input.strip() == "":
        st.warning("Please enter a prompt!")
    else:
        with st.spinner("Translating prompt..."):
            translated_prompt = get_translation(user_input)

        st.success(f"Translated Prompt: {translated_prompt}")

        with st.spinner("Generating image..."):
            image = generate_image(translated_prompt)

        st.image(image, caption="Generated Image", use_column_width=True)