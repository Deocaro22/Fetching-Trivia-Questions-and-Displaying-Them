import requests

def get_random_joke():
    """Fetch a random joke from the Official Joke API."""
    url = "https://official-joke-api.appspot.com/random_joke"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
    except requests.RequestException as e:
        return f"Failed to retrieve joke: {e}"

    try:
        joke_data = response.json()
    except ValueError:
        return "Failed to parse JSON from response."

    # Safe access and correct f-string usage
    setup = joke_data.get("setup", "<no setup>")
    punchline = joke_data.get("punchline", "<no punchline>")
    return f"{setup} - {punchline}"


def main():
    print("Welcome to the Random Joke Generator!")
    while True:
        user_input = input("Press Enter to get a new joke, or type 'q'/'exit' to quit: ").strip().lower()
        if user_input in ("q", "exit"):
            print("Goodbye!")
            break
        joke = get_random_joke()
        print(joke)
        print()  # extra blank line for readability


if __name__ == "__main__":
    main()
