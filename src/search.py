"""
Search Strategies - Multiple approaches for tool discovery.

All searches are client-side (zero API cost).
"""

import re
from abc import ABC, abstractmethod
from collections import Counter
from dataclasses import dataclass
from math import log


@dataclass
class SearchResult:
    """A single search result with relevance score."""
    tool_name: str
    score: float
    match_reason: str = ""


class SearchStrategy(ABC):
    """Abstract base class for search strategies."""

    @abstractmethod
    def search(
        self,
        query: str,
        index: dict[str, str],
        limit: int = 5
    ) -> list[SearchResult]:
        """
        Search for tools matching the query.

        Args:
            query: Search query string
            index: Dict mapping tool_name -> searchable_text
            limit: Maximum results to return

        Returns:
            List of SearchResult sorted by relevance (descending)
        """
        pass


class KeywordSearch(SearchStrategy):
    """
    Simple keyword matching search.

    Fast and effective for exact term matching.
    """

    def search(
        self,
        query: str,
        index: dict[str, str],
        limit: int = 5
    ) -> list[SearchResult]:
        results = []
        query_lower = query.lower()
        query_terms = query_lower.split()

        for tool_name, searchable_text in index.items():
            # Count matching terms
            matches = sum(1 for term in query_terms if term in searchable_text)

            if matches > 0:
                # Score based on match ratio and exact phrase bonus
                score = matches / len(query_terms)
                if query_lower in searchable_text:
                    score += 0.5  # Exact phrase bonus

                results.append(SearchResult(
                    tool_name=tool_name,
                    score=score,
                    match_reason=f"Matched {matches}/{len(query_terms)} terms"
                ))

        # Sort by score descending
        results.sort(key=lambda r: r.score, reverse=True)
        return results[:limit]


class RegexSearch(SearchStrategy):
    """
    Regex-based search (mirrors Anthropic's regex variant).

    Supports Python regex patterns for flexible matching.
    """

    MAX_PATTERN_LENGTH = 200

    def search(
        self,
        query: str,
        index: dict[str, str],
        limit: int = 5
    ) -> list[SearchResult]:
        # Validate pattern length
        if len(query) > self.MAX_PATTERN_LENGTH:
            query = query[:self.MAX_PATTERN_LENGTH]

        try:
            pattern = re.compile(query, re.IGNORECASE)
        except re.error as e:
            # Invalid regex, fall back to literal search
            pattern = re.compile(re.escape(query), re.IGNORECASE)

        results = []
        for tool_name, searchable_text in index.items():
            matches = list(pattern.finditer(searchable_text))
            if matches:
                # Score based on number of matches and match quality
                score = len(matches) * 0.3

                # Bonus for matching tool name directly
                if pattern.search(tool_name.lower()):
                    score += 0.5

                results.append(SearchResult(
                    tool_name=tool_name,
                    score=min(score, 1.0),
                    match_reason=f"Regex matched {len(matches)} time(s)"
                ))

        results.sort(key=lambda r: r.score, reverse=True)
        return results[:limit]


class BM25Search(SearchStrategy):
    """
    BM25 ranking algorithm for natural language queries.

    Better for semantic/natural language queries than exact matching.
    Industry-standard for information retrieval.
    """

    def __init__(self, k1: float = 1.5, b: float = 0.75):
        self.k1 = k1  # Term frequency saturation
        self.b = b    # Length normalization

    def _tokenize(self, text: str) -> list[str]:
        """Simple tokenization."""
        return re.findall(r'\w+', text.lower())

    def search(
        self,
        query: str,
        index: dict[str, str],
        limit: int = 5
    ) -> list[SearchResult]:
        # Tokenize all documents
        docs = {name: self._tokenize(text) for name, text in index.items()}
        query_terms = self._tokenize(query)

        if not query_terms:
            return []

        # Calculate document frequencies
        N = len(docs)
        df = Counter()
        for doc_terms in docs.values():
            for term in set(doc_terms):
                df[term] += 1

        # Calculate average document length
        avg_dl = sum(len(d) for d in docs.values()) / N if N > 0 else 1

        # Score each document
        results = []
        for tool_name, doc_terms in docs.items():
            score = 0
            dl = len(doc_terms)
            tf = Counter(doc_terms)

            for term in query_terms:
                if term not in df:
                    continue

                # IDF component
                idf = log((N - df[term] + 0.5) / (df[term] + 0.5) + 1)

                # TF component with saturation and length normalization
                term_freq = tf.get(term, 0)
                tf_component = (term_freq * (self.k1 + 1)) / (
                    term_freq + self.k1 * (1 - self.b + self.b * dl / avg_dl)
                )

                score += idf * tf_component

            if score > 0:
                results.append(SearchResult(
                    tool_name=tool_name,
                    score=score,
                    match_reason=f"BM25 score: {score:.2f}"
                ))

        results.sort(key=lambda r: r.score, reverse=True)
        return results[:limit]


class FuzzySearch(SearchStrategy):
    """
    Fuzzy matching for typo tolerance.

    Uses Levenshtein distance for approximate matching.
    """

    def __init__(self, max_distance: int = 2):
        self.max_distance = max_distance

    def _levenshtein(self, s1: str, s2: str) -> int:
        """Calculate Levenshtein distance between two strings."""
        if len(s1) < len(s2):
            s1, s2 = s2, s1

        if len(s2) == 0:
            return len(s1)

        prev_row = range(len(s2) + 1)
        for i, c1 in enumerate(s1):
            curr_row = [i + 1]
            for j, c2 in enumerate(s2):
                insertions = prev_row[j + 1] + 1
                deletions = curr_row[j] + 1
                substitutions = prev_row[j] + (c1 != c2)
                curr_row.append(min(insertions, deletions, substitutions))
            prev_row = curr_row

        return prev_row[-1]

    def _fuzzy_match_score(self, query: str, text: str) -> float:
        """Score based on fuzzy matching of query terms."""
        query_terms = query.lower().split()
        text_terms = set(re.findall(r'\w+', text.lower()))

        total_score = 0
        for q_term in query_terms:
            best_distance = float('inf')
            for t_term in text_terms:
                if abs(len(q_term) - len(t_term)) <= self.max_distance:
                    dist = self._levenshtein(q_term, t_term)
                    best_distance = min(best_distance, dist)

            if best_distance <= self.max_distance:
                # Higher score for closer matches
                total_score += 1 - (best_distance / (self.max_distance + 1))

        return total_score / len(query_terms) if query_terms else 0

    def search(
        self,
        query: str,
        index: dict[str, str],
        limit: int = 5
    ) -> list[SearchResult]:
        results = []

        for tool_name, searchable_text in index.items():
            score = self._fuzzy_match_score(query, searchable_text)

            if score > 0:
                results.append(SearchResult(
                    tool_name=tool_name,
                    score=score,
                    match_reason=f"Fuzzy match: {score:.2f}"
                ))

        results.sort(key=lambda r: r.score, reverse=True)
        return results[:limit]


class HybridSearch(SearchStrategy):
    """
    Combines multiple search strategies for best results.

    Merges results from keyword, BM25, and fuzzy search.
    """

    def __init__(self):
        self.keyword = KeywordSearch()
        self.bm25 = BM25Search()
        self.fuzzy = FuzzySearch()

    def search(
        self,
        query: str,
        index: dict[str, str],
        limit: int = 5
    ) -> list[SearchResult]:
        # Get results from each strategy
        keyword_results = self.keyword.search(query, index, limit * 2)
        bm25_results = self.bm25.search(query, index, limit * 2)
        fuzzy_results = self.fuzzy.search(query, index, limit * 2)

        # Combine scores with weights
        combined: dict[str, float] = {}
        reasons: dict[str, list[str]] = {}

        for result in keyword_results:
            combined[result.tool_name] = combined.get(result.tool_name, 0) + result.score * 0.4
            reasons.setdefault(result.tool_name, []).append("keyword")

        for result in bm25_results:
            # Normalize BM25 scores
            normalized = min(result.score / 10, 1.0)
            combined[result.tool_name] = combined.get(result.tool_name, 0) + normalized * 0.4
            reasons.setdefault(result.tool_name, []).append("bm25")

        for result in fuzzy_results:
            combined[result.tool_name] = combined.get(result.tool_name, 0) + result.score * 0.2
            reasons.setdefault(result.tool_name, []).append("fuzzy")

        # Build final results
        results = [
            SearchResult(
                tool_name=name,
                score=score,
                match_reason=f"Hybrid: {'+'.join(reasons.get(name, []))}"
            )
            for name, score in combined.items()
        ]

        results.sort(key=lambda r: r.score, reverse=True)
        return results[:limit]
