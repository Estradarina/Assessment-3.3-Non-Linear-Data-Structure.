# Assessment 3.3 – Non-Linear Data Structure

This project uses the seven letters of **ESTRADA**.

## Files
- `binary_tree.py` – binary tree traversal: BFS, Preorder, Inorder, Postorder.
- `graph.py` – graph traversal: BFS and DFS.
- `Assessment_3_3_ESTRADA_Algorithms.docx` – written algorithms and expected results.

## Run
Use Python 3:
```bash
python binary_tree.py
python graph.py
```
When prompted, press Enter to use ESTRADA or enter another seven-letter last name.

## Binary tree arrangement
```text
        E
      /   \
     S     T
    / \   / \
   R   A D   A
```

## Graph connections
E-S, E-T, S-R, S-A1, T-D, T-A2, R-D, A1-D.
The two A letters are separate vertices.

## Expected output for ESTRADA
Binary tree:
- BFS: E -> S -> T -> R -> A -> D -> A
- Preorder: E -> S -> R -> A -> T -> D -> A
- Inorder: R -> S -> A -> E -> D -> T -> A
- Postorder: R -> A -> S -> D -> A -> T -> E

Graph:
- BFS: E -> S -> T -> R -> A -> D -> A
- DFS: E -> S -> R -> D -> T -> A -> A
