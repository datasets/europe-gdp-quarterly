# Provenance

`namq_10_gdp.tsv.gz` (sha256 a88b9f7a43a10e8813097dbedf22ced76cee1cb6a8ed0874461c2b257267280d): Eurostat's table "GDP and main components, quarterly" (namq_10_gdp, https://doi.org/10.2908/NAMQ_10_GDP): GDP at market prices (B1GQ), chain-linked volumes in million euros of 2020, adjusted for season and working days, to the third quarter of 2026. Taken from Eurostat's API on 27 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Licence: Eurostat allows reuse, commercial or not, with credit (https://ec.europa.eu/eurostat/help/copyright-notice). This dataset is CC BY 4.0. Eurostat is not responsible for the result.

Changes made: turned into one row per country and quarter; growth worked out; older make-ups of the euro area left out; Greece coded GR. No figure altered.
