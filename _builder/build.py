"""Build a CMA report page from its data.json.

Usage (from the repo root):  python3 _builder/build.py <slug>
Reads <slug>/data.json, writes <slug>/index.html using _builder/template.html,
and refreshes reports.json (the list of report slugs the hub page reads).
The hub lives at /hub-745afd63/ and loads every report's data.json live.
A report link can name a buyer with ?for=Name (overrides report.preparedFor; ?for= hides it).

data.json keys:
  report:   slug, title, prepared, preparedFor, agent{name,team,brokerage,email},
            market{medianNear,countNear,radiusNear,medianDom,...},
            appreciation{rate (decimal/yr), asOf (YYYY-MM-DD), source}
  subject:  one listing (status "Active", role "Subject")
  sold:     sold comps; role is "Anchor comp" | "Supporting" | "Upper bound" | "Ceiling" | "Floor"
            (value range and most-likely value come from Anchor + Supporting, time-adjusted)
  actives:  competing listings; status "Active" | "Under contract"
  method:   list of strings for the About page
Dates: soldDate is the CONTRACT date (Repliers soldDate = raw.PurchaseContractDate) and drives the market
  adjustment; closeDate is the actual closing (raw.CloseDate), shown as "Sold". Without closeDate, soldDate is shown.
Each listing: mls, status, role, why, vs, address, zip, units, type, listPrice, originalPrice,
  soldPrice, soldDate, closeDate, listDate, dom, beds, baths, year, exterior, basement, parking, heating, lot,
  taxes, taxYear, remarks, lat, lon, images[] (Repliers paths like "mred/IMG-...jpg"),
  unitRows[] {unit, beds, baths, sqft, rent, lease, pays}, optional extraUnitNote, taxNote, showing.
  Subject only: gardenUnit (true adds "+ garden in-law" to the Units line; extraUnitNote alone does not),
  unitsLabel (overrides the Units line entirely).
"""
import json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
slug = sys.argv[1]
data = json.load(open(os.path.join(root, slug, "data.json")))
tpl = open(os.path.join(root, "_builder", "template.html")).read()
html = tpl.replace("/*DATA*/", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")).replace("__TITLE__", data["report"]["title"])
open(os.path.join(root, slug, "index.html"), "w").write(html)
slugs = sorted(d for d in os.listdir(root) if not d.startswith((".", "_")) and os.path.isfile(os.path.join(root, d, "data.json")))
open(os.path.join(root, "reports.json"), "w").write(json.dumps(slugs, indent=1) + "\n")
print("built", slug, "| reports.json:", len(slugs), "reports")
