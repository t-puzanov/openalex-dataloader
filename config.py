api_key = None

filter_config = {
    "publication_year": "2024-2025",
    "locations": {
        "source": {
            # arXiv (Cornell University)
            "id": "https://openalex.org/S4306400194"
        }
    }
}

fields = [
    "id", "doi", "title", "abstract_inverted_index", 
    "publication_date", "cited_by_percentile_year", "counts_by_year", 
    "concepts", "keywords", "topics", 
    "cited_by_count", "referenced_works", "referenced_works_count", 
    "awards", "fwci", "funders",
    "is_paratext", "is_retracted",
    "language", "locations"
]

output_file_path = "./out/data.jsonl"