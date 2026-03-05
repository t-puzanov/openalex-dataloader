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
    "id", "doi", "title", "publication_date", 
    "cited_by_count", "topics", "referenced_works", 
    "referenced_works_count", "awards", "fwci", "funders"
]

output_file_path = "./out/data.jsonl"