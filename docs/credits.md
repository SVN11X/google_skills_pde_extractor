# Credits

Third-party assets and code used in this repository.

## lab_guide (Rust app)

Crates, resolved in `lab_guide/Cargo.lock`:

- `eframe` and `egui` family (egui, epaint, egui-winit, egui-wgpu and others). Authors: Emil Ernerfeldt and Rerun Technologies. License: MIT OR Apache-2.0. https://github.com/emilk/egui
- `serde` and `serde_json`. Authors: David Tolnay and Erick Tryzelaar. License: MIT OR Apache-2.0.

Fonts embedded in the binary by `epaint_default_fonts` 0.38.1 (crate license: (MIT OR Apache-2.0) AND OFL-1.1 AND Ubuntu-font-1.0):

| Font | Source | License |
|---|---|---|
| Hack Regular (monospace) | Source Foundry, https://github.com/source-foundry/Hack, based on Bitstream Vera and DejaVu | MIT, with the Bitstream Vera License for the Vera parts |
| Ubuntu Light (proportional) | Canonical, https://design.ubuntu.com/font | Ubuntu Font Licence 1.0 |
| Noto Emoji Regular | Google, https://github.com/googlefonts/noto-emoji | SIL Open Font License 1.1 |
| egui-icons, a subset of emoji-icon-font | John Slegers, https://github.com/jslegers/emoji-icon-font | MIT |

The license texts ship inside the `epaint_default_fonts` crate under `fonts/`.
