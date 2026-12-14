def collect_event (event_name, log_stream=None):
    if log_stream is None:
        log_stream = []

    log_stream.append(event_name)

    return log_stream

print(f"[log]: {collect_event("log1")}")

print(f"[log]: {collect_event("log2")}")

print(f"[log]: {collect_event("log3")}")