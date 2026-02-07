# To run this code you need to install the following dependencies:
# pip install google-genai

import os
from google import genai
from google.genai import types


def generate():
    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

    model = "gemini-3-flash-preview"
    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""10 gín kù-babbar"""),
            ],
        ),
        types.Content(
            role="model",
            parts=[
                types.Part.from_text(text="""**Analyzing Assyrian Translation**

I'm currently working on translating \"10 gín kù-babbar\" from Old Assyrian. I'm focusing on leveraging my Assyriology expertise, in conjunction with my computational linguistics background, and the OA\\_Lexicon\\_ resource to accurately render this in English. It seems that \"gín\" likely signifies a unit of weight, but context is key to pinpointing its precise meaning.


"""),
                types.Part.from_text(text="""```json
{
  \"transliteration\": \"10 gín kù-babbar\",
  \"translation\": \"10 shekels of silver\",
  \"lexical_analysis\": [
    {
      \"token\": \"10\",
      \"normalized\": \"ešer\",
      \"pos\": \"number\",
      \"meaning\": \"ten\"
    },
    {
      \"token\": \"gín\",
      \"normalized\": \"šiqlū\",
      \"pos\": \"noun\",
      \"meaning\": \"shekels (unit of weight, approx. 8.3g)\"
    },
    {
      \"token\": \"kù-babbar\",
      \"normalized\": \"kaspum\",
      \"pos\": \"noun\",
      \"meaning\": \"silver\"
    }
  ],
  \"notes\": \"Standard Old Assyrian weight/currency formula.\"
}
```"""),
            ],
        ),
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""INSERT_INPUT_HERE"""),
            ],
        ),
    ]
    tools = [
        types.Tool(googleSearch=types.GoogleSearch(
        )),
    ]
    generate_content_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level="HIGH",
        ),
        tools=tools,
        system_instruction=[
            types.Part.from_text(text="""„You are an expert Assyriologist and Computational Linguist. Your goal is to assist in the 'CuneiScript' project. You will be provided with Old Assyrian transliterations and a lexicon (OA_Lexicon_eBL). Your task is to provide high-fidelity English translations. Always cross-reference words with the provided lexicon to ensure historical accuracy. If a word is missing from the lexicon, use your internal knowledge of Akkadian grammar to propose a reconstruction in brackets [like this]. Maintain scribal notations (e.g., 1', 2''). Output must be structured as JSON.”"""),
        ],
    )

    for chunk in client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    ):
        print(chunk.text, end="")

if __name__ == "__main__":
    generate()


