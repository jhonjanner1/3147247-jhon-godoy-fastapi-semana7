from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi import Response

REQUEST_COUNT = Counter("tienda_request_count", "Count of requests", ["method", "endpoint", "http_status"])
REQUEST_LATENCY = Histogram("tienda_request_latency_seconds", "Request latency", ["endpoint"])

def metrics_endpoint():
    return generate_latest()