# Vexoo AI Engineer Assignment

## Part 1: Document Ingestion
- Sliding window used to split text into chunks
- Knowledge pyramid created with:
  - Raw text
  - Summary
  - Category
  - Keywords

## How to Run Part 1
cd part1_ingestion
python main.py

## Part 2: GSM8K Training
- Dataset loaded from Hugging Face
- Model loading simulated (gpt2 used)

## How to Run Part 2
cd part2_training
python train_gsm8k.py