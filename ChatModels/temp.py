from langchain_huggingface import ChatHuggingFace

model = ChatHuggingFace(
    model="mistralai/Mistral-7B-Instruct-v0.2",
    temperature=0.5,
    provider="hf-inference"
)

result = model.invoke("What is the capital of India?")
print(result.content)
