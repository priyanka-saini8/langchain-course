import os

from dotenv import load_dotenv

load_dotenv()  # it will look for .env file, take all the env variables mentioned in .env file, and load there values in our env so that we can access them now


def main():
    print("Hello from langchain-course!")
    print(os.environ.get("OPENAI_API_KEY"))


if __name__ == "__main__":
    main()
