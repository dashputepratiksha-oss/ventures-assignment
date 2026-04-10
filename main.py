from window import sliding_window
from pyramid import build_pyramid
from retrieval import retrieve

with open("sample.txt") as f:
    text = f.read()

chunks = sliding_window(text)
pyramid = build_pyramid(chunks)

query = input("Enter query: ")
print("Answer: ", retrieve(query, pyramid))