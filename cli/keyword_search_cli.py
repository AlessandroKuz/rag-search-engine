#!/usr/bin/env python3

import argparse
import json


def preprocess_title(movie_title: str) -> str:
    clean_movie_title = movie_title.lower()
    return clean_movie_title

def search_by_keywords(query: str, movies_dict: dict) -> list:
    query = preprocess_title(query)
    results = []
    for movie in movies_dict.get("movies", []):
        title = movie.get("title", "")
        clean_title = preprocess_title(title)
        if query in clean_title:
            results.append(movie)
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
        movies = json.load(file)
    print(len(movies))
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            query = args.query
            print(f"Searching for: {query}")
            returned_movies = search_by_keywords(query, movies)
            returned_movies = sorted(returned_movies, key=lambda x: x.get("id"))
            for idx, movie in enumerate(returned_movies[:5]):
                # print(f"{idx}. {movie.get('title')} {movie.get('id')}")
                print(f"{idx}. {movie.get('title')}")
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()

