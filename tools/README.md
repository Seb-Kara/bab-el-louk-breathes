# Drawing tools for the lesson animations

These scripts draw the GIFs in `../lessons` with Python and Pillow. The geometry in `frames2/` and `frames/` was exported from the lesson `.gh` files in Rhino 8, so redrawing does not need Rhino. Changing the geometry itself does.

Run them from this folder:

```
pip install pillow
python render_gills.py ../lessons
python render_rest.py ../lessons
python render4.py ../lessons
python render_curves.py ../lessons/curves.png
```

The text uses Segoe UI from `C:\Windows\Fonts`; on another system, change the font path in `draw.py`.
