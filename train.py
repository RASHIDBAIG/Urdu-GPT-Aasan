import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, TrainingArguments, Trainer
from peft import LoraConfig, get_peft_model
from datasets import Dataset

# Bhai, agar GPU nahi hai toh Colab use karna, warna 10 din lag jayenge
device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"Chal raha hai is par: {device}")

model_name = "Qwen/Qwen2.5-1.5B-Instruct"
print("Model download ho raha hai... thoda wait karein")

tokenizer = AutoTokenizer.from_pretrained(model_name)
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

model = AutoModelForCausalLM.from_pretrained(
    model_name, 
    torch_dtype=torch.float16, 
    device_map="auto"
)

# LoRA lagana zaroori hai
lora_config = LoraConfig(
    r=8, 
    lora_alpha=16,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj"], 
    lora_dropout=0.05,
    bias="none",
    task_type="CAUSAL_LM"
)

model = get_peft_model(model, lora_config)
print("LoRA lag gaya! Ab model sirf Urdu seekhega.")
model.print_trainable_parameters() 

dummy_data = [
    {"text": "Urdu GPT Aasan ek bohat acha project hai."},
    {"text": "Pakistan zindabad. Hum Urdu AI banayenge."}
]
dataset = Dataset.from_list(dummy_data)

def format_data(example):
    prompt = f"<|im_start|>user\nUrdu mein baat karein.<|im_end|>\n<|im_start|>assistant\n{example['text']}<|im_end|>"
    return tokenizer(prompt, truncation=True, max_length=512, padding="max_length")

tokenized_dataset = dataset.map(format_data, remove_columns=["text"])

training_args = TrainingArguments(
    output_dir="./urdu-gpt-results",
    per_device_train_batch_size=2, 
    gradient_accumulation_steps=4, 
    learning_rate=2e-4, 
    logging_steps=10,
    num_train_epochs=3, 
    save_strategy="epoch",
    report_to="none" 
)

print("Training shuru hone wali hai. Dua karein loss kam aaye! 🤲")

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
)

trainer.train()
model.save_pretrained("./urdu-gpt-final")
tokenizer.save_pretrained("./urdu-gpt-final")
print("Model train ho gaya aur save ho gaya!")
