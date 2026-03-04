import pyalex
import time
import math
import config

pyalex.config.api_key = config.api_key

pyalex.config.max_retries = 3
pyalex.config.retry_backoff_factor = 0.5
pyalex.config.retry_http_codes = [429, 500, 503]


def get_all_works(fields=None, batch_callback=None):
    query = pyalex.Works().filter(**config.filter_config)
    
    if fields:
        query = query.select(fields)
    
    pager = query.paginate(
        method="cursor", 
        per_page=200,
        n_max=None
    )
    
    total_processed = 0
    start_time = time.time()

    total = math.ceil(query.count() / 200)

    print(f"Всего {total} страниц")
    
    try:
        for i, page in enumerate(pager):
            total_processed += len(page)

            percent = (i + 1) / total * 100
            
            if i % 10 == 0:
                elapsed = time.time() - start_time
                rate = total_processed / elapsed if elapsed > 0 else 0
                print(f"Страница {i+1} ({percent:.4f}%); ~{rate:.0f} работ/сек")
            
            if batch_callback:
                batch_callback(page, i)
            
            for work in page:
                yield work
                
    except Exception as e:
        print(f"Ошибка на странице {i+1}: {e}")
        raise


def save_to_jsonl(work, output_file="works.jsonl"):
    import json
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(json.dumps(work) + "\n")
        f.close()


if __name__ == "__main__":
    for i, work in enumerate(get_all_works(
        fields=config.fields
    )):
        work_id = work["id"].lstrip("https://openalex.org/")
        save_to_jsonl(work, f"out/work_{work_id}.jsonl")
