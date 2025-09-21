from huggingface_hub import InferenceClient

HF_TOKEN = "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"

client = InferenceClient("gpt2", token=HF_TOKEN)

try:
    response = client.text_generation("Hello! Review: print('hi')", max_new_tokens=50)
    print("✅ AI Response:", response)
except Exception as e:
    print("❌ ERROR:", e)
