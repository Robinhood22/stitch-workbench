#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


PROJECT_RE = re.compile(r"^projects/([^/]+)$")
SCREEN_RE = re.compile(r"^projects/([^/]+)/screens/([^/]+)$")


def read_json(path: str | None) -> Any:
    if path:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    return json.load(sys.stdin)


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def extract_project_id(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    match = PROJECT_RE.match(text)
    if match:
        return match.group(1)
    match = SCREEN_RE.match(text)
    if match:
        return match.group(1)
    return text or None


def extract_screen_id(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    match = SCREEN_RE.match(text)
    if match:
        return match.group(2)
    return text or None


def normalize_file(payload: Any) -> dict[str, Any] | None:
    if not isinstance(payload, dict):
        return None
    return {
        "name": payload.get("name"),
        "downloadUrl": payload.get("downloadUrl"),
        "mimeType": payload.get("mimeType"),
        "localPath": payload.get("localPath"),
    }


def normalize_screen(payload: dict[str, Any], project_id: str) -> dict[str, Any] | None:
    screen_id = (
        extract_screen_id(payload.get("screenId"))
        or extract_screen_id(payload.get("id"))
        or extract_screen_id(payload.get("name"))
    )
    if not screen_id:
        return None

    return {
        "id": screen_id,
        "name": payload.get("name") or f"projects/{project_id}/screens/{screen_id}",
        "title": payload.get("title") or screen_id,
        "prompt": payload.get("prompt"),
        "groupId": payload.get("groupId"),
        "groupName": payload.get("groupName"),
        "deviceType": payload.get("deviceType"),
        "width": payload.get("width"),
        "height": payload.get("height"),
        "htmlCode": normalize_file(payload.get("htmlCode")),
        "screenshot": normalize_file(payload.get("screenshot")),
    }


def normalize_project(payload: dict[str, Any]) -> dict[str, Any] | None:
    project_id = (
        extract_project_id(payload.get("projectId"))
        or extract_project_id(payload.get("id"))
        or extract_project_id(payload.get("name"))
    )
    if not project_id:
        return None

    screens_by_id: dict[str, Any] = {}
    for raw_screen in payload.get("screens", []):
        if not isinstance(raw_screen, dict):
            continue
        screen = normalize_screen(raw_screen, project_id)
        if screen is not None:
            screens_by_id[screen["id"]] = screen

    return {
        "id": project_id,
        "name": payload.get("name") or f"projects/{project_id}",
        "title": payload.get("title") or project_id,
        "screensById": screens_by_id,
    }


def merge_projects(
    state: dict[str, Any],
    payload: Any,
    project_id: str | None,
    project_title: str | None,
) -> tuple[int, int]:
    projects = state.setdefault("projectsById", {})
    project_count = 0
    screen_count = 0

    if isinstance(payload, list):
        if project_id:
            normalized = normalize_project(
                {
                    "projectId": project_id,
                    "title": project_title or project_id,
                    "screens": payload,
                }
            )
            if normalized is not None:
                projects[normalized["id"]] = normalized
                project_count = 1
                screen_count = len(normalized["screensById"])
            return project_count, screen_count

        for raw_project in payload:
            if not isinstance(raw_project, dict):
                continue
            normalized = normalize_project(raw_project)
            if normalized is None:
                continue
            projects[normalized["id"]] = normalized
            project_count += 1
            screen_count += len(normalized["screensById"])
        return project_count, screen_count

    if isinstance(payload, dict):
        if isinstance(payload.get("projects"), list):
            return merge_projects(state, payload["projects"], project_id, project_title)
        normalized = normalize_project(payload)
        if normalized is not None:
            projects[normalized["id"]] = normalized
            return 1, len(normalized["screensById"])

    raise SystemExit("Input JSON must be a project object, a list of projects, or a list of screens with --project-id.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Normalize Stitch project metadata into a local cache.")
    parser.add_argument("--input", type=str, help="Path to input JSON. Reads stdin when omitted.")
    parser.add_argument("--state-file", type=str, required=True, help="Destination metadata.json file.")
    parser.add_argument("--project-id", type=str, help="Project id when the input JSON is only a screen list.")
    parser.add_argument("--project-title", type=str, help="Project title when the input JSON is only a screen list.")
    parser.add_argument("--default-project-id", type=str, help="Optional default project id to persist.")
    args = parser.parse_args()

    input_payload = read_json(args.input)
    state_path = Path(args.state_file).expanduser()
    if state_path.exists():
        state = json.loads(state_path.read_text(encoding="utf-8"))
    else:
        state = {"schemaVersion": 1, "projectsById": {}}

    project_count, screen_count = merge_projects(state, input_payload, args.project_id, args.project_title)
    if args.default_project_id:
        state["defaultProjectId"] = args.default_project_id
    state["schemaVersion"] = 1
    state["updatedAt"] = now_iso()
    write_json(state_path, state)

    summary = {
        "stateFile": str(state_path),
        "projectsWritten": project_count,
        "screensWritten": screen_count,
        "projectIds": sorted(state.get("projectsById", {}).keys()),
    }
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
