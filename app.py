import os
from openai import OpenAI

# Initialize the OpenAI client
# Make sure to set your API key as an environment variable: export OPENAI_API_KEY="your_key"
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def generate_product_description(product_name, target_audience):
    """
    Leverages GPT to generate a creative marketing description for a given product.
    """
    prompt = (
        f"Write an engaging and creative product description for a product named '{product_name}' "
        f"aimed at {target_audience}. Highlight its key benefits and features."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional marketing copywriter."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=200,
            temperature=0.7
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"An error occurred: {e}"

if __name__ == "__main__":
    print("=== Generative AI Use Case: Automated Marketing Copy Generator ===")
    
    # Example input values
    sample_product = "Eco-Friendly Smart Water Bottle"
    sample_audience = "fitness enthusiasts and environmentally conscious consumers"
    
    print(f"\nGenerating description for: {sample_product}...\n")
    
    result = generate_product_description(sample_product, sample_audience)
    print("--- Generated Output ---")
    print(result)



