import time

from pynput.keyboard import Controller, Key  # type: ignore[reportMissingModuleSource]


class KeystrokeController:
    def __init__(self):
        self.kb = Controller()

    def type_text(self, text: str) -> None:
        if not text:
            return
        self.kb.type(text)

    def type_pair_inside(self, pair: str) -> None:
        """
        Types a pair like '()', '{}', '[]', or '""' and moves the cursor one
        step left so the user can immediately type inside.
        """
        if not pair:
            return
        self.kb.type(pair)
        if len(pair) >= 2:
            self.kb.press(Key.left)
            self.kb.release(Key.left)

    def execute_mapping(self, mapping: dict) -> str:
        """
        Execute a gesture mapping dictionary from mapping.json.
        Returns a short status string describing what was typed.
        """
        if not mapping or not mapping.get("enabled", True):
            return "mapping disabled"

        output = str(mapping.get("output", ""))
        mode = str(mapping.get("mode", "text")).strip().lower()

        if not output:
            return "Empty output"

        if mode == "pair_inside":
            self.type_pair_inside(output)
            return f"Inserted: {output}"

        self.type_text(output)
        return f"Typed: {output}"

    def erase_left(self, count: int = 1) -> None:
        for _ in range(max(1, count)):
            self.kb.press(Key.backspace)
            self.kb.release(Key.backspace)
            time.sleep(0.015)

    def erase_right(self, count: int = 1) -> None:
        for _ in range(max(1, count)):
            self.kb.press(Key.delete)
            self.kb.release(Key.delete)
            time.sleep(0.015)
