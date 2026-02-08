import asyncio
import torch
from fastapi import FastAPI

import os
import torch

# 🔒 HARD LIMIT CPU USAGE (CRITICAL FOR MAC)
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
torch.set_num_threads(1)
torch.set_num_interop_threads(1)


from app.llm.loader import load_llm
from app.csv_reader import read_csv
from app.pipeline.parser import parse_scenario
from app.services.runner import run_steps
from app.playwright_runner import run_steps


# -------------------------------------------------
# App initialization
# -------------------------------------------------
app = FastAPI()

# -------------------------------------------------
# Load LLM ONCE at startup (CRITICAL)
# -------------------------------------------------
tokenizer, model = load_llm()
model.eval()

# -------------------------------------------------
# Health check
# -------------------------------------------------
@app.get("/")
def health():
    return {"status": "ok"}

# -------------------------------------------------
# LLM sanity test endpoint
# -------------------------------------------------
@app.get("/llm-test")
def llm_test():
    prompt = "Hello, my name is"

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        padding=True
    )

    with torch.no_grad():
        outputs = model.generate(
            input_ids=inputs["input_ids"],
            attention_mask=inputs["attention_mask"],
            max_new_tokens=20,
            do_sample=True,
            temperature=0.7,
            pad_token_id=tokenizer.eos_token_id
        )

    return {
        "output": tokenizer.decode(outputs[0], skip_special_tokens=True)
    }

# -------------------------------------------------
# Full pipeline: CSV → scenario → Playwright
# -------------------------------------------------
@app.get("/run")
def run_all():
    rows = read_csv("data/test_cases.csv")
    results = []

    for row in rows:
        scenario = parse_scenario(row["scenario"])

        # 🔥 THIS LINE ACTUALLY FILLS THE FORM
        asyncio.run(
            run_steps(
                scenario.steps,
                f"test_{row['test_id']}"
            )
        )

        results.append({
            "test_id": row["test_id"],
            "status": "form_filled"
        })

    return results


    return results
@app.get("/run-dry")
def run_dry():
    rows = read_csv("data/test_cases.csv")
    return rows
