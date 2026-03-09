import sentencepiece as spm

class Tokenizer:

    def __init__(self, model_path="tokenizer.model"):
        self.sp = spm.SentencePieceProcessor()
        self.sp.load(model_path)

    def encode(self, text):
        return self.sp.encode(text)

    def decode(self, tokens):
        return self.sp.decode(tokens)


# TEST CODE
if __name__ == "__main__":

    tokenizer = Tokenizer()

    sentence = "I love machine"

    tokens = tokenizer.encode(sentence)

    print("Original:", sentence)
    print("Tokens:", tokens)

    decoded = tokenizer.decode(tokens)

    print("Decoded:", decoded)