import urllib.request
import os

files = [
    "https://raw.githubusercontent.com/rasbt/LLMs-from-scratch/main/ch05/01_main-chapter-code/gpt_train.py",
    "https://raw.githubusercontent.com/rasbt/LLMs-from-scratch/main/ch05/01_main-chapter-code/previous_chapters.py",
    "https://raw.githubusercontent.com/rasbt/LLMs-from-scratch/main/ch02/01_main-chapter-code/the-verdict.txt",
    "https://raw.githubusercontent.com/rasbt/LLMs-from-scratch/main/ch05/01_main-chapter-code/gpt_generate.py",
    "https://raw.githubusercontent.com/rasbt/LLMs-from-scratch/main/requirements.txt"
]

os.makedirs("d:/Projects/LLM/my-llm", exist_ok=True)
os.chdir("d:/Projects/LLM/my-llm")

for url in files:
    filename = url.split("/")[-1]
    print(f"Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, filename)
    except Exception as e:
        print(f"Failed to download {filename}: {e}")

# Create a README
readme = """# My LLM Project

This is a Large Language Model constructed using the concepts from the `LLMs-from-scratch` repository.
It downloads the core model, training loop, and dataset directly from the web and builds an LLM locally.

## Files
- `previous_chapters.py`: Core GPT model and dataloader
- `gpt_train.py`: Pretraining script
- `gpt_generate.py`: Generation functions
- `the-verdict.txt`: Sample tiny training dataset

## How to train
```bash
pip install -r requirements.txt
python gpt_train.py
```
"""
with open("README.md", "w") as f:
    f.write(readme)

# Create a `.gitignore`
gitignore = """__pycache__/
*.pt
*.pth
.env
venv/
"""
with open(".gitignore", "w") as f:
    f.write(gitignore)

print("Setup complete.")
