import os
from elasticsearch import Elasticsearch, exceptions

ES_HOST = os.getenv('ELASTICSEARCH_HOST', 'http://elasticsearch:9200')
es = Elasticsearch([ES_HOST])

def index_document(index: str, id: str, body: dict):
    try:
        es.index(index=index, id=id, document=body)
    except exceptions.ConnectionError as e:
        print("ES connection error:", e)

def delete_document(index: str, id: str):
    try:
        es.delete(index=index, id=id, ignore=[404])
    except exceptions.ConnectionError as e:
        print("ES connection error:", e)
