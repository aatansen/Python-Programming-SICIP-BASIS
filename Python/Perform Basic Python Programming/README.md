# Perform Basic Python Programming

## 1. Basic Concepts of Python Programming

### 1.1 History and Importance of Python

- Python was created by **Guido van Rossum**.
- Development began in the late 1980s, and the first public release was in **1991**.
- The name comes from the comedy group **Monty Python**, not from the snake.
- Python 2 was released in 2000. Python 3 was released in 2008, and Python 2
  reached end-of-life in 2020.
- Python is important because it is readable, beginner-friendly, cross-platform,
  open source, and supported by a very large community and ecosystem.

### 1.2 Application Fields of Python

- **Web development** — Django, Flask, FastAPI
- **Data analysis** — pandas, NumPy, Matplotlib
- **Artificial intelligence and machine learning** — scikit-learn, TensorFlow, PyTorch
- **Automation and scripting** — file handling, web scraping, task automation
- **Software testing and DevOps** — test automation, deployment scripts
- **Desktop applications** — Tkinter, PyQt
- **Game development** — Pygame
- **Education and research** — simple syntax for learning and experiments
- **Internet of Things and embedded systems** — MicroPython, Raspberry Pi
- **Cybersecurity** — security tooling and scripting

### 1.3 Compilers vs Interpreters

| Compiler | Interpreter |
| --- | --- |
| Translates the whole program before execution | Translates and executes code step by step |
| Reports errors after compilation | Stops when it reaches an error |
| Usually produces faster-running programs | Usually starts faster but runs slower |
| Produces a platform-specific executable | Needs the interpreter to run |
| Examples: C, C++, Rust | Examples: Python, JavaScript, Ruby |

Python is generally described as an **interpreted language**. In CPython, source
code is first compiled into bytecode, and the Python Virtual Machine executes
that bytecode. This is a hybrid process, but the everyday workflow feels
interpreted because code can be run immediately.

### 1.4 Key Features of Python

- Easy to read and learn
- Interpreted and interactive
- Dynamically typed
- Object-oriented and functional
- Cross-platform
- Large standard library
- Open source
- Extensible with third-party packages
- Automatic memory management
- Strong community support

### 1.5 Python and Python Code

**Python** is both a programming language and the interpreter/runtime that runs
it. **Python code** is a set of instructions written in Python syntax, usually in
a `.py` file or a notebook cell.

```python
print("Hello, Python!")
```

Python reads the code from top to bottom, uses indentation to define blocks, and
executes each statement. With CPython, the source code is converted to bytecode
before the Python Virtual Machine runs it.

## 2. Install and Configure Python Environment

### 2.1 Python Installation Methods

- **Windows**
  - Download the installer from [python.org](https://www.python.org/downloads/).
  - During installation, enable **Add Python to PATH**.
  - Python can also be installed from the Microsoft Store or with `winget`.
- **macOS**
  - Use the official installer from python.org.
  - Or use Homebrew: `brew install python`
- **Linux**
  - Debian/Ubuntu: `sudo apt install python3 python3-pip`
  - Fedora: `sudo dnf install python3 python3-pip`
  - Arch: `sudo pacman -S python python-pip`

Verify the installation:

```bash
python --version
python3 --version
```

### 2.2 Environment Variables and PATH

The `PATH` environment variable tells the terminal where to find programs such
 as `python` and `pip`.

Check the active interpreter:

```bash
# Windows
where python
where pip

# macOS / Linux
which python3
which pip3
```

If Python is not found, add its installation directory and its `Scripts`
directory to `PATH`. On Windows, use **Environment Variables** in System
Properties. On macOS/Linux, update the shell profile such as `.bashrc` or
`.zshrc`. Avoid having several conflicting Python installations on `PATH`.

### 2.3 Install and Manage Packages with pip

```bash
python -m pip --version
python -m pip install requests
python -m pip list
python -m pip show requests
python -m pip uninstall requests
```

Save and restore dependencies:

```bash
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

Using `python -m pip` helps ensure that packages are installed for the same
interpreter that runs the program.

### 2.4 Virtual Environments and Dependency Conflicts

A virtual environment keeps each project's packages separate. This prevents one
project from breaking another project that needs a different package version.

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

python -m pip install requests
deactivate
```

To resolve dependency conflicts:

- Read the error message and identify the conflicting packages.
- Install packages inside a project-specific virtual environment.
- Pin compatible versions in `requirements.txt`.
- Use `python -m pip check` to find broken dependencies.
- Recreate the environment if it becomes inconsistent.

### 2.5 Install Python IDEs and Text Editors

Common choices include:

- **IDLE** — included with Python
- **VS Code** — install the Python extension
- **PyCharm** — full Python IDE
- **JupyterLab** — notebook-based environment
- **Sublime Text** or **Notepad++** — lightweight editors

After installation, select the correct Python interpreter in the editor and run
or debug a small script to confirm that everything works.

### 2.6 Update Python and Keep It Compatible

```bash
python --version
python -m pip install --upgrade pip
python -m pip list --outdated
```

Install newer Python releases from the official source, then test existing
projects before replacing an older version. Update packages carefully, use
virtual environments, and read release notes for security fixes and breaking
changes. Do not upgrade every global package without checking compatibility.

## 3. Install and Use Anaconda

### 3.1 Install Anaconda

- Download Anaconda from [anaconda.com](https://www.anaconda.com/download) for
  the operating system being used.
- Run the installer and follow the on-screen instructions.
- Use **Anaconda Prompt** if the `conda` command is not available in the normal
  terminal.
- Verify the installation:

```bash
conda --version
conda info
```

Anaconda includes Python, `conda`, Jupyter tools, and many data science packages.

### 3.2 Start and Configure JupyterLab

```bash
jupyter lab
```

JupyterLab opens in the browser and provides notebooks, terminals, file browsing,
and an interactive Python environment. Create a notebook, select the correct
kernel, and use Markdown cells for documentation and code cells for execution.

### 3.3 Write and Execute Python Programs

Python programs can be run in several ways:

```bash
python script.py
```

They can also be executed with the **Run** button in an IDE or with `Shift+Enter`
inside a Jupyter notebook cell. Always confirm that the selected interpreter or
kernel belongs to the environment where the required packages are installed.

### 3.4 Troubleshoot Common IDE Issues

- **`python` is not recognized** — check `PATH` or use the full interpreter path.
- **Wrong Python version** — select the correct interpreter in the IDE.
- **`ModuleNotFoundError`** — install the package in the active environment.
- **`pip` is not recognized** — use `python -m pip` instead.
- **Jupyter kernel is missing** — install `ipykernel` and register the kernel.
- **Permission errors** — avoid global installs; use a virtual environment.
- **Indentation errors** — use consistent spaces, preferably four spaces.
- **Extension or debugger problems** — update the IDE and its Python extension.

### 3.5 Package Management in IDEs, Jupyter Notebook, and Google Colab

Package managers install extra Python libraries. These commands are typed in a
terminal or a notebook cell, not inside a Python file.

```bash
pip install requests
conda install requests
```

- `pip` is Python's standard package installer.
- `conda` manages packages and environments in Anaconda.
- In Jupyter Notebook, use `%pip install requests`.
- In Google Colab, use `!pip install requests`.

### 3.6 Jupyter Notebook Features

- Markdown cells hold notes, headings, and explanations.
- Code cells run Python code.
- Press `Shift + Enter` to run a cell.
- Output and plots appear below the code cell.
- Use `%pip install <package>` to install a package inside a notebook.

### 3.7 Anaconda Navigator

- Anaconda Navigator is a desktop application for managing Python environments.
- Use **Environments** to create, activate, and remove environments.
- Use **Home** to launch Jupyter Notebook and other tools.
- Each environment keeps its own packages and Python version.
- Use the environment's terminal for `conda install` commands.

## Practice Files

### Python Basics

1. [Basic Script](1.%20Basic%20Script.py)
2. [Indentation](2.%20Indentation.py)
3. [Comments](3.%20Comments.py)
4. [Variable Names](4.%20Variable%20Names.py)
5. [Data Types and Typecasting](5.%20Data%20Types%20and%20Typecasting.py)
6. [Operator Precedence](6.%20Operator%20Precedence.py)
7. [Boolean Expressions](7.%20Boolean%20Expressions.py)
8. [Error Handling](8.%20Error%20Handling.py)

### Strings

9. [String Slicing](9.%20String%20Slicing.py)
10. [String Concatenation and Formatting](10.%20String%20Concatenation%20and%20Formatting.py)
11. [Escape Characters](11.%20Escape%20Characters.py)
12. [String Methods](12.%20String%20Methods.py)

### Conditions and Loops

13. [If Else](13.%20If%20Else.py)
14. [Match Case](14.%20Match%20Case.py)
15. [Loops](15.%20Loops.py)
16. [Break Continue Pass](16.%20Break%20Continue%20Pass.py)
17. [Nested Loops](17.%20Nested%20Loops.py)
18. [Logical Operators](18.%20Logical%20Operators.py)
19. [Infinite Loop](19.%20Infinite%20Loop.py)

### Collections

20. [Collections](20.%20Collections.py)
21. [List Tuple Set Difference](21.%20List%20Tuple%20Set%20Difference.py)
22. [Comprehensions](22.%20Comprehensions.py)
23. [Frozenset](23.%20Frozenset.py)
24. [Set Methods](24.%20Set%20Methods.py)
25. [List Operations](25.%20List%20Operations.py)
26. [Tuple Operations](26.%20Tuple%20Operations.py)
27. [Set Operations](27.%20Set%20Operations.py)
28. [Dictionary Operations](28.%20Dictionary%20Operations.py)

### Functions

29. [Function Parameters](29.%20Function%20Parameters.py)
30. [Call Function](30.%20Call%20Function.py)
31. [Return Value](31.%20Return%20Value.py)
32. [Arbitrary Arguments](32.%20Arbitrary%20Arguments.py)
33. [Keyword Arguments](33.%20Keyword%20Arguments.py)
34. [Recursion](34.%20Recursion.py)
35. [Lambda Function](35.%20Lambda%20Function.py)
36. [Default Parameters](36.%20Default%20Parameters.py)
37. [Variable Scope](37.%20Variable%20Scope.py)
