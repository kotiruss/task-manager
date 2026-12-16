# Task Manager 📋

A light, modern desktop task manager with a Kanban board, tags, priorities, deadlines and
a clean GUI. Written in pure Python with `tkinter` — no third-party dependencies.

"THE SOFTWARE IS PROVIDED 'AS IS', WITHOUT WARRANTY OF ANY KIND".

---

## ✨ Features

- **Kanban board:** 3 status columns (*To Do*, *In Progress*, *Done*).
- **Drag & drop:** move tasks between columns with the left mouse button; delete by
  dragging to the trash 🗑.
- **Sorting inside a column:** ▲/▼ buttons on every card; the order is saved to the data
  file.
- **Context menu:** right-click a task — "Edit", "Move to", "Delete"; right-click empty
  column space — "New task".
- **Priorities:** colour indication (*High*, *Medium*, *Low*) and a priority filter.
- **Tags:** create, rename, delete and assign coloured tags; filter by tag in one click.
- **Deadlines:** due dates, with overdue tasks highlighted.
- **Search:** instant filtering by keywords in title and description (Ctrl+F).
- **Hotkeys:** Ctrl+N — new task, Ctrl+F — search, Ctrl+S — save dialog, Esc — close
  window.
- **Synchronised column scrolling:** the wheel scrolls all columns at once, each at its
  own speed — all reach the end together.
- **Persistence:** automatic save to `tasks.json`, card order is kept.
- **Logging and safety:** logs in `logs/`, protection against multiple instances (PID
  check).

---

## 🆚 Compared with Notion and Anytype

**Task Manager** is a deliberately minimal tool for personal tasks. It does not try to
replace a full suite, but in its niche "fast personal task manager" it wins on several key
points:

| Criterion | Task Manager | Notion | Anytype |
|---|---|---|---|
| **Data** | One local `tasks.json` file — always yours, open JSON | Notion cloud (offline only via cache/plugins) | Local, but with sync and encryption |
| **Account** | Not needed — start and work | Required, data bound to the account | Account required for sync |
| **Subscription** | Free forever, MIT license | Paid plans for extended features | Limited free plan, paid features |
| **Launch** | `python task_manager.py` — done | Heavy web app (browser/Electron) | Separate app with installation |
| **Resources** | Kilobytes of RAM, opens instantly | Can eat hundreds of MB and take seconds | Noticeably heavier than a normal desktop app |
| **Privacy** | Data never leaves your computer | Analysis and storage on Notion servers | E2E encryption, but through the service infrastructure |
| **Complexity** | 3 columns, tags, priorities, dates — all in sight | Endless customisation easy to drown in | Multi-level structure with a learning curve |
| **Portability** | Copy `tasks.json` — all data moves to any PC | Export/import via separate formats | Export and migration are non-trivial |

**Task Manager is for you if:**
- you need instant access to the task list without waiting for a load;
- you do not want to depend on accounts, clouds and subscriptions;
- full privacy and control over your data matter;
- a Kanban board, tags and deadlines are enough, without hundreds of extra settings;
- you are a developer or enthusiast who wants open, readable, extensible code;
- free megabytes of RAM matter.

**Choose Notion or Anytype instead** if you need teamwork, co-editing, complex databases,
mobile apps and cross-device sync.

---

## 🛠 Requirements

- **Python** **3.8** or newer.
- No extra libraries — standard library only (including built-in `tkinter`).
- Full **Windows** support (PID check via `tasklist`/`taskkill`); on Linux/macOS the app
  also runs, but without the PID check.

---

## 🚀 Install and run

**Simple:**
1) Click [here](https://github.com/IvanChaev/task-manager/archive/refs/tags/v1.4.1.zip)
2) Unpack the archive anywhere
3) Run start.bat

**Manual:**
```bash
git clone https://github.com/IvanChaev/task-manager.git
cd task-manager
```

- **Windows:** double-click `start.bat` or run:
  ```bash
  python task_manager.py
  ```
- **Linux / macOS:**
  ```bash
  python3 task_manager.py
  ```

On first launch a `tasks.json` file appears next to the script — it stores all tasks and
an interactive usage guide.

---

## 🖱 Controls

| Action | How |
|---|---|
| Create a task | "+ New task" button, Ctrl+N or right-click empty column space |
| Change status | Drag the card to another column or right-click menu -> "Move to" |
| Sort inside a column | ▲ / ▼ buttons on the card |
| Delete a task | Drag to the trash 🗑 or right-click menu -> "Delete" |
| Edit | Right-click menu -> "Edit" |
| Find a task | Search bar (Ctrl+F) |
| Filter by tag | Click a tag on the top bar |
| Manage tags | 🏷 button on the top bar |

---

## Interactive guide inside

<img width="1920" height="1041" alt="1 Screenshot 17 20 2026 08 06" src="https://github.com/user-attachments/assets/41c343e2-3b2e-4040-bc53-59bde0855d37" />


## 📂 Project structure

```text
Task Manager/
├── tm/                     # Package source
│   ├── __init__.py
│   ├── app.py              # Main window and TaskManager logic
│   ├── config.py           # Constants, colour palette and settings
│   ├── dialog.py           # Dialogs (tasks, tags)
│   ├── logger.py           # Logging setup
│   ├── store.py            # Data storage (TaskStore)
│   ├── utils.py            # Helpers (dates, tag colours, hotkeys)
│   └── widgets.py          # Custom widgets (cards, columns, trash)
├── logs/                   # App logs (created on launch)
├── task_manager.py         # Entry point (with PID check)
├── start.bat               # Quick start script for Windows
├── requirements.txt        # Dependencies (standard library, nothing needed)
├── LICENSE                 # MIT license
└── README.md               # Project documentation
```

`tasks.json` is not in the repository — it is created automatically on first launch.

---

## 📜 License

Distributed under the [MIT](LICENSE) license. You may freely use, modify and distribute
this software.
