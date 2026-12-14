# Smart contract security

- **Research theme:** Emerging areas
- **Scope:** Smart contract and blockchain vulnerability classes.
- **Entries:** 1 (2025 to 2025); learning: 1

[Back to the index](../README.md)

## Recurring testing techniques

Distilled from the entries below. Techniques age, so verify them against current browsers, frameworks and WAFs before relying on a specific payload.

- On any contract that holds tokens or ETH, read every function that transfers out: who is authorized?
- When exploiting from a contract, always implement receive/fallback.
- Check refund and withdraw paths separately; either can omit modifiers.

## Annotated entries

### Exploiting a smart-contract bug

- **Author:** Chen Guang (@chain00x) | **Date:** 2025-01-10 | **Type:** learning
- **Source:** https://blog.chain0x0.com/blog/%E6%99%BA%E8%83%BD%E5%90%88%E7%BA%A6%E6%BC%8F%E6%B4%9E%E5%88%A9%E7%94%A8

A beginner blockchain lab: the author deploys a flawed crowdfunding contract, then drains it from a second contract. On one chain, contracts may call each other's public functions.

