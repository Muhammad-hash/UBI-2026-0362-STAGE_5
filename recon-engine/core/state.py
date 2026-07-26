#!/bin/python

import json
from pathlib import Path
import os
import tempfile


class StateManager:

    def __init__(self, path="run/state/checkpoint.json"):
        self.path = Path(path)

        self.state = {
            "assessment_id": None,
            "runtime_id": None,

            "current_task": None,

            "completed": [],

            "budget_remaining": None,

            "discovered": {
                "services": [],
                "route": None,
                "credentials": None,
                "hidden_paths": [],
            }
        }

    def load(self):

        if self.path.exists():

            try:

                with open(self.path) as f:
                    self.state = json.load(f)

            except json.JSONDecodeError:

                self.state = {
                    "assessment_id": None,
                    "runtime_id": None,
                    "current_task": None,
                    "completed": [],
                    "budget_remaining": None,
                    "discovered": {
                        "services": [],
                        "route": None,
                        "credentials": None,
                        "hidden_paths": [],
                    },
                }

        return self.state

    def save(self):

        self.path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

        fd, temp_name = tempfile.mkstemp(
            dir=self.path.parent,
            suffix=".tmp",
        )

        try:

            with os.fdopen(fd, "w") as f:

                json.dump(
                    self.state,
                    f,
                    indent=4,
                )

                f.flush()
                os.fsync(f.fileno())

            os.replace(
                temp_name,
                self.path,
            )

        finally:

            if os.path.exists(temp_name):

                os.remove(temp_name)

    def set_current_task(self, task):

        self.state["current_task"] = task

    def clear_current_task(self):

        self.state["current_task"] = None

    def set_runtime(self, runtime):

        
        self.state["runtime_id"] = runtime.runtime_id
        
    def set_budget(self, remaining):

        self.state["budget_remaining"] = remaining
        
    def save_route(self, route):

        self.state["discovered"]["route"] = route
        
    def save_credentials(self, credentials):

        self.state["discovered"]["credentials"] = credentials
        
    def save_hidden_paths(self, paths):

        self.state["discovered"]["hidden_paths"] = paths
        
    def save_service(self, service):

        if service not in self.state["discovered"]["services"]:

            self.state["discovered"]["services"].append(service)    
        
    def is_completed(self, task):

        return task in self.state["completed"]
        
    def mark_complete(self, task):

        if task not in self.state["completed"]:

            self.state["completed"].append(task)

        if self.state["current_task"] == task:
            self.clear_current_task()
