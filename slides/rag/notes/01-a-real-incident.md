~2 min. In the introduction you saw that a model knows only its training, and nothing of yours: not your company, not your rules. This chapter is about how the model gets to use your own data. First, what happens without it. A real case, from February 2024. A customer of Air Canada had to fly to a funeral. He asked the chatbot on the airline's website about the reduced fare for such a trip, the bereavement fare. The chatbot told him he could buy a ticket now and ask for the reduced rate afterwards, within 90 days. He did that. The airline refused: its policy does not give the reduced rate after travel.

The chatbot's answer was not the airline's policy. The policy was on the airline's own website, and the chatbot's answer even linked to that page. The customer went to a small claims tribunal in British Columbia. The airline argued that the chatbot was responsible for its own words. The tribunal did not accept that: the airline is responsible for everything on its website, a static page or a chatbot, and it had to pay about 812 Canadian dollars.

For a customer, the chatbot's answer is the company's answer, and the company stays responsible for it. The customer could not tell that the answer was wrong.

Nobody outside the airline knows how that chatbot was built: the tribunal wrote that the airline gave no information about it. So do not say that it had no search, or that RAG would have prevented this. What is known is that its answer did not match the policy page.

(Moffatt v. Air Canada, 2024 BCCRT 149, decided 14 February 2024. The amount: C$650.88 damages, C$36.14 interest and C$125 fees, C$812.02 in total, as reported by The Guardian and the BBC. The chatbot's words and the tribunal's reasoning are as reported by The Guardian and Ars Technica: https://www.theguardian.com/world/2024/feb/16/air-canada-chatbot-lawsuit and https://arstechnica.com/tech-policy/2024/02/air-canada-must-honor-refund-policy-invented-by-airlines-chatbot/ [verify: the decision itself on CanLII, which blocked automated reading: https://www.canlii.org/en/bc/bccrt/doc/2024/2024bccrt149/2024bccrt149.html])

Bridge: our own support agent has the same problem.
