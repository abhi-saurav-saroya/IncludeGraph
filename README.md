# IncludeGraph

<h1 align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=34&pause=1000&color=ffffff&center=true&vCenter=true&width=850&lines=IncludeGraph;C%2B%2B+Dependency+Analysis+Tool;Understand+Your+Project's+Include+Structure" alt="IncludeGraph"/>
</h1>

<p align="center"><i>Explore, analyze, and understand C/C++ include dependencies.</i></p>

---

**IncludeGraph** is a C/C++ dependency analysis tool built with **Python** that discovers source and header files, extracts `#include` directives, resolves include relationships, and constructs dependency graphs.

It provides an intuitive command-line interface for exploring project dependencies, identifying dependent files, and understanding the overall structure of a C/C++ codebase.

---

<p align="center">
  <img src="https://img.shields.io/badge/Language-Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Language-C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white" alt="C++"/>
  <img src="https://img.shields.io/badge/Interface-CLI-181717?style=for-the-badge&logo=windows-terminal&logoColor=white" alt="CLI"/>
  <img src="https://img.shields.io/badge/Build-Setuptools-3775A9?style=for-the-badge&logo=python&logoColor=white" alt="Setuptools"/>
  <img src="https://img.shields.io/badge/License-MIT-success?style=for-the-badge" alt="MIT License"/>
</p>

# Features

### Dependency Analysis
- Discover C++ source and header files.
- Extract and resolve `#include` directives.
- Build project dependency graphs.
- Identify direct and transitive dependencies.
- Identify direct and transitive dependents.

### Graph Analysis
- Detect circular dependencies.
- Identify unresolved includes.
- Validate dependency graph structure.
- Generate dependency statistics.

### Command-Line Interface
- Analyze complete project dependency graphs.
- Display project statistics.
- Inspect dependencies of individual files.
- Identify files depending on a particular file.


# Installation & Setup

### Prerequisites

- Python 3.9 or later.
- Git.
- pip.

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/IncludeGraph.git
cd IncludeGraph
```

### Create a Virtual Environment (Recommended)

**Windows**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install IncludeGraph

```bash
pip install .
```

# Usage

IncludeGraph provides four CLI commands.

### 1. Analyze a Project

Build and display the dependency graph of a C++ project.

```bash
includegraph analyze ./MyProject
```

### 2. Project Statistics

Display dependency statistics for the project.

```bash
includegraph stats ./MyProject
```

### 3. Dependencies

Display the direct and transitive dependencies of a target file.

```bash
includegraph dependencies ./MyProject src/main.cpp
```

### 4. Dependents

Identify files that directly or indirectly depend on a target file.

```bash
includegraph dependents ./MyProject include/board.hpp
```

### Command Help

```bash
includegraph --help
```

# Project Architecture

The project follows a modular architecture that separates dependency analysis logic from the command-line interface.

```text
IncludeGraph/
│
├── includegraph/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── discovery.py
│   ├── parser.py
│   ├── resolver.py
│   ├── graph.py
│   ├── analysis.py
│   ├── statistics.py
│   ├── reporting.py
│   ├── cycles.py
│   ├── validation.py
│   └── helper.py
│
├── tests/
├── benchmarks/
│
├── pyproject.toml
├── LICENSE
└── README.md
```

# Tech Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Analyzed Language | C/C++ |
| Command-Line Interface | argparse |
| Path Handling | pathlib |
| Package Building | setuptools |
| Testing | unittest |
| Version Control | Git & GitHub |


# License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

<p align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=3776AB&height=100&section=footer" alt="Footer"/>

<p align="center">Explore Dependencies. Understand Your Codebase.

*Making C++ project structures easier to understand, one dependency at a time.*</p>

---

**⭐ If you find IncludeGraph useful, consider giving the project a star!**

</p>