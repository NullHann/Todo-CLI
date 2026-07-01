# Todo CLI

Aplikasi to-do list sederhana yang berjalan langsung di terminal Linux. Ditulis dengan Python, tanpa dependency eksternal.

## Fitur

- Tambah task baru
- Lihat daftar semua task beserta statusnya
- Tandai task sebagai selesai
- Hapus task
- Data tersimpan otomatis di file `tasks.json`

## Cara Menjalankan

Pastikan Python 3 sudah terinstall:

```bash
python3 --version
```

Clone repo ini lalu masuk ke foldernya:

```bash
git clone https://github.com/USERNAME/todo-cli.git
cd todo-cli
```

## Cara Pakai

```bash
# Tambah task baru
python3 todo.py add "Belajar Git dan GitHub"

# Lihat semua task
python3 todo.py list

# Tandai task selesai (pakai id dari list)
python3 todo.py done 1

# Hapus task
python3 todo.py delete 1

# Lihat bantuan
python3 todo.py help
```

## Struktur Proyek

```
todo-cli/
├── todo.py       # Program utama
├── tasks.json    # Data task (dibuat otomatis, tidak di-upload ke git)
├── .gitignore
└── README.md
```

## Rencana Pengembangan

- [ ] Tambah kategori/label untuk task
- [ ] Tambah deadline dan reminder
- [ ] Filter task berdasarkan status
- [ ] Export ke CSV

## Lisensi

MIT License - bebas digunakan dan dimodifikasi.
