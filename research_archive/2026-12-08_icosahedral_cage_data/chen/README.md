# Chen colloid workbook check

The primary source is Chen et al., [Morphology selection kinetics of crystallization in a sphere](https://doi.org/10.1038/s41567-020-0991-9). Figure 1 gives configurations of a mature droplet. Figure 2 gives time-sequential point clouds during the nucleation and growth stage of an ICO-type and an FCC-type organization. The authors describe 13 particles in the icosahedral core in the Methods and Extended Data Fig. 6. The spreadsheets contain coordinates without published persistent particle IDs. The physical control is the screening of colloidal interactions.

## Reproduce

Use Python 3 with numpy, scipy and networkx. Download the publisher's Excel workbooks and run the scripts in this directory.

```sh
curl -fL 'https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-020-0991-9/MediaObjects/41567_2020_991_MOESM3_ESM.xlsx' -o figure1.xlsx
curl -fL 'https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-020-0991-9/MediaObjects/41567_2020_991_MOESM4_ESM.xlsx' -o figure2.xlsx
python check.py figure1.xlsx figure2.xlsx
python link_frames.py figure2.xlsx figure1.xlsx
python nearest_twelve.py figure2.xlsx
```

Reference outputs are `result.json`, `link_results.json` and `twelve_results.json` respectively. The first contains the SHA256 sums of the source workbooks.

## Inference

For the dynamic screen, a particle's candidate successor must be its unique nearest neighbor in the next frame, and the earlier particle must be the successor's unique nearest neighbor in the earlier frame. Distances use the recorded coordinates. A sensitivity check translates each frame by its arithmetic mean first. Both matching rules infer identities from proximity. The Excel rows change order and the number of points varies across frames. Unrecorded permutations and between-frame excursions are possible.

For each pair of frames, the statistic tests whether a mutually matched set of twelve peripheral particles forms the same cage in both frames and, if so, whether the physical assignment of the center changes under that correspondence. The first geometric definition verifies that the center's Delaunay link is graph-isomorphic to an icosahedron. The second takes the twelve closest particles and verifies that their convex hull is topologically icosahedral and strictly encloses the center. Cases tied at the twelfth neighbor are excluded from the second definition.

The mature droplet's seventh-nearest recorded particle to the supplied coordinate origin lies inside the 20 triangular facets formed by its twelve closest neighbors. Their graph is isomorphic to the icosahedral shell. A single snapshot verifies the local geometry. Testing the angular susceptibility requires an ordered signed departure readout and a calibrated perturbation across conditions.
