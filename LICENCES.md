# Whose Church Is It? · Data sources and reuse

© EuroGeographics for the administrative boundaries. The Eurostat GISCO NUTS 2016 boundaries are for non-commercial use and are excluded from CC BY 4.0. Obtain the boundary layer from its source under its own terms.

Wikidata church and well records are CC0. Natural Earth outlines are public domain. Code is MIT. The software licence on Nuts2json does not apply to the boundary data. Use the GISCO terms and credit on every map that includes the administrative boundaries. The original work is CC BY 4.0.

## Sources

- [GISCO terms](https://ec.europa.eu/eurostat/web/gisco/geodata/statistical-units)
- [Eurostat Nuts2json](https://github.com/eurostat/Nuts2json#copyright)

The author’s code is MIT licensed. Third-party software and data keep their original terms. See LICENSE and the study documentation for other credits.

## Elevation and map services

Terrain comparison for Britain and Ireland only. Mapzen and Tilezen terrain tiles via AWS. European terrain produced using Copernicus data and information funded by the European Union (EU-DEM layers). UK terrain © Environment Agency copyright and/or database right 2015. All rights reserved. Global GMTED2010 and SRTM courtesy of the US Geological Survey. ETOPO1 from NOAA. No terrain tiles or point elevations are supplied.

[Tilezen provider credits](https://github.com/tilezen/joerd/blob/master/docs/attribution.md) · [Terrain Tiles](https://registry.opendata.aws/terrain-tiles/)

The website template refers to Esri map services and Leaflet. Their terms apply separately. This archive includes no hosted tiles. Check service access and attribution before deploying a map.

## Version v2 · 16 December 2026

The archive omits the Eurostat GISCO NUTS 2016 boundary file. Obtain it separately on the source terms before running the regional analysis. See code/01_geo.py for the exact Nuts2json path and preparation steps. The v1.2 well counts and both the item and coordinate tables are retained. Run 03b_wells_one_per_item.py after 03_analyse.py when rebuilding from source. The numerical results are unchanged.

[All versions](https://doi.org/10.5281/zenodo.23677170)
