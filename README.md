# Wetlands, farms and urban edges

Burlington County, New Jersey · 2026

A countywide land cover map connects the developed northwest to the forest and wetland mosaics farther south.

I mapped built surfaces, farmland, forest and wetlands alongside roads and waterways. In the accompanying analysis I count connected wetland patches and measure how much farmland shares an edge with developed land. These measures depend on cell size and on the chosen definition of a connection.

[![Burlington County land cover with reference layers and county locator](https://csinga.github.io/previews/burlington.jpg)](https://csinga.github.io/media/burlington.png)

[Portfolio study](https://csinga.github.io/projects/burlington/) · [Plate 1](https://csinga.github.io/media/burlington.png)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

Three edge-connected wetland pixels form a 0.27 ha patch. The diagonal pixel adds a separate 0.09 ha patch.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python wetlands.py
python wetlands.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](wetlands.py) · [Tests](test_wetlands.py)

## How it works

Supply a categorical grid of square cells. The labels wetland, farm and town drive the patch and boundary calculations. Other observed classes contribute to area totals. A queue expands wetland patches across shared sides, and edges between farm and town are counted once from the farm side.

## Interpretation and limits

Diagonal contacts remain separate. A cell boundary is a raster approximation of an edge. A null indicates missing coverage, which can split a patch or interrupt a boundary.

Author · Cedric Singa
