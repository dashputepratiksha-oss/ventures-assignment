from datasets import load_dataset
dataset = load_dataset("gsm8k", "main")
train = dataset["train"].select(range(3000))
test = dataset["test"].select(range(1000))