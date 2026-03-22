# My LLM Project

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
