"""Build (and optionally send) the weekly email digest from the published site's data (news.json).
No AI: it only reuses the card text you already approved in the weekly pull request."""
import datetime as dt, html, json, re, sys

SITE = "https://news.timzscaler.com"
TABS = {"release-notes": ("Product Updates", "product"), "announcements": ("Product Updates", "product"),
        "corporate": ("Corporate News", "corporate"), "threatlabz": ("Threat Insights", "threats")}
ACTIVE = {"Upcoming", "In Progress", "Investigating", "Identified", "Monitoring", "Postponed"}
NAVY, BLUE, INK, INK2, INK3, LINE, SURF = "#012673", "#1a52c9", "#0c1a36", "#3b4862", "#66738c", "#dbe2ee", "#f3f6fb"
e = lambda s: html.escape(str(s or ""))
fmt = lambda iso: dt.date.fromisoformat(iso[:10]).strftime("%B %-d, %Y") if iso else ""


def week_of(iso):
    d = dt.date.fromisoformat(iso[:10])
    return d - dt.timedelta(days=(d.weekday() + 1) % 7)


def dc_posts(mc):
    """Same rules as the site: current posts carry a section; older data hides closed posts."""
    out = []
    for p in mc.get("posts") or []:
        if not p.get("section"):
            if p.get("status") and p["status"] not in ACTIVE:
                continue
            p = dict(p, section="security" if not p.get("status") and re.search(r"\bCVEs?\b|CVE-\d|vulnerab|\bflaws?\b", p["title"], re.I) else "event",
                     customerImpact=bool(p.get("impact")))
        out.append(p)
    return out


def build(d):
    run = d.get("latestRun") or {}
    items = [i for i in d["items"] if i.get("runId") == run.get("id") and i.get("category") != "advisories"] or d["items"][:12]
    # highlights: the latest Sunday-to-Saturday week that has highlights (what the site shows as "Latest")
    hl_all = [i for i in d["items"] if i.get("highlight") and i.get("published")]
    latest = max((week_of(i["published"]) for i in hl_all), default=None)
    hl = [i for i in hl_all if week_of(i["published"]) == latest] or items[:4]
    comp = [i for i in items if i.get("competitive")][:4]
    mc = d.get("myClouds") or {}
    posts = dc_posts(mc)
    active = [p for p in posts if p["section"] == "event"]
    security = [p for p in posts if p["section"] == "security"]
    week = fmt(run.get("windowEnd")) or fmt(d.get("updated"))
    subject = f"Zscaler News & Updates · {week}: {run.get('headline') or 'This week at Zscaler'}"
    counts = {}
    for i in items:
        counts[TABS.get(i["category"], ("Other", ""))[0]] = counts.get(TABS.get(i["category"], ("Other", ""))[0], 0) + 1
    if posts:
        counts["Data Center Alerts"] = len(posts)

    def card(i, accent=BLUE):
        tab, anchor = TABS.get(i["category"], ("Update", "product"))
        label = tab + (f" · {i['section']}" if i.get("section") else "")
        return (f'<tr><td style="padding:0 0 14px"><div style="border:1px solid {LINE};border-left:4px solid {accent};border-radius:10px;padding:14px 16px;background:#fff">'
                f'<div style="font:700 11px Arial;letter-spacing:.08em;text-transform:uppercase;color:{BLUE}">{e(label)} · {e(fmt(i.get("published")))}</div>'
                f'<div style="font:700 16px/1.35 Arial;color:{INK};margin:6px 0">{e(i["title"])}</div>'
                f'<div style="font:14px/1.5 Arial;color:{INK2}">{e(i.get("summary"))}</div>'
                f'<div style="font:13px Arial;margin-top:8px"><a href="{e(SITE)}/#{anchor}" style="color:{BLUE};font-weight:700">Open in the app</a>'
                f' &nbsp;·&nbsp; <a href="{e(i["url"])}" style="color:{BLUE}">Zscaler source</a></div></div></td></tr>')

    rows = [f'<tr><td style="background:{NAVY};border-radius:14px 14px 0 0;padding:22px 24px">'
            f'<div style="font:700 11px Arial;letter-spacing:.12em;color:#8fb8ff;text-transform:uppercase">Zscaler News &amp; Updates · {e(week)}</div>'
            f'<div style="font:700 22px/1.25 Arial;color:#fff;margin-top:6px">{e(run.get("headline") or "This week at Zscaler")}</div>'
            f'<div style="font:13px Arial;color:#d6e2fa;margin-top:8px">{len(items)} updates · ' + " · ".join(f"{v} {e(k)}" for k, v in counts.items()) + '</div></td></tr>',
            f'<tr><td style="background:{SURF};padding:20px 24px 6px">',
            f'<div style="font:700 13px Arial;letter-spacing:.08em;text-transform:uppercase;color:{INK3};margin:0 0 10px">Highlights</div><table width="100%" cellpadding="0" cellspacing="0">',
            *[card(i) for i in hl[:8]], '</table>']
    if comp:
        rows += [f'<div style="font:700 13px Arial;letter-spacing:.08em;text-transform:uppercase;color:{INK3};margin:10px 0 10px">Competitive notes (from Zscaler\'s posts)</div><table width="100%" cellpadding="0" cellspacing="0">']
        for i in comp:
            rows.append(f'<tr><td style="padding:0 0 10px"><div style="background:#f0eafc;border-radius:10px;padding:12px 14px;font:14px/1.5 Arial;color:{INK}">'
                        f'<b>{e(i["title"])}</b><br>{e(i["competitive"]["line"])}</div></td></tr>')
        rows.append('</table>')
    rows += [f'<div style="font:700 13px Arial;letter-spacing:.08em;text-transform:uppercase;color:{INK3};margin:10px 0 10px">Your clouds &amp; data centers</div>',
             f'<div style="background:#fff;border:1px solid {LINE};border-radius:10px;padding:12px 16px;font:14px/1.6 Arial;color:{INK2}">']
    for r in mc.get("releases") or []:
        rows.append(f'{e(r["product"])} on <b>{e(r["cloud"])}</b>: latest release deployed {e(fmt(r.get("lastDeployed")) or "not available")}<br>')
    if active:
        rows.append('<div style="margin-top:8px"><b>Events that matter:</b></div>')
        for p in active[:8]:
            imp = '<b style="color:#c43e33">Customer impact</b> · ' if p.get("customerImpact") else ""
            where = f" · {e(p['datacenter'])}" if p.get("datacenter") else ""
            rows.append(f'• {imp}<a href="{e(p["url"])}" style="color:{BLUE}">{e(p["title"])}</a> ({e(p.get("status") or p.get("category"))}{where}; {e(", ".join(p.get("clouds") or []))})<br>')
    else:
        rows.append('<div style="margin-top:8px">Nothing open right now for your clouds or data centers.</div>')
    if security:
        rows.append('<div style="margin-top:8px"><b>Security Trust Posts:</b></div>')
        for p in security[:6]:
            rows.append(f'• <a href="{e(p["url"])}" style="color:{BLUE}">{e(p["title"])}</a> ({e(", ".join(p.get("clouds") or []))})<br>')
    rows += ['</div>', f'<div style="text-align:center;padding:20px 0 14px"><a href="{e(SITE)}" style="background:#236bf5;color:#fff;text-decoration:none;font:700 14px Arial;padding:11px 20px;border-radius:8px;display:inline-block">Open Zscaler News &amp; Updates</a></div>',
             f'<div style="font:12px/1.5 Arial;color:{INK3};padding:0 0 16px">Sources: Zscaler-authored sites only. Summaries are AI-written and fact-checked against each source before you approved them.</div></td></tr>']
    html_body = f'<table width="100%" cellpadding="0" cellspacing="0" style="max-width:680px;margin:0 auto;font-family:Arial">{"".join(rows)}</table>'
    text = [f"Zscaler News & Updates · {week}", run.get("headline") or "", "", "HIGHLIGHTS"]
    text += [f"- {i['title']}: {i.get('summary','')}\n  {i['url']}" for i in hl[:8]]
    if comp:
        text += ["", "COMPETITIVE NOTES (FROM ZSCALER'S POSTS)"] + [f"- {i['title']}: {i['competitive']['line']}" for i in comp]
    text += ["", "YOUR CLOUDS & DATA CENTERS"] + [f"- {r['product']} on {r['cloud']}: latest release {fmt(r.get('lastDeployed'))}" for r in mc.get("releases") or []]
    text += [f"- {'CUSTOMER IMPACT · ' if p.get('customerImpact') else ''}{p.get('status') or p.get('category')}: {p['title']} ({', '.join(p.get('clouds') or [])}) {p['url']}" for p in active[:8]] or ["- Nothing open right now."]
    text += ([""] + ["SECURITY TRUST POSTS"] + [f"- {p['title']} ({', '.join(p.get('clouds') or [])}) {p['url']}" for p in security[:6]]) if security else []
    text += ["", f"Open the app: {SITE}"]
    return subject, html_body, "\n".join(text)


def run_id(d):
    return ((d or {}).get("latestRun") or {}).get("id")


def send(subject, html_body, text, address, app_password):
    """Send from the Gmail account to itself (smtp.gmail.com:465, implicit SSL/TLS, app password)."""
    import smtplib, ssl
    from email.message import EmailMessage
    msg = EmailMessage()
    msg["Subject"], msg["From"], msg["To"] = subject, f"Zscaler News & Updates <{address}>", address
    msg.set_content(text)
    msg.add_alternative(f'<!doctype html><html><body style="margin:0;padding:16px;background:#eef2f8">{html_body}</body></html>', subtype="html")
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ssl.create_default_context(), timeout=60) as s:
        s.login(address, app_password)
        s.send_message(msg)


if __name__ == "__main__":
    import argparse, os, subprocess
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("news", help="path to site/data/news.json")
    ap.add_argument("--out", help="write subject/html/text JSON here (preview)")
    ap.add_argument("--send", action="store_true", help="send the email (needs DIGEST_GMAIL_ADDRESS and DIGEST_GMAIL_APP_PASSWORD)")
    ap.add_argument("--only-if-new-run", action="store_true", help="skip unless the last commit brought in a new weekly run")
    a = ap.parse_args()
    d = json.load(open(a.news))
    if a.only_if_new_run:
        try:
            prev = json.loads(subprocess.run(["git", "show", f"HEAD^:{a.news}"], capture_output=True, text=True, check=True).stdout)
        except Exception:
            prev = None
        if run_id(d) and run_id(d) == run_id(prev):
            print(f"No new weekly run in this commit (still {run_id(d)}); no email sent.")
            sys.exit(0)
    s, h, t = build(d)
    print(s); print(len(h), "chars html")
    if a.out:
        json.dump({"subject": s, "html": h, "text": t}, open(a.out, "w"))
    if a.send:
        addr, pw = os.environ.get("DIGEST_GMAIL_ADDRESS", "").strip(), os.environ.get("DIGEST_GMAIL_APP_PASSWORD", "").replace(" ", "").strip()
        if not addr or not pw:
            print("::warning::Digest not sent: add the DIGEST_GMAIL_ADDRESS and DIGEST_GMAIL_APP_PASSWORD repository secrets.")
            sys.exit(0)
        send(s, h, t, addr, pw)
        print(f"Digest sent for run {run_id(d)}.")
