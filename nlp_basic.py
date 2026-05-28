import re


def tokenize(text):
    return re.findall(r"\w+|[.!?]", text.lower())


def normalize(tokens):
    stopwords = {'the', 'is', 'a', 'an', 'and', 'to', 'for', 'of'}
    return [token for token in tokens if token not in stopwords]


def detect_intent(tokens):
    if 'weather' in tokens:
        return 'ask_weather'
    if 'hello' in tokens or 'hi' in tokens:
        return 'greeting'
    if 'help' in tokens:
        return 'ask_help'
    return 'unknown'


def generate_response(intent, tokens):
    if intent == 'greeting':
        return 'Hello! How can I help you today?'
    if intent == 'ask_weather':
        return 'The weather looks nice today.'
    if intent == 'ask_help':
        return 'I can answer simple questions about weather or greetings.'
    return "I'm not sure, can you say that differently?"


def main():
    sample = 'Hello, can you tell me the weather today?'
    tokens = tokenize(sample)
    normalized = normalize(tokens)
    intent = detect_intent(normalized)
    response = generate_response(intent, normalized)

    print('NLP/NLU/NLG Basic Example')
    print('Input:', sample)
    print('Tokens:', tokens)
    print('Normalized:', normalized)
    print('Intent:', intent)
    print('Response:', response)


if __name__ == '__main__':
    main()
