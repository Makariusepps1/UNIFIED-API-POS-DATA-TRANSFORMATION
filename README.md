# UNIFIED-API-POS-DATA-TRANSFORMATION

Module 6: Multi-Serialized ETL pipeline with transformations directed at a
source API. The Fake Trillionaire E-Commerce API (trillionaire-pos-api/)
serves items as REST/JSON and orders as SOAP/XML. The unified pipeline
(trillionaire-pos-etl-pipeline/) ingests both, transforms sku_id from an
integer to a string prefixed with SPTBG- (e.g. 1 -> SPTBG-1,
74 -> SPTBG-74), and stores both items and orders in one SQLite table
(UnifiedRecord, sku_id is a String). The source API is unchanged and
still sends sku_id as an integer.
Run it
python -m venv etl_env
# Windows: etl_env\Scripts\activate
source etl_env/bin/activate
pip install -r requirements.txt

# Terminal 1 — source API on port 5000
cd trillionaire-pos-api
python main.py

# Terminal 2 — ETL app on port 8080 (delete etl_staging.db first if you
# previously ran the Integer version of the model)
cd trillionaire-pos-etl-pipeline
python app.py
Test it with curl
curl http://127.0.0.1:5000/items
curl -X POST http://localhost:8080/api/unified/trigger-etl
curl "http://localhost:8080/api/unified/records?source_type=items"
curl "http://localhost:8080/api/unified/records?source_type=orders"
Expected: 100 items + 100 orders = 200 records, every sku_id a string
like SPTBG-1 / SPTBG-74.
Known issue: Spyne on Python 3.12
Spyne 2.13/2.14 is broken on Python 3.12: its vendored six library uses a
meta-path importer that only implements find_module(), which Python 3.12
no longer calls, so import spyne fails with
ModuleNotFoundError: No module named 'spyne.util.six.moves'.
It works unpatched on Python 3.11. On Python 3.12, patch the installed
spyne/util/six.py by appending code that pre-registers
spyne.util.six.moves, .moves.collections_abc, .moves.http_cookies,
and .moves.urllib.* in sys.modules from the standard library
(collections.abc, http.cookies, urllib.*). No project file is changed
by this fix; main.py is the doc's code exactly as written.
