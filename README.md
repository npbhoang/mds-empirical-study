# Modeling Access Control is Worth it!

This Git repository contains the artifacts of the manuscript "Modeling Access Control is Worth it!".

Authors:
  - DAVID BASIN, ETH Zurich, Switzerland.
  - JUAN GUARNIZO, ZHAW, Switzerland.
  - SRDAN KRSTIC, ETH Zurich, Switzerland.
  - HOANG NGUYEN, ETH Zurich, Switzerland.

## Description

The repository contains the following artifacts:
  - The relevant training materials offered in the Security Engineering course at ETH Zurich.
    - [Lab assignment 1: Flask tutorial (Part 1) - Thoughts Application: Basic functionalities](./training-materials/lab-assignment1).
    - [Lab assignment 2: Flask tutorial (Part 2) - Thoughts Application: Authentication](./training-materials/lab-assignment2).
    - [Lab assignment 3: Flask tutorial (Part 3) - Thoughts Application: Authorization](./training-materials/lab-assignment3).
    - [Exercise assignment 4: Object Constraint Language](./training-materials/exercise-assignment4).
    - [Lab assignment 5: ActionGUI - Thoughts Application](./training-materials/lab-assignment5).
    - [Lab assignment 6: ActionGUI - MessageBoard Application](./training-materials/lab-assignment6).
  - The project description:
    - [Phase I & II: Project description](./project/description/initial-desc.pdf).
    - [Phase IV: Changed project description](./project/description/evolution-desc.pdf).
  - The baseline implementation of the ActionGUI and Flask application.
    - Phase I & II ActionGUI baseline implementation: [description](./project/baseline-impl/PhaseI-II/ActionGUI/README.md), and [code](./project/baseline-impl/PhaseI-II/ActionGUI).
    - Phase I & II Flask baseline implementation: [description](./project/baseline-impl/PhaseI-II/Flask/README.md), and [code](./project/baseline-impl/PhaseI-II/Flask).
    - Phase IV ActionGUI baseline implementation: [description](./project/baseline-impl/PhaseIV/ActionGUI/README.md), and [code](./project/baseline-impl/PhaseIV/ActionGUI).
    - Phase IV Flask baseline implementation: [description](./project/baseline-impl/PhaseIV/Flask/README.md), and [code](./project/baseline-impl/PhaseIV/Flask).   
  - The collection of unit test cases used in both 2022 (manually defined) and 2023 (automatically generated) edition to assess the security of the implementations. Furthermore, in 2022 the test cases were used to fix any implementation errors (Phase III).
    - [2022 ActionGUI test cases](./project/testcases/2022/ActionGUI).
    - [2022 Flask test cases](./project/testcases/2022/Flask).
    - [2023 ActionGUI test cases](./project/testcases/2023/ActionGUI).
    - [2023 Flask test cases](./project/testcases/2023/Flask).
  - The summary of the test cases used in the study, including their organization, testing scenarios and their assertion decisions across phases and frameworks.
    - [Test case summary](./test-summary/test-case-summary.pdf).
  - The test case generation tool. [description](https://github.com/npbhoang/test-generator/blob/main/README.md), and [code](https://github.com/npbhoang/test-generator).

## Getting the code

The test case generation tool is included as a Git submodule in `test-generator/`. Clone with:

```
git clone --recurse-submodules https://github.com/npbhoang/mds-empirical-study.git
```

If you already cloned without it, run `git submodule update --init` inside the repository.

## Basic Requirements

### Hardware Requirements

No specific hardware requirements.

### Software Requirements

Docker is required to run the ActionGUI and Flask application containers.
