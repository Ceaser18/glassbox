def words_in(text):
    """Lowercase words, punctuation removed."""
    for mark in ".,;:!?()'\"":
        text = text.replace(mark, " ")
    return set(text.lower().split())


def check_answer(text, blocked_words):
    """Return the blocked words found in the answer. Empty list = safe."""
    found = words_in(text)
    return [word for word in blocked_words if word in found]
