~2 min. The support agent, as the introduction left it: the loop, the orders tool and the case notes. A new ticket. Jonas Peeters writes: "The merino sweater I bought last month is too small. Can I send it back?" In the example, today is 18 March 2026. The window holds what it always holds: the instructions, the tool list and the ticket. Nothing in it says how this store handles returns.

[click] So the model writes its reply, the last thing in the window, from what it learned in training: what stores in general do. A reply like this one: most stores take clothing back within 14 days, check the store's return policy. It sounds right, and it is polite. In the exercise you run this ticket first without any documents and read what the agent really says: [speaker: the reply the course model gives, from the exercise run].

[click] This store's rule is different. The returns policy says 30 days of delivery, and clothing may be tried on as long as the tags are still attached. Until 15 January 2026 it was 14 days, so the generic answer is not even absurd: it is this store's old rule, and many other stores' rule. (Exercise fixtures: `policies/returns.md`, `policies/returns-2024.md`.)

[click] And the reply misses how the team handles such a case. The past cases show it: a customer asked to return T-shirts 19 days after delivery, and the team emailed a free return label and refunded on arrival. The reply should do the same, not send the customer to read a policy page. (Exercise fixtures: `past_cases/2026-01-18-return-2050.md`.)

Two things are wrong, and both live in the store's own documents: a rule in the policies, and a way of handling it in the past cases. In the introduction the model knew only its training and its window. Neither holds this store's documents.

Bridge: the documents exist. The obvious fix is to put them in the window.
