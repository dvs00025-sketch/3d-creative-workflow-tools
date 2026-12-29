# 3D Creative Workflow Tools

Open-source utilities and learning resources for 3D artists, digital designers, and makers.

This project is being developed from practical 3D production experience. The goal is to reduce repetitive work and make useful workflow automation accessible to independent artists and small teams.

## What's included

### Blender Object Organizer

The first utility is a Blender Python script that:
- Renames selected objects with a user-defined prefix and sequential numbering.
- Creates a collection with a user-defined name.
- Moves the selected objects into that collection.
- Avoids overwriting an existing collection by adding a numeric suffix.

It is designed for simple scene organization. It does not modify mesh geometry.

## Getting started

1. Download or clone this repository.
2. Open Blender.
3. Switch to the **Scripting** workspace.
4. Open `tools/blender/object_organizer.py`.
5. Click **Run Script**.
6. In the 3D View, select the objects you want to organize and open the Sidebar with **N**.
7. Find the **Creative Tools** tab and use the **Object Organizer** panel.

The script uses Blender's bundled Python API and requires no additional Python packages.

## Compatibility

- Blender 3.6 LTS and Blender 4.x are the intended targets.
- The script has not yet been tested across every Blender version. Please report your Blender version with any bug report.

## Project status

Early development. Features and compatibility may change as the project is tested.

## Contributing

Bug reports, clear feature requests, documentation improvements, and tested pull requests are welcome. Please include:
- Blender version and operating system.
- Steps to reproduce a problem.
- Expected and actual behavior.

For substantial changes, open an issue first so the approach can be discussed.

## Roadmap

- [x] Initial Blender object organization utility
- [ ] Add automated tests or a repeatable manual test checklist
- [ ] Add batch export utilities with safe file-path handling
- [ ] Add more non-destructive workflow helpers based on user feedback

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
