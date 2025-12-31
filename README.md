# RPG Survival Engine (Pygame)

A minimal, from-scratch 2D RPG / survival engine built using Python and Pygame.  
The project focuses on clean architecture, performance, and scalability rather than visuals.

This is not a demo project — it is a foundation for building a full survival or RPG game.

---

## Features

- Infinite procedural world using chunk-based generation
- Tile-based terrain with smoothing
- Camera that follows the player with smooth interpolation
- Hold-to-move input (continuous movement)
- Time-based player speed control (frame-rate independent)
- Renders only visible tiles for performance
- Designed to scale to biomes, entities, combat, and saving

---

## Controls

- W / A / S / D — Move player
- Close window — Quit game

Movement is tile-based and continues while holding a key.

---

## How It Works (High Level)

- The world is divided into square chunks
- Chunks are generated on demand as the player moves
- Only tiles visible on screen are rendered
- The player stays centered while the camera moves smoothly
- Player movement speed is controlled using delta time, not FPS

---

## Configuration

Important constants are defined at the top of the script:

- `TILE_SIZE` — Size of each tile in pixels
- `CHUNK_SIZE` — Number of tiles per chunk
- `PLAYER_SPEED` — Tiles moved per second
- `CAMERA_LERP_SPEED` — Camera smoothness
- `MAX_HEIGHT` — Terrain height variation

Adjust these to change game feel.

---

## Requirements

- Python 3.10 or newer
- Pygame 2.x