# The process you think you have and the one you really have

> Your process has one diagram and dozens of variants. Process mining shows them all, and with them the money lost to rework and, above all, to waiting. An aircraft maintenance example and what AI adds.

- URL: https://luisarevalo.es/en/blog/process-mining/
- Idioma / Language: English
- Autor / Author: Luis Arévalo
- Fecha / Date: 2026-12-05

5 December 2026 · 6 min read

Your process has one diagram. In your systems it has dozens of variants, sometimes hundreds.

I have seen this in almost every company I have worked for. The official procedure draws a clean path of five or six steps. Then you look at how the last few thousand cases were actually handled, and something else appears: steps that repeat, approvals that go backwards, cases that sit idle for days waiting for someone or something. And the same rule almost always holds: most cases follow a handful of paths, and the rest, a minority, account for a large share of the cost.

![Two diagrams side by side. On the left, the official process: intake, inspection, repair, test and release, in a straight line. On the right, the real process with the same steps joined by many arrows: loops from test back to repair, repeated inspections and waits of several days for parts and approvals.](https://luisarevalo.es/img/process-mining-en.png)

_The path we draw and the path we live. The expensive part is rarely in the steps, but between them._

## What process mining is, in two lines

Every system in a company (the ERP, the maintenance system, purchasing) leaves a trail: which case, which activity and when. Process mining takes that trail and rebuilds how the process really works, with all its variants, instead of how we think it works.

It is like an aircraft's black box, but for a process: it does not tell you what was supposed to happen, it tells you what happened.

## Where the value is lost

When you see all the variants together, the lost money shows up in two places.

### 1. Changes

Rework loops, orders modified after they were released, tasks reassigned three times, an inspection that has to be repeated because a piece of data was missing. Every step backwards costs someone's hours and also stretches the whole case.

### 2. Dead time

This is the one that surprises people most. If you compare the time someone actually works on a case with the total time it takes to close, the gap is usually huge. In many processes I have analysed, real work was a small fraction of the total. The rest was waiting: a part that does not arrive, a pending signature, a case sitting in the inbox of someone on holiday.

We tend to optimise the steps, because that is where people are working. But the money leaks out between the steps, where nobody is looking.

## A maintenance example

Take a shop that repairs aircraft components (the figures are illustrative, not from any real shop). It receives about 2,000 orders a year. The official path is simple: intake, inspection, repair, test and release.

When the process is rebuilt from the data, these variants appear, among others:

- **The happy path:** 60 % of orders, about 12 days on average.
- **"Waiting for parts":** 18 % stall before repair, on average 9 extra days.
- **"Failed test":** 7 % fail the test, go back to repair and are tested again. About 6 extra technician hours and 5 extra calendar days.

None of these variants is in the procedure. All of them are in the data.

## Putting a number on it

This is where process mining stops being a pretty picture and starts to interest management. The maths is simple:

**number of cases in the variant × extra time × cost of that time**

With the example above:

- **Rework:** 140 orders × 6 hours × €80 an hour ≈ €67,000 a year.
- **Waiting for parts:** 360 orders × 9 days = more than 3,200 days of components standing still. If each day a component is out of service costs €150 (in spare pool, leasing or penalties), that is about €490,000 a year.

Rework is what everyone sees and what people try to fix first. Waiting, which nobody has on their to-do list, costs seven times as much. And if the component that is waiting is the one keeping an aircraft on the ground, the figure shoots up.

That is why knowing every variant is so valuable: it tells you where the money is before you decide where to put the effort.

## Where AI comes in

Process mining is not new. What is changing is what we can do once we see the real process:

- **Explain why each variant appears.** AI can cross the variants with part type, supplier, shift or customer and tell you what the cases that go off track have in common.
- **Read what the log does not say.** The system knows an order sat idle for nine days, but the reason is usually in a free-text comment. It is what I described in [AI in maintenance: the answer is already written](https://luisarevalo.es/en/blog/ia-mro/): the information exists, nobody just had time to read it.
- **Warn before it happens.** With the history of variants, a model can predict which open order is likely to end up "waiting for parts" and suggest the next action: order the spare today, not a week from now.

And a warning: the savings from an improvement have to be measured properly too. If you remove a wait and lead time drops, check that it did not drop for some other reason. I wrote about that in [Do you really know what AI has done for you?](https://luisarevalo.es/en/blog/medir-impacto/).

## Where I think this is heading

I think that within two or three years process mining will stop being a one-off project lasting a few months and become something continuous, like a monitoring system: the process will watch itself, and AI will warn you when a case starts to drift off course, not three months later in a report.

And there is more. As AI agents take on part of the work, they will leave a trail of activities too. Process mining will be one of the best ways to find out what our agents really do, which paths they take and where they get stuck. We will audit agents the way we audit processes today.

My advice is simple: do not optimise the process you drew, optimise the one you live.

A question for you: do you know how many variants your team's most important process has, and how much time each case spends waiting?
