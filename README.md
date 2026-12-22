# oci-council-reports

A proof of concept for a public-sector cloud use case: **residents report street
problems in plain words, and each report goes straight to the right council team, with
dangerous ones flagged as urgent and hotspots shown by ward.** It comes with Terraform
to run it on Oracle Cloud Infrastructure and a 60-minute workshop plan for testing the
idea with council staff.

## The customer problem

Councils get thousands of reports ("deep pothole outside the school, a child fell off
her bike", "mattress dumped behind the shops"). They arrive as free text, someone
routes them by hand, and an urgent safety issue can sit in the same queue as graffiti.

## What it does

- **Routes** each report to a department (Highways, Environmental Services,
  Environmental Health, Customer Services) from its wording.
- **Prioritises**: danger words (child, fell, sparking, flooding house...) make it urgent,
  and urgent reports go to the top of the list.
- **Admits uncertainty**: unclear or tied reports are flagged "check" for a person
  instead of being guessed.
- **Shows hotspots**: counts by ward and problem, so a manager can see where to send a crew.

On the 10 sample reports: all 3 safety issues (school pothole, sparking lamp post,
flooded basement) are marked urgent and sorted first, the broken bench goes to a person
to check, and the top hotspots are Deptford roads, Brockley street lighting and
New Cross fly-tipping.

## Architecture on OCI (`deploy/oci`)

```
resident -> OCI Container Instance (FastAPI app, image in OCI Registry)
                 |  public subnet in a VCN, port 8000 open only to allowed_cidr
                 v
            SQLite for the demo  ->  Object Storage bucket for exports
```

Terraform creates the VCN, internet gateway, route table, security list, public
subnet, a private Object Storage bucket and the Container Instance
(`CI.Standard.E4.Flex`, 1 OCPU, 4 GB) in `uk-london-1` by default.

Honest status: the app and tests run locally and in CI; the Terraform is written
against the `oracle/oci` provider but **has not been applied to a live tenancy yet**.
For a real pilot I would move data to Autonomous Database, add a Load Balancer and
WAF, and narrow `allowed_cidr`.

## Run it

```bash
pip install -r requirements.txt
pytest -q                            # 6 tests
python -m app.seed                   # load 10 sample reports
uvicorn app.main:app --port 8000     # open http://localhost:8000
```

Deploy to OCI:

```bash
docker build -t council-reports .
docker tag council-reports lhr.ocir.io/<namespace>/council-reports:latest
docker push lhr.ocir.io/<namespace>/council-reports:latest
cd deploy/oci && terraform init && terraform apply \
  -var tenancy_ocid=... -var compartment_ocid=... \
  -var image_url=lhr.ocir.io/<namespace>/council-reports:latest
```

## Workshop

`docs/workshop.md` is a 60-minute hands-on session: live demo, staff test it with
real (anonymised) reports, pairs fix one routing miss and add a test, then the group
captures what a pilot would need.

## API

| Method | Path | What it does |
|---|---|---|
| POST | `/reports` | `{"text", "ward"}` → category, department, priority, needs_review |
| GET | `/reports` | all reports, urgent first |
| GET | `/hotspots` | top ward + category counts |
| GET | `/` | simple report form and dashboard (no external scripts) |

Built by [Sriya Gurrawar](https://github.com/gsriya), MSc Cloud Computing, University of East London.
