# 🌍 Multilingual Prompt to Image Generator (Stable Diffusion + Translator)

Generate stunning AI images from prompts written in **any language** using automatic translation and Stable Diffusion.

---

## 🚀 Features

* 🌐 Supports **multilingual input prompts**
* 🔄 Automatic translation to English
* 🎨 High-quality image generation using Stable Diffusion
* ⚡ GPU acceleration (CUDA support)
* 🧠 Configurable parameters (steps, guidance scale, size, etc.)

---

## 🛠️ Tech Stack

* Python
* Stable Diffusion (Diffusers)
* Transformers
* Google Translate API (googletrans)
* PyTorch

---

## 📦 Installation

```bash
pip install googletrans==3.1.0a0
pip install --upgrade diffusers transformers
```

---

## 🧪 Usage

```python
translation = get_translation("भारतीय उत्सव गणेश विसर्जन","en")
image = generate_image(translation, image_gen_model)

image.show()
```

---

## ⚙️ Configuration

You can modify parameters in the `CFG` class:

* `image_gen_steps` → Number of diffusion steps
* `image_gen_guidance_scale` → Controls creativity vs accuracy
* `image_gen_size` → Output image resolution
* `seed` → Reproducibility

---

## 🖼️ Example

**Input (Hindi):**
`भारतीय उत्सव गणेश विसर्जन`

**Translated Prompt:**
`Indian festival Ganesh immersion`

**Output:**
AI-generated image based on translated prompt

---


## ⚠️ Notes

* Requires GPU for faster generation (CUDA recommended)
* Add your Hugging Face token if required
* `googletrans` may occasionally fail due to API limitations


## ⭐ Acknowledgements

* Stability AI for Stable Diffusion
* Hugging Face Diffusers
* Google Translate

---

## 💡 Future Improvements

* Batch image generation
* Prompt enhancement using LLMs
* Multi-image output

If you like this project, give it a ⭐ on GitHub!
