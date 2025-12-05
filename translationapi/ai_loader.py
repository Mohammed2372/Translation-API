import ctranslate2
import transformers


class TranslatorEngine:
    _instance = None
    _model_path = "model/translator_model"

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            print("🚀 Loading NLLB Model into RAM... (First time only)")
            cls._instance = cls()
        return cls._instance

    def __int__(self):
        # load tokenizer
        self.tokenizer = transformers.AutoTokenizer.from_pretrained(self._model_path)
        # load CTranslate2 Engine
        self.translator = ctranslate2.Translator(self._model_path, device="cpu")

    def translate(self, text, source_lang, target_lang):
        # convert text to tokens
        source = self.tokenizer.convert_ids_to_tokens(self.tokenizer.encode(text))

        # run CTranslate2 interface
        results = self.translator.translate_batch(
            [source],
            target_prefix=[[target_lang]],
        )

        # decode back to text
        target_tokens = results[0].hypotheses[0]

        return self.tokenizer.decode(
            self.tokenizer.convert_tokens_to_ids(target_tokens)
        )
