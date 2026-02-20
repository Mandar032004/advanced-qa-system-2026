def chunk_text(text, tokenizer, max_length=512, stride=128):
    tokens = tokenizer(
        text,
        return_overflowing_tokens=True,
        max_length=max_length,
        stride=stride,
        truncation=True,
        return_offsets_mapping=True,
    )

    chunks = []
    for i in range(len(tokens["input_ids"])):
        chunk = {
            "input_ids": tokens["input_ids"][i],
            "attention_mask": tokens["attention_mask"][i],
            "offset_mapping": tokens["offset_mapping"][i],
        }
        chunks.append(chunk)

    return chunks
