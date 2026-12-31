from abc import ABC, abstractmethod
from urllib.parse import quote_plus


class SearchProvider(ABC):
    """Define the interface for web search providers."""

    @abstractmethod
    def build_search_url(self, query: str) -> str:
        """Build a URL that performs a search for the given query."""
        raise NotImplementedError


class GoogleSearchProvider(SearchProvider):
    """Build Google search URLs."""

    def build_search_url(self, query: str) -> str:
        encoded_query = quote_plus(query)
        return f"https://www.google.com/search?q={encoded_query}"