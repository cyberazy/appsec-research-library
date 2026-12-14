# CORS misconfiguration

- **Research theme:** Client-side and browser security
- **Scope:** Origin-reflection and trust-boundary mistakes in cross-origin resource sharing.
- **Entries:** 9 (2019 to 2026); technique: 6, writeup: 2, learning: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- Null origin, reflected ACAO + credentials, regex trust bugs.

## Indexed entries

Listed by date, author and type. Each title is a short excerpt that identifies the source post. Open the source for the full content.

| Date | Author | Type | Entry | Source |
| --- | --- | --- | --- | --- |
| 2026-11-16 | @gustavorobertux | technique | Bug Bounty Tip /30 CORS misconfigurations are everywhere and often overlooked. Test w | [post](https://x.com/gustavorobertux/status/2122328844191330810) |
| 2026-05-22 | @viehgroup | technique | CORS Misconfiguration -> Account Data Theft POC -> 1. Tested API with custom Origin header | [post](https://x.com/viehgroup/status/2057677647912861768) |
| 2026-05-13 | @v9a_e | writeup | Just found my first vulnerability ever!A CORS misconfiguration Access Control Allow Cred | [post](https://x.com/v9a_e/status/2054485273975697555) |
| 2025-08-09 | @NullSecurityX | technique | CORS Misconfiguration + XSS CORS misconfig with Access-Control-Allow-Origin: + Allow-Cre | [post](https://x.com/NullSecurityX/status/1954069322344677636) |
| 2025-07-22 | @WebSecAcademy | learning | APPRENTICE LAB CORS Vulnerability with Basic Origin Reflection If the server reflects yo | [post](https://x.com/WebSecAcademy/status/1947488084745994503) |
| 2025-06-06 | @NullSecurityX | technique | CORS Misconfig → Credential Theft 1⃣ Server: Access-Control-Allow-Origin: + Allow-Cre | [post](https://x.com/NullSecurityX/status/1930856880269590835) |
| 2024-04-11 | @iknowhatodo0x01 | technique | (non-English post; see source) | [post](https://x.com/iknowhatodo0x01/status/1778385721931239671) |
| 2024-02-03 | @thebinarybot | technique | Welcome back to the 6th part of the Beginner Bug Bounty series with thebinarybot Today l | [post](https://x.com/thebinarybot/status/1753855594845356515) |
| 2019-12-28 | @ghostlulz1337 | writeup | Cross-Origin Resource Sharing (CORS) can be used to bypass the Same Origin Policy(SOP) and ([write-up](https://www.ghostlulz.com/cross-origin-resource-sharing-cors)) | [post](https://x.com/ghostlulz1337/status/1210957921632296967) |

## Techniques shared by tracked researchers

6 more items in the [researcher perspective](../researchers/README.md) map to this class:

[@_jensec](../researchers/_jensec.md#cors-misconfiguration) (4), [@suslu7616](../researchers/suslu7616.md#cors-misconfiguration) (2)
