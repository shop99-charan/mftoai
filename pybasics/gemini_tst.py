from google import genai

# Automatically reads GEMINI_API_KEY from your terminal environment
client = genai.Client()

# Standard budget model rates per 1M tokens (gemini-3.5-flash-lite: $0.30 in / $2.50 out)
# Note: Free-tier API calls in Google AI Studio cost $0.00, so this logs the equivalent standard cost.
INPUT_COST_PER_M = 0.30
OUTPUT_COST_PER_M = 2.50

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what an API is in one short sentence."
)

# 1. Print ONLY the reply text
print(response.text.strip())

# 2. Extract token usage and log cost to a file
usage = response.usage_metadata
in_tokens = usage.prompt_token_count or 0
out_tokens = (usage.candidates_token_count or 0) + (usage.thoughts_token_count or 0)
total_tokens = usage.total_token_count or 0

estimated_cost = (in_tokens / 1_000_000 * INPUT_COST_PER_M) + (out_tokens / 1_000_000 * OUTPUT_COST_PER_M)

with open("gemini_usage.log", "a", encoding="utf-8") as log_file:
    log_file.write(
        f"Tokens -> Input: {in_tokens}, Output: {out_tokens}, Total: {total_tokens} | "
        f"Standard Equivalent Cost: ${estimated_cost:.6f} (Free Tier: $0.00)\n"
    )
