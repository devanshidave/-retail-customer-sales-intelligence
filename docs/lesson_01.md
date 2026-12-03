# Lesson 1: understand the retailer's transactions

## Business case

You are supporting an online gift retailer. Management wants reliable sales reporting, a view of customer repeat purchasing, and product performance insights. Before making recommendations, define what the source records mean.

## Today's goal

Read the notebook's small examples, run the cells yourself once Python is ready, and answer the three questions at the end. No cloud account is needed today.

## Source columns

| Column | Meaning |
| --- | --- |
| InvoiceNo | Invoice identifier; C prefix indicates cancellation |
| StockCode | Product identifier |
| Description | Product description |
| Quantity | Units recorded on the line |
| InvoiceDate | Source invoice date and time; timezone not yet verified |
| UnitPrice | Unit price in pounds sterling |
| CustomerID | Customer identifier, when populated |
| Country | Customer country, per the source definition |

## First decisions to document

- One source row is a recorded invoice line. Count distinct qualifying invoice IDs to derive orders after agreeing eligibility rules.
- Line amount is Quantity × UnitPrice; sales and cancellation policies must be defined before calling a total net sales.
- Missing customer IDs affect identity-based analysis differently from financial aggregation.
- Inspect duplicate-looking records before deciding whether they are ingestion duplicates or legitimate repeated lines.
- The dataset begins December 1, 2010 and ends December 9, 2011. December 2011 is incomplete; a full-month comparison needs explicit handling.

## Your first calculations and reasoning

1. Explain why raw row count is not order count.
2. Calculate the value of six units priced at £2.55 each.
3. Explain your treatment of a valid transaction without CustomerID for sales versus customer-repeat analysis.

Keep your answers in `docs/my_decisions.md` after we discuss them. We will build cleaning rules and models from these decisions.
