#!/usr/bin/env python3

import argparse
import json
import string

from nltk.stem import PorterStemmer


def preprocess_text(text: str) -> list[str]:
    with open("data/stopwords.txt", "r") as file:
        stopwords = file.read()
    stopwords = stopwords.splitlines()
    stopwords.append("")

    stemmer = PorterStemmer()

    clean_text = text.lower()
    punctuation_dict = {punct: "" for punct in string.punctuation}
    translation_table = str.maketrans(punctuation_dict)
    clean_text = clean_text.translate(translation_table)
    token_list = list(clean_text.strip().split())
    token_list = list(filter(lambda x: x not in stopwords, clean_text.strip().split()))
    stemmed_token_list = [stemmer.stem(token) for token in token_list]
    return stemmed_token_list

def search_by_keywords(query: str, movies_dict: dict) -> list:
    query_tokens = preprocess_text(query)
    # print(query_tokens); exit()
    results = []
    for movie in movies_dict.get("movies", []):
        title = movie.get("title", "")
        clean_title_tokens = preprocess_text(title)
        for movie_title in clean_title_tokens:
            if any(token in movie_title for token in query_tokens):
                results.append(movie)
                break
    '''
    Preprocessing steps:
        1. Case insensitivity
        2. No punctuation
        3. Tokenization
        4. Stop words
        5. Stemming
    '''
    return results


def main() -> None:
    with open("data/movies.json", "r") as file:
        movies_data = json.load(file)

    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            query = args.query
            print(f"Searching for: {query}")
            returned_movies = search_by_keywords(query, movies_data)
            returned_movies = sorted(returned_movies, key=lambda x: x.get("id"))
            for idx, movie in enumerate(returned_movies[:5]):
                print(f"{idx}. {movie.get('title')}")
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()

