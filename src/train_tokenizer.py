import sentencepiece as spm

spm.SentencePieceTrainer.train(
    input="data/data.txt",
    model_prefix="tokenizer",
    vocab_size=200,
    model_type="bpe"
)

print("Tokenizer trained successfully!")