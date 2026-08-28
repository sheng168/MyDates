# MyDates

Date Radar (Teslaware) — an iOS countdown app for names and dates.

## Count preview card

The iOS app is unchanged. This repo also serves a small web companion so a countdown can be opened and shared as a Tesla-style listing / social preview card.

From the repo root:

```bash
pip install -r web/requirements.txt
python3 web/server.py
```

Then open:

```
http://localhost:8080/count?name=Takeover&date=2026-10-10
```

Query params:

- `name` — event name (example: `Takeover`)
- `date` — target day as `YYYY-MM-DD` (example: `2026-10-10`)

The page shows the name, an EV preview, **Days until** in `America/New_York` (0 / today if it is that day; “Passed” if it is already over), and a readable date. Missing or invalid params return a clean HTML 400.

The matching Open Graph image (same query params) is:

```
http://localhost:8080/count.png?name=Takeover&date=2026-10-10
```

Pasting the `/count` URL on X uses `summary_large_image` and that PNG. Override the port with `PORT`.
