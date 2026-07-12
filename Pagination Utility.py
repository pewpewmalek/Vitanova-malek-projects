def paginate(items: list, page: int, page_size: int) -> dict:
    total_items = len(items)
    total_pages = (total_items + page_size - 1) // page_size if page_size > 0 else 1
    start = (page - 1) * page_size
    end = start + page_size
    slice_items = items[start:end]
    return {
        "items": slice_items,
        "total": total_items,
        "pages": total_pages,
        "has_next": page < total_pages,
        "has_prev": page > 1
    }

if __name__ == "__main__":
    print(paginate(list(range(100)), page=2, page_size=20))