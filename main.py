from poetry_agent import generate_poem

def main():
    print("🎭 Welcome to the Poetry AI Agent 🎭")
    topic = input("Enter a topic for your poem: ")
    poem = generate_poem(topic)
    print("\n✨ Your AI-Generated Poem ✨\n")
    print(poem)

if __name__ == "__main__":
    main()

