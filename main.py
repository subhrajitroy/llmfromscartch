if __name__ == "__main__":
    from vocabulary import Vocabulary
    from simple_tokenizer import SimpleTokenizer

    vocab = Vocabulary("corpus.text")
    # print(f"Vocabulary Size: {len(vocab.words)}")
    # print(f"Words: {vocab.words}")

    tokenizer = SimpleTokenizer(vocab)
    token_ids = tokenizer.tokenize("This is a test string")
    print(f"Token IDs: {token_ids}")
    print(f"Detokenized: {tokenizer.detokenize(token_ids)}")
   