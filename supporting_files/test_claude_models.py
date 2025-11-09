"""Test which Claude models are available with your API key"""
import anthropic
import os

# Load API key
api_key_file = os.path.join(os.path.dirname(__file__), "api_key.txt")
try:
    with open(api_key_file, 'r') as f:
        api_key = f.read().strip()
except FileNotFoundError:
    print(f"ERROR: API key file not found at {api_key_file}")
    exit(1)

client = anthropic.Anthropic(api_key=api_key)

# List of models to test
models_to_test = [
    "claude-3-5-sonnet-20240620",
    "claude-3-opus-20240229",
    "claude-3-sonnet-20240229",
    "claude-3-haiku-20240307",
    "claude-2.1",
    "claude-2.0",
    "claude-instant-1.2",
]

print("Testing Claude models...\n")

for model in models_to_test:
    try:
        message = client.messages.create(
            model=model,
            max_tokens=10,
            messages=[{"role": "user", "content": "Hi"}]
        )
        response = message.content[0].text if message.content else "No content"
        print(f"✓ {model:35} works! Response: {response[:50]}")
    except anthropic.NotFoundError as e:
        print(f"✗ {model:35} NOT FOUND")
    except anthropic.PermissionDeniedError as e:
        print(f"✗ {model:35} PERMISSION DENIED (not in your plan)")
    except Exception as e:
        print(f"✗ {model:35} ERROR: {str(e)[:60]}")

print("\n" + "="*70)
print("Note: Only models that show '✓' are available with your API key.")
