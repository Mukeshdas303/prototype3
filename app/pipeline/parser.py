import json
import torch
from app.llm.loader import load_llm
from app.pipeline.schema import Scenario


def parse_scenario(text: str) -> Scenario:
    """
    Uses LLM to convert a natural language scenario
    into structured automation steps.
    """

    tokenizer, model = load_llm()

    prompt = f"""
You are a test automation engine.

Convert the scenario into STRICT VALID JSON.
Do NOT explain.
Return JSON only.

Schema:
{{
  "steps": [
    {{
      "action": "open|fill|click|submit",
      "selector": "string or null",
      "value": "string or null",
      "url": "string or null"
    }}
  ]
}}

Scenario:
{text}

JSON:
"""

    inputs = tokenizer(prompt, return_tensors="pt")

    with torch.no_grad():
        outputs = model.generate(
            inputs["input_ids"],
            max_new_tokens=200,
            do_sample=False,
            pad_token_id=tokenizer.eos_token_id
        )

    raw = tokenizer.decode(outputs[0], skip_special_tokens=True)

    # Extract JSON safely
    json_start = raw.find("{")
    if json_start == -1:
        raise ValueError("LLM did not return JSON")

    json_text = raw[json_start:]
    data = json.loads(json_text)

    return Scenario(**data)
