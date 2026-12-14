words = ["python", "ai", "transformer", "rag", "agent", "llm", "neural"]

filtered_words = [word.upper() for word in words if len(word)>=4]
print (filtered_words)