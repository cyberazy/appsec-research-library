# @05__Yash

- **Public profile:** [https://x.com/05__Yash](https://x.com/05__Yash)
- **Focus areas:** iOS+Burp proxy guide, no-jailbreak iOS testing, reFlutter, logout POST-to-GET, X-Forwarded-Host
- **Items indexed:** 11 (technique: 11), dated 2021-08-21 to 2025-11-07
- **Public posts reviewed at collection:** 130
- **Vulnerability classes:** [Reconnaissance and methodology](#reconnaissance-and-methodology) (5), [Mobile reversing and hidden endpoints](#mobile-reversing-and-hidden-endpoints) (2), [Cross-site scripting](#cross-site-scripting) (2), [Cloud misconfiguration](#cloud-misconfiguration) (1), [Host header attacks](#host-header-attacks) (1)

[Back to researchers](README.md) | [Back to the library index](../README.md)

> Summaries are my own words. Titles of third-party write-ups appear only as short identifying excerpts. Follow the links for the original material, and verify any technique against current software before relying on it.

## Reconnaissance and methodology

Library page: [Reconnaissance and methodology](../library/recon-methodology.md)

- **Public program, unpublished in-scope domains** (2025-11-07, technique): Under a Chandigarh live-hacking-event announcement, he added that the program was public but the in-scope domains had never been publicly listed in the program. [source](https://x.com/05__Yash/status/1986863307937226783)
- **“Exploiting everything” and mostly server-side** (2025-09-12, technique): When asked what he hunted, he said “everything but mostly server side.” [source](https://x.com/05__Yash/status/1966382973122715964) | [link 1](https://x.com/05__Yash/status/2122962550287712339)
- **Practice, patience, and moving on from duplicates** (2025-04-24, technique) [source](https://x.com/05__Yash/status/1915304218937741720)
- **Practice, patience, and moving on from duplicates** (2025-04-24, technique) [source](https://x.com/05__Yash/status/1915304345844789433)
- **Practice, patience, and moving on from duplicates** (2025-04-24, technique) [source](https://x.com/05__Yash/status/1915304442548928579)

## Mobile reversing and hidden endpoints

Library page: [Mobile reversing and hidden endpoints](../library/mobile-reversing-endpoints.md)

- **Proxy an iOS device through Burp** (2024-11-05, technique): He posted a step-by-step Burp setup for iOS (full text from the returned `note_post`): [source](https://x.com/05__Yash/status/1853803857433837638) | [link 1](http://burp)
- **No jailbreak, APIs in common, and a critical ATO (details not posted)** (2024-09-20, technique): He wrote that iOS app testing in bug bounty “never disappoints,” and that he had a critical authentication-bypass account takeover of application users, still triaged. He said he would tweet the details once it was fixed. Those exploit steps do not appear in any later original collected here, so they are not invented. [source](https://x.com/05__Yash/status/1837014052368961562) | [link 1](https://github.com/Impact-I/reFlutter) | [link 2](https://x.com/05__Yash/status/1838069787911458859)

## Cross-site scripting

Library page: [Cross-site scripting](../library/xss.md)

- **Logout POST to GET and redirect_uri** (2021-08-23, technique): In a Bugcrowd tip, he said that if a logout request uses POST (not very common), try changing it to GET, then change the `redirect_uri` parameter. In that case the endpoint was not vulnerable to XSS. A t.co in the tweet expanded to `https://test.com`, which looks like a placeholder; the attached screenshot is not transcribed. [source](https://x.com/05__Yash/status/1429866408930779138) | [link 1](https://test.com)
- **A mixed-finding day** (2021-08-21, technique): He said he had found an authentication bypass, a misconfigured S3 bucket, stored XSS, and broken-link hijacking, each on a different program. The tweet does not include payloads or reproduction steps. [source](https://x.com/05__Yash/status/1429132929981042689)

## Cloud misconfiguration

Library page: [Cloud misconfiguration](../library/cloud-misconfig.md)

- **Lazys3 for buckets** (2021-08-24, technique): The same afternoon, 24 August 2021, he replied that he was using lazys3 by NahamSec (in context of the S3 finding). [source](https://x.com/05__Yash/status/1430070969972916224)

## Host header attacks

Library page: [Host header attacks](../library/host-header.md)

- **Host-header poisoning with X-Forwarded-Host** (2021-08-24, technique): He said he had not seen host-header poisoning in six months, then found it on two different websites in one night, using the `X-Forwarded-Host` header. No further payload is in the tweet. [source](https://x.com/05__Yash/status/1430224267535273989)
