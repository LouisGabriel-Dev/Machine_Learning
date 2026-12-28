# NumPy & Basic Linear Algebra Learning Path

This repository contains a series of hands-on exercises using **NumPy** (v2.5.5) covering fundamental array manipulation through basic linear algebra implementations from scratch.

## Recommended Learning Order

Based on concept progression and difficulty, here is the recommended order to go through the notebooks:

### 1. NumPy Basics (`basic_numpy.ipynb`)

Focuses on the core NumPy data structure (`ndarray`) and how to inspect and access its contents.

* **Array Creation:** Generating arrays using `np.arange()`, `np.zeros()`, and `np.linspace()`.
* **Attribute Inspection:** Checking dimensions (`ndim`), shape (`shape`), and data types (`dtype`).
* **Indexing & Slicing:** Accessing specific elements, modifying matrix values, and extracting specific rows or columns.

### 2. Array Operations, Broadcasting & Dot Product (`basic_linalg.ipynb`)

Focuses on vectorized computation and fundamental mathematical operations between vectors and matrices.

* **Vectorized Operations:** Converting Celsius to Fahrenheit without explicit loops.
* **Broadcasting:** Adding matrices and vectors together, including handling shape compatibility with `reshape()`.
* **Dot Product & Geometry:** Comparing a manual dot product implementation against NumPy's `@` operator, along with geometric interpretations (perpendicular and obtuse angles).
* **Matrix Multiplication:** Basic usage of the `@` operator on 2D matrices.

### 3. Linear Algebra from Scratch (`basic_linalg_part2.ipynb`)

Focuses on understanding the logic behind NumPy's mathematical functions by building them manually in pure Python.

* **Vector Norm:** Implementing a manual Euclidean norm function (`norm_manual()`) and validating it against `np.linalg.norm()`.
* **Manual Matrix Multiplication:** Building `matmul_manual()` using nested loops with shape validation, then comparing the output with NumPy's `@` operator.