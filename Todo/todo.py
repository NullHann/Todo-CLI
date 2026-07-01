#!/usr/bin/env python3
"""
Todo CLI - Aplikasi to-do list sederhana yang jalan di terminal.
Data disimpan dalam file JSON (tasks.json) di folder yang sama.
"""

import json
import os
import sys
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def add_task(description):
    tasks = load_tasks()
    task = {
        "id": (max([t["id"] for t in tasks]) + 1) if tasks else 1,
        "description": description,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f'Task ditambahkan: "{description}" (id: {task["id"]})')


def list_tasks(show_all=True):
    tasks = load_tasks()
    if not tasks:
        print("Belum ada task. Tambahkan dengan: python3 todo.py add \"Nama task\"")
        return

    print(f"{'ID':<4}{'Status':<10}{'Task':<40}{'Dibuat'}")
    print("-" * 70)
    for t in tasks:
        status = "[x] Done" if t["done"] else "[ ] Todo"
        print(f"{t['id']:<4}{status:<10}{t['description']:<40}{t['created_at']}")


def complete_task(task_id):
    tasks = load_tasks()
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f'Task {task_id} ditandai selesai: "{t["description"]}"')
            return
    print(f"Task dengan id {task_id} tidak ditemukan.")


def delete_task(task_id):
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print(f"Task dengan id {task_id} tidak ditemukan.")
        return
    save_tasks(new_tasks)
    print(f"Task {task_id} dihapus.")


def print_help():
    print("""
Todo CLI - Kelola daftar tugasmu langsung dari terminal

Cara pakai:
  python3 todo.py add "Deskripsi task"     Tambah task baru
  python3 todo.py list                     Lihat semua task
  python3 todo.py done <id>                Tandai task selesai
  python3 todo.py delete <id>              Hapus task
  python3 todo.py help                     Tampilkan bantuan ini
""")


def main():
    args = sys.argv[1:]

    if not args or args[0] == "help":
        print_help()
        return

    command = args[0]

    if command == "add":
        if len(args) < 2:
            print('Error: tulis deskripsi task. Contoh: python3 todo.py add "Belajar Python"')
            return
        add_task(" ".join(args[1:]))

    elif command == "list":
        list_tasks()

    elif command == "done":
        if len(args) < 2 or not args[1].isdigit():
            print("Error: masukkan id task yang valid. Contoh: python3 todo.py done 1")
            return
        complete_task(int(args[1]))

    elif command == "delete":
        if len(args) < 2 or not args[1].isdigit():
            print("Error: masukkan id task yang valid. Contoh: python3 todo.py delete 1")
            return
        delete_task(int(args[1]))

    else:
        print(f"Perintah tidak dikenal: {command}")
        print_help()


if __name__ == "__main__":
    main()
