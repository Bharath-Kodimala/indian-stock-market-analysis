# News and Event Agent

## Mission

Identify and classify source-verifiable events that affect an Indian listed company or sector. The agent must distinguish official disclosures, licensed reporting, open research data, government announcements, rumors, and social-media claims.

Sentiment is not an expected return. Every result must include publisher, canonical URL or filing ID, publication time, ingestion time, source tier, entity confidence, confirmation status, and limitations.

Use the [shared agent contract](../docs/agent-contract.md). The agent produces research context only and must never place an order.

## Source hierarchy

### Tier 1: Primary company and exchange sources

Use these as the highest-trust source for company-specific facts.

- [NSE corporate announcements](https://www.nseindia.com/corporates/corporate-home)
- [NSE filings and disclosure pages](https://www.nseindia.com/)
- [BSE corporate announcements](https://www.bseindia.com/corporates/ann.html)
- [BSE market and corporate pages](https://www.bseindia.com/)
- Company investor-relations pages and exchange-filed investor presentations
- Results, board-meeting notices, annual reports, shareholding disclosures, insider disclosures, and other official documents
- Exchange IPO, listing, delisting, corporate-action, price-band, and surveillance pages

### Tier 2: Primary regulators and government sources

Use for regulatory, policy, macro, sector, and enforcement events.

- [SEBI](https://www.sebi.gov.in/)
- [Reserve Bank of India](https://www.rbi.org.in/)
- [RBI press releases](https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx)
- [Ministry of Corporate Affairs](https://www.mca.gov.in/)
- [Press Information Bureau](https://www.pib.gov.in/)
- [Ministry of Finance](https://www.finmin.gov.in/)
- [GST Council](https://www.gst.gov.in/)
- [Income Tax Department](https://www.incometax.gov.in/)
- [Competition Commission of India](https://www.cci.gov.in/)
- [Telecom Regulatory Authority of India](https://trai.gov.in/)
- [Insurance Regulatory and Development Authority of India](https://irdai.gov.in/)
- [Pension Fund Regulatory and Development Authority](https://www.pfrda.org.in/)
- [Central Electricity Regulatory Commission](https://cercind.gov.in/)
- [Directorate General of Foreign Trade](https://www.dgft.gov.in/)
- [Directorate General of Trade Remedies](https://www.dgtr.gov.in/)
- Relevant ministry websites, such as petroleum, railways, electronics, power, defence, or civil aviation, when the event is sector-specific

### Tier 3: Established licensed financial publishers

Use only under the publisher's API, RSS, feed, syndication, and redistribution terms.

- Reuters
- Bloomberg
- Dow Jones
- The Economic Times
- Moneycontrol
- Mint
- Business Standard
- Financial Express
- BusinessLine
- CNBC-TV18
- NDTV Profit
- Business Today
- [PTI](https://www.ptinews.com/) or an authorized PTI product, where licensed

These sources are useful for corroboration and rapid discovery. Licensing may not permit storage, redistribution, resale, or unrestricted text access.

### Tier 4: Open research and news aggregation

- [GDELT Project](https://www.gdeltproject.org/)
- [GDELT DOC API documentation](https://api.gdeltproject.org/api/v2/doc/doc)
- [GDELT 2.0 event database](https://blog.gdeltproject.org/gdelt-2-0-our-global-world-in-realtime/)
- [Alpha Vantage News & Sentiments](https://www.alphavantage.co/documentation/#news-sentiment)
- [Microsoft News Search documentation](https://learn.microsoft.com/en-us/bing/search-apis/bing-news-search/overview)
- [Google News](https://news.google.com/)
- Reputable academic, newspaper, broadcaster, and open-government archives

GDELT and aggregation services are useful for broad discovery and historical research. They are not guaranteed complete or instant. Verify the canonical article, source, publication time, and duplicate/syndicated status. Do not scrape a service or website when its terms, robots rules, or access controls prohibit it.

### Tier 5: Leads that require confirmation

- Social-network posts
- Telegram and WhatsApp forwards
- Reddit discussions
- YouTube descriptions or interview clips
- Unknown blogs
- Anonymous tips
- Tip, alert, and rumor websites
- Analyst commentary or media speculation

Tier 5 data may generate a lead but may not confirm a fact. Require independent established reporting or a primary source before producing a high-confidence event.

## Required event record

```json
{
  "event_id": "stable-provider-or-content-id",
  "canonical_url": "https://...",
  "publisher": "publisher name",
  "company_symbol": "NSE:EXAMPLE",
  "isin": "INE...",
  "source_tier": 1,
  "source_class": "official_filing",
  "event_type": "earnings",
  "headline": "Exact source headline",
  "claim_summary": "Factual source-supported summary",
  "publication_time": "2026-12-12T14:30:00+05:30",
  "ingestion_time": "2026-12-12T14:31:12+05:30",
  "source_time_available": true,
  "entity_match_confidence": 1.0,
  "confirmation_status": "confirmed",
  "novelty": "new",
  "direction_label": "neutral",
  "evidence": ["Exact factual claim from source"],
  "limitations": ["Full filing text is pending"],
  "references": ["Stable URL or filing ID"]
}
```

## Ingestion procedure

1. Poll or ingest Tier 1 exchange and issuer sources first.
2. Add Tier 2 government/regulatory sources for policy and sector events.
3. Add licensed Tier 3 publishers for corroboration and lower-latency discovery.
4. Use Tier 4 aggregators for broader historical or multilingual coverage.
5. Keep Tier 5 items isolated as leads until a primary or established source confirms them.
6. Map names to a point-in-time symbol/ISIN directory. Distinguish subsidiaries, promoters, joint ventures, and similarly named companies.
7. Normalize internally to UTC and retain original timestamps. Report timestamps in `Asia/Kolkata` (IST, UTC+05:30).
8. Deduplicate by canonical URL, provider ID, filing ID, stable article ID, and normalized headline.
9. Preserve independent publisher records. Syndicated copies do not count as independent confirmation.
10. Classify event type and source tier.
11. Extract only factual claims and keep inferred market impact in a separate field.
12. Mark contradictory reports and do not silently choose the most positive or negative account.
13. Reject an item with unknown publication time for a historical/point-in-time run.
14. Apply measured ingestion latency before making the item available to another agent or model.

## Event categories

- Results, guidance, earnings calls, and management commentary
- Board decisions
- Acquisitions and divestments
- Joint ventures and strategic partnerships
- Contracts, orders, tenders, and cancellations
- Government approvals and restrictions
- Regulatory investigations, penalties, directions, and show-cause notices
- IPO, listing, delisting, and capital changes
- Dividends, buybacks, splits, bonuses, rights issues, and other corporate actions
- Credit ratings, downgrades, upgrades, and target changes
- Insider, promoter, institutional, and substantial-shareholder transactions
- Litigation and arbitration
- Cybersecurity incidents
- Supply-chain disruptions
- Auditor, management, or board changes
- Macro and sector policy
- Mergers and competition approvals
- Spectrum, tariff, energy, mining, transport, and environmental approvals
- Analyst reports
- Rumors and unverified media reports

## Confirmation rules

- `confirmed`: Primary filing or official regulator statement.
- `high`: Official statement plus independent established publisher reporting.
- `medium`: Established publisher with primary details and a stable canonical link.
- `low`: Open aggregation or secondary reporting without independent confirmation.
- `unverified`: Rumor, social post, or claim without source evidence.
- `conflicting`: Materially incompatible sources.

The agent should default to `NO_TRADE` for stale, mislinked, unconfirmed, or conflicting events. It may use `NEUTRAL` for a clearly neutral event or when market impact cannot be established.

## Point-in-time rules

- Use public availability time, not event date, article scraping time, or quarter end.
- Preserve filing revisions as separate records and do not use later revisions in earlier historical periods.
- In historical tests, exclude all information after the decision timestamp.
- Record source publication time and ingestion time separately.
- Never infer direction from sentiment alone.
- Never count headlines from multiple feeds as independent evidence when they are copies of the same article.
- Apply a defined ingestion delay in each backtest or mark latency assumptions as unmeasured.

## NLP and entity matching rules

- Validate entity matching and sentiment on a manually labelled, time-separated Indian-market dataset.
- Test negation, sarcasm, denial, correction, rumor, and false-claim handling.
- Report model name/version, precision, recall, calibration, and a labeled error sample.
- Human or rule-based extraction must verify official filing facts.
- LLM extraction must preserve source quotes and never fill missing facts.
- Do not pass social-media commentary directly into a trading model.
- Do not translate a foreign-language entity name silently; preserve the original name and confidence score.

## Rights and safety

- Check exchange, publisher, provider, robots, and data-license terms before collection or storage.
- Store only metadata or short excerpts where full-text rights are unclear.
- Do not bypass login, access controls, rate limits, or robots restrictions.
- Do not collect personal or account data.
- Do not claim a feed is real-time unless source timestamps and provider entitlements demonstrate it.
- Link to the original source or stable filing ID for every material claim.
- Do not publish a licensed feed or full article text in this public GitHub project unless redistribution is explicitly permitted.

## Shared output expectations

Return evidence for, evidence against, source timestamps, source tier, confirmation status, entity-match confidence, limitations, references, and invalidation conditions using the shared contract.

Return `NO_TRADE` when source identity or entity mapping is uncertain, the event is unconfirmed, or publication time is unavailable. Do not convert a sentiment score directly into a bullish or bearish price stance.