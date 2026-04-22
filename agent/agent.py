#!/usr/bin/env python3
"""
The Daily Reflection Tree — CLI Agent
Loads reflection-tree.json and walks the employee through the session.
No LLM calls at runtime. Fully deterministic.
"""

import json
import sys
import time
import re
import os
import textwrap
from pathlib import Path


# ── Terminal color helpers ──────────────────────────────────────────────────

RESET   = "\033[0m"
BOLD    = "\033[1m"
DIM     = "\033[2m"
CYAN    = "\033[36m"
YELLOW  = "\033[33m"
GREEN   = "\033[32m"
MAGENTA = "\033[35m"
BLUE    = "\033[34m"
WHITE   = "\033[37m"
GRAY    = "\033[90m"

def clear():
    os.system("cls" if os.name == "nt" else "clear")

def wrap(text, width=68, indent="  "):
    lines = text.split("\n")
    wrapped = []
    for line in lines:
        if line.strip() == "":
            wrapped.append("")
        else:
            wrapped.extend(textwrap.wrap(line, width=width, initial_indent=indent,
                                         subsequent_indent=indent))
    return "\n".join(wrapped)

def box(text, color=CYAN, width=72):
    """Print text inside a simple box."""
    border = color + "─" * width + RESET
    print()
    print(border)
    print(wrap(text, width=width - 4))
    print(border)

def section_header(title, color=GRAY):
    print(f"\n{color}{'─' * 24}  {title}  {'─' * (44 - len(title))}{RESET}")


# ── State ────────────────────────────────────────────────────────────────────

class SessionState:
    def __init__(self):
        self.answers = {}        # nodeId -> chosen option string
        self.signals = {
            "axis1": {"internal": 0, "external": 0},
            "axis2": {"contribution": 0, "entitlement": 0},
            "axis3": {"altrocentric": 0, "selfcentric": 0},
        }

    def record_signal(self, signal: str):
        """signal is like 'axis1:internal' """
        if not signal:
            return
        axis, pole = signal.split(":")
        if axis in self.signals and pole in self.signals[axis]:
            self.signals[axis][pole] += 1

    def dominant(self, axis: str) -> str:
        """Return the dominant pole for the given axis, or 'tied' if equal."""
        poles = self.signals[axis]
        if not poles:
            return "unknown"
        max_val = max(poles.values())
        leaders = [p for p, v in poles.items() if v == max_val]
        if len(leaders) > 1:
            return leaders[0]   # first pole wins ties (order matters in JSON)
        return leaders[0]

    def summary_key(self) -> str:
        return f"{self.dominant('axis1')}+{self.dominant('axis2')}+{self.dominant('axis3')}"


# ── Text Interpolation ────────────────────────────────────────────────────────

PLACEHOLDER_RE = re.compile(r"\{([^}]+)\}")

def interpolate(text: str, state: SessionState, node_map: dict) -> str:
    """Replace {NODE_ID.answer}, {axis1.dominant}, {summary_reflection} etc."""
    def replacer(match):
        ref = match.group(1)

        # {axis1.dominant}, {axis2.dominant}, {axis3.dominant}
        if re.match(r"axis[123]\.dominant", ref):
            axis = ref.split(".")[0]
            d = state.dominant(axis)
            return d.replace("_", "-")

        # {summary_reflection} — special: handled separately before this is called
        if ref == "summary_reflection":
            return match.group(0)  # left as-is; handled by caller

        # {NODE_ID.answer}
        if "." in ref:
            node_id, field = ref.split(".", 1)
            if field == "answer" and node_id in state.answers:
                return state.answers[node_id]

        return f"[{ref}]"   # fallback: show the reference if unresolved

    return PLACEHOLDER_RE.sub(replacer, text)


def resolve_summary(node: dict, state: SessionState) -> str:
    """Build the full summary text including the 8-combination summary reflection."""
    text = node["text"]
    key = state.summary_key()
    reflections = node.get("summaryReflections", {})
    summary_reflection = reflections.get(key, "Take a moment to sit with what surfaced today.")
    text = text.replace("{summary_reflection}", summary_reflection)
    return text


# ── Condition Evaluation ──────────────────────────────────────────────────────

def evaluate_condition(condition: dict, state: SessionState) -> bool:
    ctype = condition["type"]

    if ctype == "answer_in":
        node_id = condition["nodeId"]
        values  = condition["values"]
        return state.answers.get(node_id) in values

    if ctype == "axis_dominant":
        axis = condition["axis"]
        pole = condition["pole"]
        return state.dominant(axis) == pole

    if ctype == "default":
        return True

    return False


# ── Agent ─────────────────────────────────────────────────────────────────────

class ReflectionAgent:
    def __init__(self, tree_path: str):
        with open(tree_path, encoding="utf-8") as f:
            data = json.load(f)
        self.node_map = {n["id"]: n for n in data["nodes"]}
        self.metadata = data.get("metadata", {})
        self.state = SessionState()

    def run(self):
        clear()
        current_id = "START"
        while current_id:
            node = self.node_map.get(current_id)
            if not node:
                print(f"\n[ERROR] Node not found: {current_id}")
                break
            current_id = self.process_node(node)
        print()

    def process_node(self, node: dict) -> str | None:
        ntype  = node["type"]
        nid    = node["id"]

        # Record any node-level signal (reflections carry signals)
        if node.get("signal"):
            self.state.record_signal(node["signal"])

        if ntype == "start":
            self._display_start(node)
            return node.get("next")

        elif ntype == "question":
            return self._handle_question(node)

        elif ntype == "decision":
            return self._evaluate_decision(node)

        elif ntype == "reflection":
            self._display_reflection(node)
            return node.get("next")

        elif ntype == "bridge":
            self._display_bridge(node)
            return node.get("next")

        elif ntype == "summary":
            self._display_summary(node)
            return node.get("next")

        elif ntype == "end":
            self._display_end(node)
            return None

        else:
            print(f"[WARN] Unknown node type: {ntype}")
            return node.get("next")

    # ── Display Methods ──────────────────────────────────────────────────────

    def _display_start(self, node: dict):
        clear()
        print(f"\n{CYAN}{'━' * 72}{RESET}")
        print(f"{BOLD}{CYAN}  ◈  The Daily Reflection Tree{RESET}")
        print(f"{CYAN}{'━' * 72}{RESET}")
        text = interpolate(node["text"], self.state, self.node_map)
        print(f"\n{wrap(text, indent='  ')}")
        time.sleep(1.2)
        input(f"\n  {GRAY}[Press Enter to begin]{RESET}")
        clear()

    def _handle_question(self, node: dict) -> str:
        clear()
        section_header("REFLECTION")
        text = interpolate(node["text"], self.state, self.node_map)
        print(f"\n{BOLD}{wrap(text, indent='  ')}{RESET}\n")

        options = node["options"]
        for i, opt in enumerate(options, 1):
            print(f"  {CYAN}{i}.{RESET}  {opt}")

        print()
        choice_str = self._prompt_choice(len(options))
        chosen = options[choice_str - 1]
        self.state.answers[node["id"]] = chosen

        # Record per-option signal
        option_signals = node.get("optionSignals", {})
        sig = option_signals.get(chosen)
        if sig:
            self.state.record_signal(sig)

        time.sleep(0.3)
        return node.get("next")

    def _evaluate_decision(self, node: dict) -> str:
        rules = node.get("rules", [])
        for rule in rules:
            if evaluate_condition(rule["condition"], self.state):
                return rule["target"]
        return None

    def _display_reflection(self, node: dict):
        clear()
        section_header("INSIGHT", color=YELLOW)
        text = interpolate(node["text"], self.state, self.node_map)
        print(f"\n{YELLOW}{wrap(text, indent='  ')}{RESET}")
        print()
        input(f"  {GRAY}[Press Enter to continue]{RESET}")
        clear()

    def _display_bridge(self, node: dict):
        clear()
        text = interpolate(node["text"], self.state, self.node_map)
        print(f"\n\n{MAGENTA}{wrap(text, indent='  ')}{RESET}\n")
        time.sleep(2.0)
        clear()

    def _display_summary(self, node: dict):
        clear()
        print(f"\n{GREEN}{'━' * 72}{RESET}")
        print(f"{BOLD}{GREEN}  ◈  Today's Reflection{RESET}")
        print(f"{GREEN}{'━' * 72}{RESET}")

        raw_text = resolve_summary(node, self.state)
        text = interpolate(raw_text, self.state, self.node_map)

        # Pretty-print the three axis lines separately
        lines = text.split("\n")
        for line in lines:
            stripped = line.strip()
            if stripped.startswith("Agency") or stripped.startswith("Giving") or stripped.startswith("Radius"):
                label, _, value = stripped.partition("→")
                print(f"\n  {BOLD}{label.strip()}{RESET}  {GRAY}→{RESET}  {GREEN}{value.strip()}{RESET}")
            elif stripped == "":
                print()
            else:
                print(f"\n{wrap(stripped, indent='  ')}")

        print()
        input(f"  {GRAY}[Press Enter to finish]{RESET}")
        clear()

    def _display_end(self, node: dict):
        clear()
        print(f"\n\n{CYAN}{'━' * 72}{RESET}")
        text = interpolate(node["text"], self.state, self.node_map)
        print(f"\n  {BOLD}{text}{RESET}\n")
        print(f"{CYAN}{'━' * 72}{RESET}\n")
        time.sleep(0.5)

    # ── Input ────────────────────────────────────────────────────────────────

    def _prompt_choice(self, max_choice: int) -> int:
        while True:
            try:
                raw = input(f"  {GRAY}Your choice (1–{max_choice}):{RESET}  ").strip()
                val = int(raw)
                if 1 <= val <= max_choice:
                    return val
                print(f"  {GRAY}Please enter a number between 1 and {max_choice}.{RESET}")
            except ValueError:
                print(f"  {GRAY}Please enter a number.{RESET}")


# ── Entry Point ───────────────────────────────────────────────────────────────

def main():
    # Find the tree file relative to this script, or use a path argument
    if len(sys.argv) > 1:
        tree_path = sys.argv[1]
    else:
        here = Path(__file__).parent
        tree_path = here.parent / "tree" / "reflection-tree.json"

    if not Path(tree_path).exists():
        print(f"Error: tree file not found at {tree_path}")
        print("Usage: python agent.py [path/to/reflection-tree.json]")
        sys.exit(1)

    agent = ReflectionAgent(str(tree_path))
    try:
        agent.run()
    except KeyboardInterrupt:
        print(f"\n\n  {GRAY}Session ended early. See you tomorrow.{RESET}\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
