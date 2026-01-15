# Dataset Basics (PyTorch)

This folder documents my first hands-on implementation of a custom PyTorch `Dataset`.
The goal was not to train a model yet, but to clearly understand how raw image files
are turned into samples that can be used in a training loop.

I focused on learning the structure, data flow, and common pitfalls when building
a dataset from scratch.

---

## Core motivation

In deep learning projects, a custom `Dataset` acts as the bridge between
raw data on disk and the model training process.

By inheriting from `Dataset` and implementing `__init__`, `__getitem__`,
and `__len__`, we can control:
- how data is loaded from files
- how labels are assigned
- how samples are accessed by index

This folder records my step-by-step understanding of that process.

---

## Environment & dependencies

| Tool / Library | Purpose | Notes |
|---------------|--------|-------|
| `torch.utils.data.Dataset` | Dataset base class | Core PyTorch component |
| `PIL.Image` | Image loading | Simple and lightweight |
| `os.path` | Path handling | Used for cross-platform compatibility |
| `os.listdir` | File indexing | Reads image names from folders |

> I considered using OpenCV, but avoided it here to keep dependencies minimal.

---
```text
01-dataset-basics/
├── my_dataset.py
├── dataset_demo.py
└── dataset/
    └── train/
        ├── ants_image/
        │   ├── *.jpg
        └── bees_image/
            ├── *.jpg

- `my_dataset.py` contains the `MyData` class that inherits from `Dataset`
  and defines how images and labels are loaded.
- `dataset_demo.py` is a minimal script that loads one sample and displays it,
  mainly for debugging paths and indexing.
- `dataset/train/` follows a folder-per-class layout, where the folder name
  itself is used as the label.

Only a small subset of images is needed here. The goal is to verify correctness,
not to train a model yet.
