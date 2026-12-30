
import json
from datetime import datetime
from pathlib import Path


class ContentHistory:

    def __init__(self, filename="history.json"):

        self.filename = Path(__file__).parent / filename
        self.history = []

        self.load_history()

    def add_entry(self, content_type, topic, output):

        entry = {
            "type": content_type,
            "topic": topic,
            "output": output,
            "timestamp": datetime.now().isoformat(
                timespec="seconds"
            )
        }

        self.history.append(entry)

    def load_history(self):

        try:

            if self.filename.exists():

                with self.filename.open(
                    "r", encoding="utf-8"
                ) as file:

                    data = json.load(file)

                    if isinstance(data, list):
                        self.history = data
                    else:
                        self.history = []

            else:
                self.history = []

        except (json.JSONDecodeError, OSError) as error:

            print(
                f"\nWarning: Could not load previous history: {error}"
            )

            self.history = []

    def save_history(self):

        try:

            with self.filename.open(
                "w", encoding="utf-8"
            ) as file:

                json.dump(
                    self.history,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            print("\nContent history saved successfully!")

        except OSError as error:

            print(f"\nUnable to save history: {error}")

    def view_history(self):

        if not self.history:

            print("\nNo content history available.")
            return

        print("\n========== CONTENT HISTORY ==========")

        for index, entry in enumerate(
            self.history, start=1
        ):

            print(f"\nEntry {index}")

            print(f"Type: {entry.get('type', 'Unknown')}")

            print(f"Topic: {entry.get('topic', 'Unknown')}")

            print(
                f"Generated: {entry.get('timestamp', 'Unknown')}"
            )

            print("\nOutput:")

            print(entry.get('output', 'No output available'))

            print("\n------------------------------------")

        print(
            f"\nTotal generated entries: {len(self.history)}"
        )


if __name__ == "__main__":

    history = ContentHistory()

    history.view_history()
