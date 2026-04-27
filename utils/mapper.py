def map_pii_to_polygons(pii_entities, words_data):
    mapped = []

    for entity in pii_entities:
        pii_text = entity["text"].lower()

        for word in words_data:
            word_text = word["text"].lower()

            # simple match (can improve later)
            if word_text in pii_text or pii_text in word_text:
                mapped.append({
                    "text": word["text"],
                    "polygon": word["polygon"],
                    "page_number": word["page_number"]
                })

    return mapped