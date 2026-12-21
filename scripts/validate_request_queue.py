import argparse
import json
import sys
from pathlib import Path


VALID_TARGETS = {"pickle", "muse"}
VALID_TARGET_STATUSES = {"pending", "running", "done"}
VALID_REQUEST_STATUSES = {"pending", "running", "done"}


def validate_queue(queue_path):
    with Path(queue_path).open("r", encoding="utf-8") as queue_file:
        queue = json.load(queue_file)

    if not isinstance(queue, dict) or not isinstance(queue.get("requests"), list):
        raise ValueError("Queue root must contain a requests array.")

    seen_request_ids = set()
    for request in queue["requests"]:
        if not isinstance(request, dict):
            raise ValueError("Each request must be a JSON object.")

        request_id = request.get("request_id")
        if not isinstance(request_id, str) or not request_id.strip():
            raise ValueError("Each request must have a non-empty request_id.")
        if request_id in seen_request_ids:
            raise ValueError(f"Duplicate request_id: {request_id}")
        seen_request_ids.add(request_id)

        requested_at = request.get("requested_at")
        if not isinstance(requested_at, str) or not requested_at.strip():
            raise ValueError(f"{request_id}: requested_at must be a non-empty string.")

        task = request.get("task")
        if not isinstance(task, str) or not task.strip():
            raise ValueError(f"{request_id}: task must be a non-empty string.")

        targets = request.get("targets")
        if not isinstance(targets, list) or not targets:
            raise ValueError(f"{request_id}: targets must be a non-empty array.")
        if any(not isinstance(target, str) or target not in VALID_TARGETS for target in targets):
            raise ValueError(f"{request_id}: targets must contain unique pickle/muse values.")
        if len(targets) != len(set(targets)):
            raise ValueError(f"{request_id}: targets cannot contain duplicates.")

        processed_by = request.get("processed_by")
        if not isinstance(processed_by, list):
            raise ValueError(f"{request_id}: processed_by must be an array of requested targets.")
        if any(not isinstance(target, str) or target not in targets for target in processed_by):
            raise ValueError(f"{request_id}: processed_by must contain only requested targets.")
        if len(processed_by) != len(set(processed_by)):
            raise ValueError(f"{request_id}: processed_by cannot contain duplicates.")

        target_status = request.get("target_status")
        if not isinstance(target_status, dict) or set(target_status) != set(targets):
            raise ValueError(f"{request_id}: target_status must define every target exactly once.")

        target_states = []
        for target in targets:
            state = target_status[target]
            if not isinstance(state, dict):
                raise ValueError(f"{request_id}: invalid state for {target}.")
            state_value = state.get("status")
            if not isinstance(state_value, str) or state_value not in VALID_TARGET_STATUSES:
                raise ValueError(f"{request_id}: invalid status for {target}.")
            for timestamp_field in ("claimed_at", "completed_at"):
                if timestamp_field not in state:
                    raise ValueError(f"{request_id}: {target}.{timestamp_field} is required.")
                timestamp = state.get(timestamp_field)
                if timestamp is not None and not isinstance(timestamp, str):
                    raise ValueError(f"{request_id}: {target}.{timestamp_field} must be a string or null.")

            is_processed = target in processed_by
            is_done = state_value == "done"
            if is_processed != is_done:
                raise ValueError(f"{request_id}: processed_by and {target} status disagree.")
            target_states.append(state_value)

        request_status = request.get("status")
        if not isinstance(request_status, str) or request_status not in VALID_REQUEST_STATUSES:
            raise ValueError(f"{request_id}: invalid request status.")

        if all(status == "done" for status in target_states):
            expected_status = "done"
        elif all(status == "pending" for status in target_states):
            expected_status = "pending"
        else:
            expected_status = "running"
        if request_status != expected_status:
            raise ValueError(f"{request_id}: status must be {expected_status} for its target states.")

    return queue["requests"]


def main():
    parser = argparse.ArgumentParser(description="Validate the dc-review Pull request queue.")
    parser.add_argument("queue_path", help="Path to queue.json")
    parser.add_argument("--pending-ids", action="store_true", help="Print requests with pending targets")
    args = parser.parse_args()

    try:
        requests = validate_queue(args.queue_path)
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"Invalid request queue: {error}", file=sys.stderr)
        return 1

    if args.pending_ids:
        for request in requests:
            if any(request["target_status"][target]["status"] == "pending" for target in request["targets"]):
                print(request["request_id"])
    else:
        print(f"Validated {len(requests)} request(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())