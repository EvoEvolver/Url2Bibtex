#!/usr/bin/env python3
"""Example usage of url2bibtex package."""

from url2bibtex import Url2Bibtex
from url2bibtex.handlers import (
    ArxivHandler, OpenReviewHandler, SemanticScholarHandler,
    GitHubHandler, DOIHandler, HTMLMetaHandler
)


def main():
    """Demonstrate url2bibtex functionality."""
    # Create converter instance
    converter = Url2Bibtex()

    # Register specific handlers first
    converter.register_handler(ArxivHandler())
    converter.register_handler(OpenReviewHandler())
    converter.register_handler(SemanticScholarHandler())
    converter.register_handler(GitHubHandler())
    converter.register_handler(DOIHandler())

    # Register HTMLMetaHandler LAST as fallback
    converter.register_handler(HTMLMetaHandler())

    # Example URLs
    test_urls = [
        # ArXiv URLs
        "https://arxiv.org/abs/2103.15348",  # DeiT paper

        # OpenReview URLs
        "https://openreview.net/forum?id=GN921JHCRw",  # Example OpenReview paper

        # Semantic Scholar URLs
        "https://www.semanticscholar.org/paper/Epistemology-of-the-Closet-Sedgwick/f235ba0e7b4ca7f5fab23dfa05a8300596d0b857",

        # DOI URLs
        "https://doi.org/10.1038/nature12373",  # Nature paper

        # GitHub URLs
        "https://github.com/pytorch/pytorch",  # PyTorch repository

        # HTML Meta Tags (fallback handler) - works with any publisher
        "https://www.nature.com/articles/s41586-020-2649-2",  # Nature article (fallback)
    ]

    print("=" * 80)
    print("url2bibtex - Example Usage")
    print("=" * 80)
    print()

    for url in test_urls:
        print(f"Converting: {url}")
        print("-" * 80)

        # Check if URL can be converted
        if converter.can_convert(url):
            try:
                # Convert URL to BibTeX
                bibtex = converter.convert(url)
                if bibtex:
                    print(bibtex)
                else:
                    print(f"Failed to extract BibTeX from: {url}")
            except Exception as e:
                print(f"Error converting URL: {e}")
        else:
            print(f"No handler available for: {url}")

        print()
        print()


if __name__ == "__main__":
    main()
