# Retail Customer & Sales Intelligence

## Business questions

1. Did November 2011 sales growth reflect more invoices or higher invoice value?
2. Which countries contributed to the increase?
3. How concentrated were identified sales among repeat purchasers?

## Approach

Explored UCI Online Retail data in Python, loaded the source into
Snowflake, and built six dbt views with eleven data tests.
Published three Tableau dashboards using exported analytical data.

The source contains 541,909 transaction lines. Qualifying sales exclude
cancellations and adjustments. Retaining one copy of identical
sale-candidate rows leaves 524,878 lines worth £10,642,110.80.
This duplicate treatment is an assumption because the source has
no unique invoice-line identifier.

## Findings

### Invoice volume outweighed lower average invoice value

November sales increased 30.63% versus October.
Invoice count increased 35.74%, while average invoice value fell 3.76%.
This explains the arithmetic of growth, not its underlying cause.

### Growth was concentrated in the UK

UK sales increased £384,529.93. Other countries collectively declined
£31,926.88, producing an overall increase of £352,603.05.

The Netherlands, Australia and Singapore had the largest declines.
No qualifying November sales were recorded for Singapore; this alone
does not establish customer churn.

### Repeat purchasers accounted for most identified sales

Of 4,338 identifiable customers, 2,845 placed at least two distinct
qualifying invoices: an observed repeat-purchase rate of 65.58%.

These customers accounted for 93.09% of sales linked to customer IDs.
Classification uses the full observed purchase history, including
each repeat customer's first invoice.

## Recommended next decisions

- Investigate UK growth by product, invoice size and customer mix
  before changing pricing or marketing investment.
- Examine whether declines in the Netherlands and Australia reflect
  fewer purchasing customers, fewer invoices, or lower invoice value.
- Assess repeat purchasing within equal follow-up windows before
  designing and testing a customer retention campaign.

These are proposed investigations, not actions proven to increase sales.

## Limitations

- December 2011 ends on December 9 and is excluded from full-month trends.
- Customer IDs are missing on 25.18% of qualifying sale lines.
  Customer findings apply only to identifiable customers.
- Customers have unequal observation windows.
  Repeat purchasing is not a retention metric.
- Sales exclude cancellations and are not net revenue or profit.
- Observed customer sales are not lifetime value.
- All amounts are GBP, regardless of customer country.
- No campaign, acquisition-cost or CRM-interaction data is available.

## Source

UCI Online Retail: https://doi.org/10.24432/C5BW33
License: CC BY 4.0. See DATA_SOURCES.md for attribution.
