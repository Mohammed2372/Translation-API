# import libraries
import ctranslate2
import transformers

# model path
model_path = 'model/translator_model'

# load model
print('Loading Model...')
translator = ctranslate2.Translator(model_path, device="cpu")
tokenizer = transformers.AutoTokenizer.from_pretrained(model_path)
print('Model Loaded')

# test text
text = "Hello, I am an AI developer working with Django"

# language to translate to
target_languages = ["hin_Deva", "spa_Latn"]

# translate
print(f"\nOriginal: {text}")

for target in target_languages:
    # 1. Convert text to tokens
    source = tokenizer.convert_ids_to_tokens(tokenizer.encode(text))

    # 2. Run Inference
    results = translator.translate_batch([source], target_prefix=[[target]])

    # 3. Decode back to text
    target_tokens = results[0].hypotheses[0]
    translated_text = tokenizer.decode(tokenizer.convert_tokens_to_ids(target_tokens))

    print(f"To {target}: {translated_text}")