"""Entry point for the Soda Pop Rule-Based Expert System."""

import tkinter as tk

from app.engine import ExpertSystemEngine
from app.gui import ExpertSystemGUI
from app.paths import get_resource_path


def main() -> None:
    kb_path = get_resource_path("knowledge_base", "soda_advisor.clp")
    texts_path = get_resource_path("resources", "texts.json")

    engine = ExpertSystemEngine(kb_path)

    root = tk.Tk()
    ExpertSystemGUI(root=root, engine=engine, resources_path=texts_path, default_lang="pl")
    root.mainloop()


if __name__ == "__main__":
    main()
