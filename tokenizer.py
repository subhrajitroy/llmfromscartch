import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

encoder = tiktoken.get_encoding("cl100k_base")
encoding1 = encoder.encode("I'm trying to encode this string")

encoding2 = encoder.encode("We are trying to encode that string")


decoded = enc.decode(encoding1)

print(decoded)

# print(encoding1)
# print(encoding2)