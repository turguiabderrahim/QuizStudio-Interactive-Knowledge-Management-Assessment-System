# QuizStudio: Interactive Knowledge Management & Assessment System

An elegant, modern, and highly responsive desktop application built with Python and Tkinter. This project serves as a comprehensive Question Bank Management System and an interactive Quiz Assessment tool featuring dynamic state tracking and an instant Dark/Light theme engine.

Developed as a university project to showcase GUI design principles, file I/O operations, local data parsing, and stateful event management in Python.

---

## 🚀 Key Features

* **Dual-Operational Architecture:**
  * **Management Mode:** A complete CRUD-like input interface allowing users to dynamically compile questions with up to 5 optional answers and flag correct choices.
  * **Quiz Mode:** An interactive, scrollable exam ecosystem that dynamically loops through your custom text dataset and grades responses.
* **Modern UI Elements:** Replaces the standard legacy Tkinter appearance with flat design methodologies, padding simulation, responsive container layouts, and interactive hover feedback.
* **Dynamic Theme Switcher:** Features a real-time global theme engine allowing instant toggling between **Light Mode** and **Dark Mode** on any screen without discarding user inputs or resetting active app states.
* **Resilient Data Handler:** Saves files to a structured text database using local delimiters (`|` and `;`) along with native UTF-8 encoding support to prevent symbol corruption.
* **Input Validation Safeguards:** Includes automated warning prompts protecting against blank questions, missing answers, or unselected "correct option" markers.

---

## 🎨 Theme Overview

| Theme | Background | Primary Accent | Accent Intent |
| :--- | :--- | :--- | :--- |
| **Light Mode** | `#f8f9fa` (Off-white) | `#4f46e5` (Indigo) | Minimalist, clean, high-contrast |
| **Dark Mode** | `#0f172a` (Slate 900) | `#6366f1` (Soft Indigo) | Low-fatigue, modern night profile |

---

## 🛠️ Tech Stack & Architecture

* **Programming Language:** Python 3.x
* **GUI Engine:** Built entirely using standard library `tkinter` (No heavy third-party dependencies required).
* **Data Storage:** Flat-file system (`questions.txt`) structured through custom multi-layer parsing.