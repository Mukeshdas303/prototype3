from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# -----------------------------
# Model configuration
# -----------------------------
MODEL_ID = "distilgpt2"

# -----------------------------
# Cached objects (singleton)
# -----------------------------
_tokenizer = None
_model = None


def load_llm():
    """
    Load tokenizer + model ONCE and reuse.
    Safe for FastAPI, Colab, CPU/GPU.
    """
    global _tokenizer, _model

    if _tokenizer is not None and _model is not None:
        return _tokenizer, _model

    print(f"Loading model: {MODEL_ID}")

    # Load tokenizer
    _tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
    _tokenizer.pad_token = _tokenizer.eos_token  # Required for GPT-2

    # Load model
    _model = AutoModelForCausalLM.from_pretrained(MODEL_ID)
    _model.eval()

    print("Model loaded successfully")

    return _tokenizer, _model
