# 3D Engine

A small 3D rendering engine written from scratch in Python with Pygame. This project explores the mathematics and basic rendering steps behind 3D graphics.

## Features

- Custom Vector2, Vector3 and Vector4 classes.
- Custom 4×4 matrix operations.
- Object translation, rotation and scaling.
- Camera transformations and perspective projection.
- View-frustum clipping against six planes.
- Back-face culling.
- Basic directional lighting.
- Triangle rasterization with a Z-buffer.

## Controls

- **W / S** — move the camera vertically.
- **A / D** — move the camera horizontally.
- **Mouse** — rotate the camera.

The mouse is captured by the application while it is running.

## Technologies

- Python
- Pygame

## Project structure

- `main.py` — application loop, camera input and rendering.
- `mathEngine3D.py` — vector and matrix classes and operations.
- `objects.py` — 3D objects, camera, clipping, lighting and rasterization helpers.

## Current status

This is an experimental first version. The current demonstration renders a rotating 3D cube. Loading external `.obj` models is not implemented yet.
