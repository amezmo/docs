# Domains Moved Off Amezmo

When a domain on your instance stops pointing at Amezmo for 30 days, Amezmo
deletes the domain from your instance automatically. This usually means you
moved the domain to another host or removed its DNS record. You can add the
domain again at any time.

## How Amezmo Detects a Moved Domain

Amezmo checks where each domain on your instance resolves. A domain counts as
moved off when its public DNS no longer leads to your instance:

- Its A record points at an IP address other than your instance's IP.
- Its CNAME points somewhere other than your development subdomain.
- Its DNS record no longer exists.

A domain proxied through Cloudflare doesn't count as moved. Amezmo supports
Cloudflare's proxy, so a domain that resolves to Cloudflare's addresses stays on
your instance.

## What Amezmo Does

When Amezmo detects a moved domain, it notifies you in the dashboard and by
email. The domain then has a 30-day grace period. If you point the domain back
at your instance during that time, Amezmo keeps it and nothing changes.

If the domain still doesn't point at your instance after 30 days, Amezmo
deletes it from your instance and stops renewing its
[SSL certificate](ssl-certificates.md). Amezmo also deletes any
[redirect](redirects.md) from the domain or to it. Amezmo doesn't ask you before
it deletes the domain. Your instance keeps running, and its other domains stay
on it.

Visitors to the domain already reach the new host, so deleting it from Amezmo
doesn't change what they see.

## Adding the Domain Again

To serve the domain from Amezmo again, point its DNS back at your instance,
then add the domain on the Domains tab. Amezmo
[validates the domain](index.md#validating-a-domain) and issues a new
certificate, the same as for any domain you add. Amezmo doesn't restore the
domain's redirects, so create them again once the domain validates.
