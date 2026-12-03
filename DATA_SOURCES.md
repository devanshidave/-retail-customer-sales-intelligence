# Data sources and attribution

Chen, D. (2015). **Online Retail** [Dataset]. UCI Machine Learning Repository. DOI: https://doi.org/10.24432/C5BW33.

- Source page: https://archive.ics.uci.edu/dataset/352/online+retail
- Direct archive: https://archive.ics.uci.edu/static/public/352/online%2Bretail.zip
- License: Creative Commons Attribution 4.0 International, https://creativecommons.org/licenses/by/4.0/
- Retrieved December 1, 2026.
- Downloaded archive size: 23,715,478 bytes.
- Extracted workbook size: 23,715,344 bytes.
- Workbook SHA-256: `43465a06f2ccf7c8b5bd2892bc7defb52f97487934fe93b16ae4c3936424676d`.
- Original workbook bytes are unchanged. The preview CSV is an extracted subset; notebook calculations and quality checks are derived work.

To reproduce data acquisition, download the archive from UCI, extract `Online Retail.xlsx`, and place it at `data/raw/online_retail.xlsx` within this project. Verify the hash for this exact historical download. Preserve attribution when redistributing the workbook or derivative files.

UCI describes a UK-based non-store retailer selling gifts; many customers are wholesalers. UnitPrice is in sterling. This is historical data and is not a live business feed. The source web page's missingness labels must be checked against the actual workbook.
