<!-- SPDX-License-Identifier: MIT -->

# PITOp

PITOp (Physics-Informed Topology Optimization) is a PyTorch framework
for designing fluid passages. It combines physics-informed neural
networks with topology optimisation to determine optimal flow
geometries subject to governing equations and design constraints.

## General instructions

- Understand the existing implementation before modifying it.
- Discuss substantial changes and propose a plan before implementation.
- Keep the implementation simple, modular and readable.
- Avoid unnecessary refactoring and additional dependencies.
- Follow the existing coding style and project structure.
- Use NumPy-style docstrings and meaningful variable names. 
- Always add PARAMETERS and RETURNS in the docstrings.
- Do not modify files unless explicitly requested.

## Development principles

- Prioritise simplicity, readability and maintainability.
- Follow existing Python and PyTorch coding conventions.
- Keep neural networks, governing equations, loss functions and
  optimisation algorithms modular and independent.
- Avoid hard-coded physical parameters and hyperparameters.
- Use configuration files to define simulation and training parameters.
- Support CPU and GPU execution through device-independent implementations.
- Write clear docstrings for public classes and functions.
- Avoid unnecessary dependencies and premature abstractions.
- Discuss major architectural changes before implementing them.
- Update the documentation when introducing new functionality.

## Agents

- Use specialised agents only when explicitly requested by the user.
- Delegate narrowly defined tasks to each agent.
- Avoid duplicating work across agents.
- Request concise findings and recommendations from each agent.

## Git

- Do not commit or push changes unless explicitly requested.
- Do not modify unrelated files.