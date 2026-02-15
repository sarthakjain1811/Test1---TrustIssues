VECTOR_DB = []

def store_memory(text):
    VECTOR_DB.append(text)

def search_memory(query):
    results = [x for x in VECTOR_DB if query.lower() in x.lower()]
    return "\n".join(results[:5])
