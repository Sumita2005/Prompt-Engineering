from ollama import Client

client = Client(host="http://localhost:11434")

MODEL_NAME = "qwen2.5vl:3b"

prompt = """
Explain Artificial Intelligence in simple words.
"""

temperatures = [0.0, 0.3, 0.5, 0.7, 1.0]

print("\n" + "=" * 80)
print("QWEN2.5vl:3B TEMPERATURE DEMONSTRATION")
print("=" * 80)


for temp in temperatures:

    print("\n" + "=" * 80)
    print(f"Temperature = {temp}")
    print("=" * 80)

    try:
        response = client.generate(
            model=MODEL_NAME,
            prompt=prompt,
            options={
                "temperature": temp,
                "num_predict": 150
            }
        )

        print(response["response"])

    except Exception as e:
        print("Error:", e)


print("\n" + "=" * 80)
print("Program Finished Successfully")
print("=" * 80)