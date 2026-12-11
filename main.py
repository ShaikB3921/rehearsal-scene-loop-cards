
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

APP_TITLE = "REHEARSAL SCENE LOOP CARDS"
DATA_FILE = "scenes.json"


class RehearsalSceneApp:

    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("1250x780")
        self.root.minsize(1000, 650)
        self.root.configure(bg="#101827")

        self.scenes = []
        self.selected_id = None
        self.next_id = 1

        self.loop_running = False
        self.loop_index = 0
        self.loop_enabled = tk.BooleanVar(value=True)
        self.remaining_seconds = 0
        self.timer_job = None

        self.setup_style()
        self.load_data()
        self.create_interface()
        self.refresh_all()

        self.root.protocol("WM_DELETE_WINDOW", self.close_app)

    # ---------------- STYLE ----------------

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="#17345f",
            foreground="white",
            fieldbackground="#17345f",
            rowheight=34,
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#087eae",
            foreground="white",
            font=("Arial", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#1596bd")],
            foreground=[("selected", "white")]
        )

        style.configure(
            "TCombobox",
            fieldbackground="#e8f0fa",
            background="#e8f0fa"
        )

    # ---------------- INTERFACE ----------------

    def create_interface(self):

        header = tk.Frame(self.root, bg="#101827")
        header.pack(fill="x", padx=20, pady=(15, 5))

        tk.Label(
            header,
            text="REHEARSAL SCENE LOOP CARDS",
            font=("Arial", 23, "bold"),
            bg="#101827",
            fg="#45c9f2"
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Organize theatre scenes and manage rehearsal loops",
            font=("Arial", 11),
            bg="#101827",
            fg="#a9c7e8"
        ).pack(anchor="w", pady=5)

        # Statistics

        stats = tk.Frame(self.root, bg="#101827")
        stats.pack(fill="x", padx=20, pady=12)

        self.stat_labels = {}

        stat_items = [
            ("TOTAL SCENES", "total"),
            ("PENDING", "pending"),
            ("REHEARSING", "rehearsing"),
            ("COMPLETED", "completed")
        ]

        for title, key in stat_items:
            card = tk.Frame(
                stats,
                bg="#174a91",
                padx=15,
                pady=12
            )
            card.pack(side="left", fill="both", expand=True, padx=5)

            tk.Label(
                card,
                text=title,
                font=("Arial", 10, "bold"),
                bg="#174a91",
                fg="white"
            ).pack()

            value = tk.Label(
                card,
                text="0",
                font=("Arial", 22, "bold"),
                bg="#174a91",
                fg="#53e2ff"
            )
            value.pack()

            self.stat_labels[key] = value

        # Main content

        content = tk.Frame(self.root, bg="#101827")
        content.pack(fill="both", expand=True, padx=20, pady=10)

        self.create_form(content)
        self.create_scene_list(content)

        # Rehearsal controls

        self.create_rehearsal_panel()

    # ---------------- SCENE FORM ----------------

    def create_form(self, parent):

        panel = tk.Frame(parent, bg="#174b88", width=330)
        panel.pack(side="left", fill="y", padx=(0, 12))
        panel.pack_propagate(False)

        tk.Label(
            panel,
            text="SCENE DETAILS",
            font=("Arial", 15, "bold"),
            bg="#174b88",
            fg="white"
        ).pack(anchor="w", padx=15, pady=15)

        self.entries = {}

        fields = [
            ("Scene Name", "name"),
            ("Act Number", "act"),
            ("Performers", "performers"),
            ("Duration (minutes)", "duration")
        ]

        for label, key in fields:

            tk.Label(
                panel,
                text=label,
                bg="#174b88",
                fg="white",
                font=("Arial", 10, "bold")
            ).pack(anchor="w", padx=15, pady=(7, 3))

            entry = tk.Entry(
                panel,
                font=("Arial", 11),
                bg="#edf5ff",
                fg="#10243c",
                relief="flat"
            )
            entry.pack(fill="x", padx=15, ipady=7)

            self.entries[key] = entry

        tk.Label(
            panel,
            text="Rehearsal Status",
            bg="#174b88",
            fg="white",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", padx=15, pady=(10, 3))

        self.status_var = tk.StringVar(value="Pending")

        self.status_box = ttk.Combobox(
            panel,
            textvariable=self.status_var,
            values=["Pending", "Rehearsing", "Completed"],
            state="readonly"
        )
        self.status_box.pack(fill="x", padx=15, ipady=5)

        tk.Label(
            panel,
            text="Scene Notes",
            bg="#174b88",
            fg="white",
            font=("Arial", 10, "bold")
        ).pack(anchor="w", padx=15, pady=(10, 3))

        self.notes = tk.Text(
            panel,
            height=5,
            font=("Arial", 10),
            bg="#edf5ff",
            fg="#10243c",
            wrap="word"
        )
        self.notes.pack(fill="x", padx=15)

        self.add_button(panel, "ADD SCENE", self.add_scene, "#16b8c9")
        self.add_button(panel, "UPDATE SELECTED", self.update_scene, "#168dcc")
        self.add_button(panel, "DELETE SELECTED", self.delete_scene, "#e45b66")
        self.add_button(panel, "CLEAR FIELDS", self.clear_fields, "#687b9a")

    def add_button(self, parent, text, command, color):

        tk.Button(
            parent,
            text=text,
            command=command,
            bg=color,
            fg="white",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            pady=9
        ).pack(fill="x", padx=15, pady=5)

    # ---------------- SCENE INVENTORY ----------------

    def create_scene_list(self, parent):

        panel = tk.Frame(parent, bg="#142e50")
        panel.pack(side="left", fill="both", expand=True)

        tk.Label(
            panel,
            text="REHEARSAL SCENE INVENTORY",
            font=("Arial", 15, "bold"),
            bg="#142e50",
            fg="white"
        ).pack(anchor="w", padx=12, pady=12)

        columns = (
            "ID",
            "Scene",
            "Act",
            "Performers",
            "Duration",
            "Status"
        )

        self.tree = ttk.Treeview(
            panel,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        widths = [45, 150, 55, 160, 75, 100]

        for col, width in zip(columns, widths):
            self.tree.heading(col, text=col.upper())
            self.tree.column(
                col,
                width=width,
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            panel,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0),
            pady=10
        )

        scrollbar.pack(side="right", fill="y", pady=10)

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.on_select
        )

        self.tree.bind(
            "<Double-1>",
            self.on_select
        )

    # ---------------- REHEARSAL PANEL ----------------

    def create_rehearsal_panel(self):

        panel = tk.Frame(
            self.root,
            bg="#173d70",
            padx=15,
            pady=12
        )
        panel.pack(fill="x", padx=20, pady=(0, 15))

        tk.Label(
            panel,
            text="REHEARSAL LOOP CONTROLS",
            font=("Arial", 14, "bold"),
            bg="#173d70",
            fg="white"
        ).pack(anchor="w")

        self.current_scene_label = tk.Label(
            panel,
            text="Current Scene: None",
            font=("Arial", 12, "bold"),
            bg="#173d70",
            fg="#57ddff"
        )
        self.current_scene_label.pack(anchor="w", pady=5)

        self.timer_label = tk.Label(
            panel,
            text="00:00",
            font=("Arial", 26, "bold"),
            bg="#173d70",
            fg="white"
        )
        self.timer_label.pack(pady=5)

        controls = tk.Frame(panel, bg="#173d70")
        controls.pack(pady=8)

        buttons = [
            ("START LOOP", self.start_loop, "#13a88e"),
            ("NEXT SCENE", self.next_scene, "#178fc8"),
            ("STOP LOOP", self.stop_loop, "#d74e62"),
            ("RESET TIMER", self.reset_timer, "#657c9e")
        ]

        for label, command, color in buttons:
            tk.Button(
                controls,
                text=label,
                command=command,
                bg=color,
                fg="white",
                font=("Arial", 9, "bold"),
                relief="flat",
                padx=15,
                pady=9
            ).pack(side="left", padx=5)

        tk.Checkbutton(
            panel,
            text="Automatically repeat all scenes",
            variable=self.loop_enabled,
            bg="#173d70",
            fg="white",
            selectcolor="#173d70",
            activebackground="#173d70",
            activeforeground="white"
        ).pack(anchor="w")

        self.progress_label = tk.Label(
            panel,
            text="Rehearsal Progress: 0 / 0",
            font=("Arial", 10),
            bg="#173d70",
            fg="#c7e5ff"
        )
        self.progress_label.pack(anchor="w", pady=5)

        self.app_status = tk.Label(
            self.root,
            text="Status: Ready",
            bg="#101827",
            fg="#59d6b5",
            font=("Arial", 10, "bold")
        )
        self.app_status.pack(anchor="w", padx=25, pady=(0, 5))

    # ---------------- VALIDATION ----------------

    def get_form_data(self):

        name = self.entries["name"].get().strip()
        act = self.entries["act"].get().strip()
        performers = self.entries["performers"].get().strip()
        duration = self.entries["duration"].get().strip()
        status = self.status_var.get()
        notes = self.notes.get("1.0", "end").strip()

        if not name or not act or not performers or not duration:
            messagebox.showwarning(
                "Missing Information",
                "Please complete all required fields."
            )
            return None

        try:
            act_number = int(act)
            duration_number = int(duration)

            if act_number < 1 or duration_number < 1:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Act number and duration must be positive whole numbers."
            )
            return None

        return {
            "name": name,
            "act": act_number,
            "performers": performers,
            "duration": duration_number,
            "status": status,
            "notes": notes
        }

    # ---------------- CRUD OPERATIONS ----------------

    def add_scene(self):

        data = self.get_form_data()

        if data is None:
            return

        data["id"] = self.next_id
        data["created_at"] = datetime.now().isoformat(
            timespec="seconds"
        )

        self.scenes.append(data)
        self.next_id += 1

        self.save_data()
        self.refresh_all()
        self.clear_fields()

        self.app_status.config(text="Status: Scene added successfully")

    def update_scene(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Select Scene",
                "Please select a scene to update."
            )
            return

        data = self.get_form_data()

        if data is None:
            return

        for scene in self.scenes:
            if scene["id"] == self.selected_id:
                scene.update(data)
                break

        self.save_data()
        self.refresh_all()
        self.app_status.config(text="Status: Scene updated successfully")

    def delete_scene(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Select Scene",
                "Please select a scene to delete."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this scene?"
        )

        if not confirm:
            return

        self.scenes = [
            scene for scene in self.scenes
            if scene["id"] != self.selected_id
        ]

        self.selected_id = None
        self.stop_loop()
        self.save_data()
        self.clear_fields()
        self.refresh_all()

        self.app_status.config(text="Status: Scene deleted")

    def clear_fields(self):

        for entry in self.entries.values():
            entry.delete(0, "end")

        self.status_var.set("Pending")
        self.notes.delete("1.0", "end")
        self.selected_id = None

        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def on_select(self, event=None):

        selection = self.tree.selection()

        if not selection:
            return

        values = self.tree.item(selection[0], "values")
        scene_id = int(values[0])

        self.selected_id = scene_id

        scene = next(
            (s for s in self.scenes if s["id"] == scene_id),
            None
        )

        if scene is None:
            return

        self.entries["name"].delete(0, "end")
        self.entries["name"].insert(0, scene["name"])

        self.entries["act"].delete(0, "end")
        self.entries["act"].insert(0, str(scene["act"]))

        self.entries["performers"].delete(0, "end")
        self.entries["performers"].insert(0, scene["performers"])

        self.entries["duration"].delete(0, "end")
        self.entries["duration"].insert(0, str(scene["duration"]))

        self.status_var.set(scene["status"])

        self.notes.delete("1.0", "end")
        self.notes.insert("1.0", scene.get("notes", ""))

    # ---------------- REFRESH ----------------

    def refresh_all(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for scene in self.scenes:

            self.tree.insert(
                "",
                "end",
                values=(
                    scene["id"],
                    scene["name"],
                    scene["act"],
                    scene["performers"],
                    str(scene["duration"]) + " min",
                    scene["status"]
                )
            )

        total = len(self.scenes)

        self.stat_labels["total"].config(text=str(total))

        for status in ["Pending", "Rehearsing", "Completed"]:
            count = sum(
                1 for s in self.scenes
                if s["status"] == status
            )

            self.stat_labels[status.lower()].config(
                text=str(count)
            )

        self.progress_label.config(
            text=f"Rehearsal Progress: {sum(1 for s in self.scenes if s['status'] == 'Completed')} / {total} completed"
        )

    # ---------------- REHEARSAL LOOP ----------------

    def start_loop(self):

        if not self.scenes:
            messagebox.showwarning(
                "No Scenes",
                "Add at least one scene before starting the rehearsal."
            )
            return

        self.stop_loop()

        self.loop_running = True
        self.loop_index = 0

        if self.selected_id is not None:
            for index, scene in enumerate(self.scenes):
                if scene["id"] == self.selected_id:
                    self.loop_index = index
                    break

        self.begin_current_scene()

    def begin_current_scene(self):

        if not self.loop_running:
            return

        if not self.scenes:
            self.stop_loop()
            return

        if self.loop_index >= len(self.scenes):

            if self.loop_enabled.get():
                self.loop_index = 0
            else:
                self.stop_loop()
                messagebox.showinfo(
                    "Rehearsal Complete",
                    "All scenes have been rehearsed."
                )
                return

        scene = self.scenes[self.loop_index]

        self.remaining_seconds = scene["duration"] * 60

        self.current_scene_label.config(
            text=f"Current Scene: {scene['name']} | Act {scene['act']}"
        )

        self.select_scene_in_table(scene["id"])

        if scene["status"] != "Completed":
            scene["status"] = "Rehearsing"

        self.save_data()
        self.refresh_all()
        self.countdown()

    def countdown(self):

        if not self.loop_running:
            return

        minutes = self.remaining_seconds // 60
        seconds = self.remaining_seconds % 60

        self.timer_label.config(
            text=f"{minutes:02d}:{seconds:02d}"
        )

        if self.remaining_seconds <= 0:

            self.timer_label.config(text="00:00")
            self.app_status.config(
                text="Status: Scene time completed"
            )

            self.next_scene()
            return

        self.remaining_seconds -= 1

        self.timer_job = self.root.after(
            1000,
            self.countdown
        )

    def next_scene(self):

        if not self.loop_running:
            if self.scenes:
                messagebox.showinfo(
                    "Rehearsal",
                    "Click START LOOP to begin rehearsing."
                )
            return

        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

        if self.scenes:
            current = self.scenes[self.loop_index]

            current["status"] = "Completed"
            self.save_data()
            self.refresh_all()

        self.loop_index += 1
        self.begin_current_scene()

    def stop_loop(self):

        self.loop_running = False

        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

        self.app_status.config(text="Status: Rehearsal stopped")

    def reset_timer(self):

        self.stop_loop()

        self.remaining_seconds = 0
        self.timer_label.config(text="00:00")
        self.current_scene_label.config(
            text="Current Scene: None"
        )

        self.app_status.config(text="Status: Timer reset")

    def select_scene_in_table(self, scene_id):

        for item in self.tree.get_children():

            values = self.tree.item(item, "values")

            if int(values[0]) == scene_id:
                self.tree.selection_set(item)
                self.tree.focus(item)
                self.tree.see(item)
                self.on_select()
                break

    # ---------------- DATA STORAGE ----------------

    def save_data(self):

        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump(
                    {
                        "next_id": self.next_id,
                        "scenes": self.scenes
                    },
                    file,
                    indent=4
                )

        except OSError as error:
            messagebox.showerror(
                "Save Error",
                f"Could not save scene data:\n{error}"
            )

    def load_data(self):

        if not os.path.exists(DATA_FILE):
            return

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.scenes = data.get("scenes", [])

            self.next_id = max(
                int(data.get("next_id", 1)),
                max(
                    (int(s["id"]) for s in self.scenes),
                    default=0
                ) + 1
            )

        except (OSError, json.JSONDecodeError, ValueError, KeyError) as error:
            messagebox.showerror(
                "Load Error",
                f"Could not load saved scene data:\n{error}"
            )

            self.scenes = []
            self.next_id = 1

    # ---------------- EXIT ----------------

    def close_app(self):

        self.stop_loop()
        self.save_data()
        self.root.destroy()


if __name__ == "__main__":

    root = tk.Tk()
    app = RehearsalSceneApp(root)
    root.mainloop()
