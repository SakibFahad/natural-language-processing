def resolve_ambiguity(prev_tag, target_word, probabilities):
    candidate_tags = ["NOUN", "VERB"]
    best_tag = None
    max_score = -1.0

    transitions = probabilities.get("transitions", {}).get(prev_tag, {})
    emissions = probabilities.get("emissions", {})

    for tag in candidate_tags:
        trans_prob = transitions.get(tag, 0.0)
        emit_prob = emissions.get(tag, {}).get(target_word, 0.0)
        score = trans_prob * emit_prob

        if score > max_score:
            max_score = score
            best_tag = tag

    return (best_tag, max_score)


probabilities = {
    "transitions": {
        "DET": {"NOUN": 0.75, "VERB": 0.07}
    },
    "emissions": {
        "NOUN": {"book": 0.015},
        "VERB": {"book": 0.003}
    }
}

result = resolve_ambiguity("DET", "book", probabilities)
print(result)