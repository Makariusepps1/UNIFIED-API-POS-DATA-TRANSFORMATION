# Reflection

I built a pipeline that pulls from two different sources into one place. The Fake Trillionaire API gives items as REST JSON and orders as SOAP XML. My ETL code fetches both, normalizes them, and loads them into one SQLite table.

The change was small but it had to happen in two places. In `etl_core.py` I turned each integer `sku_id` into a string and added the `SPTBG-` prefix, so 1 became `SPTBG-1` and 74 became `SPTBG-74`. Then I changed `UnifiedRecord.sku_id` from Integer to String for both items and orders. I also deleted the old `etl_staging.db`, because SQLite would have kept the old Integer column if I didn't.

What surprised me was Spyne. It is broken on Python 3.12 because its `six` library cannot load `six.moves`, so the source API would not even start until that file was patched. That was not in the tutorial.

Curl proved it worked. `POST /api/unified/trigger-etl` succeeded. Then I got back 100 items and 100 orders, 200 total, every `sku_id` a `SPTBG-` string. I understand multi-format ingestion and type changes at the transform step better now. Next I want to learn more about scheduling the pipeline and validating data before it loads.
