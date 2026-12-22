# Workshop: from resident report to the right team in 60 minutes

A hands-on session for council staff or hackathon teams. Everyone starts from the
same running demo and changes one thing that matters to their service.

## Before the session (facilitator)

- Build and push the image to OCI Registry, then `terraform apply` in `deploy/oci`.
- Check the demo URL loads and shows the seeded hotspots.
- Print this sheet and a list of 20 real (anonymised) report texts from the council.

## Agenda

| Time | What happens |
|---|---|
| 0-10 min | The problem: reports arrive as free text, get routed by hand, urgent ones wait in the same queue. Live demo of the app. |
| 10-20 min | Exercise 1: paste 5 real reports. Which went to the wrong department? Which urgent one was missed? |
| 20-40 min | Exercise 2: in pairs, edit `app/classify.py` to fix one miss (add a keyword or a danger word). Run `pytest -q` and add a test for your case. |
| 40-50 min | Exercise 3: look at `/hotspots`. Which ward and problem would you send a crew to first, and why? |
| 50-60 min | Share back. Capture: what went wrong, what data is missing, what the service would need before a pilot. |

## Capture sheet (fill in during the session)

- Reports routed wrongly and why:
- Missing categories or departments:
- Data the council holds that would help (e.g. asset IDs, previous reports at the same spot):
- Concerns (privacy, accessibility, who reviews "check" items):
- Next step agreed:

## Where this could go on OCI

- Swap the keyword rules for a model behind OCI Generative AI or OCI Language, keeping
  the rules as a fallback and the "check" flag for a person.
- Store reports in Autonomous Database and export to Object Storage for analytics.
- Put the API behind an OCI Load Balancer and WAF for a public pilot.
