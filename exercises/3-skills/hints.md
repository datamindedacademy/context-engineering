# Skills: hints

One solution for each exercise. Try the exercise first.

## EX 1

TODO 1, in place of `skills = None`:

```python
skills = Skills(loaders=[LocalSkills(SKILLS_FOLDER)])
```

TODO 2, inside `Agent(...)`, in place of the `system_message=` line:

```python
system_message=instructions + "\n" + skills.get_system_prompt_snippet(),
skills=skills,
```

## EX 2

The bad description matches two words: "refund" and "money back".
`silent-earbud` has neither. `sweater-return` is about money for an item,
so in some runs the model loads the skill to be sure.

A description that works says what the case looks like, with the words a
customer uses, and names the cases that are close but different:

```
description: How the team handles an item that arrived broken, damaged or faulty, or that does not work (dead, no sound, does not turn on, cracked). Use it when a customer reports such an item, also when they never say "broken" and do not ask for a refund. Do not use it for an item that works, for example a return because of the size, a late parcel or a missing part.
```

## EX 3

`3-skills/skills/refund/references/item-of-150-euro-or-more.md`:

```markdown
# An item of 150 euro or more

The item must come back before the store refunds it.

1. Ask for a photo of the damage.
2. Say that we send a free return label by email.
3. Do not refund, and do not promise a date for the refund. A colleague approves the refund when the warehouse has the parcel.

The reply: sorry with the name of the item, the photo, the return label, then that a colleague approves the refund of the amount when the parcel has arrived.
```

Step 4 in `SKILL.md` becomes:

```markdown
4. An item of 150 euro or more: read the reference `item-of-150-euro-or-more.md`, do what it says, and stop.
```

Step d. `3-skills/skills/refund/references/earlier-broken-item.md`:

```markdown
# The customer had a broken item before

This is not the first broken item for this customer. Do everything the procedure says, and add two things to the reply:

1. In the first sentence, say sorry that it happened a second time, and name the earlier item.
2. In a sentence of its own at the end, give a voucher of 10 euro for the next order. The code comes by email.

The reply can then have five sentences.
```

In `SKILL.md`, below step 6:

```markdown
Read the `notes` of the customer's other orders. Only if a note says that the item arrived broken: also read the reference `earlier-broken-item.md`. It adds to the steps above.

Read a reference only when a line above sends you to it.
```

## EX 4

The TODO in `refund_facts.py`:

```python
print(f"order: {order_id}")
for item in items:
    print(f"item: {item['quantity']} x {item['name']}, {item['unit_price']:.2f} euro each")
print(f"delivered: {delivered:%d %B %Y}")
print(f"days since delivery: {days_since_delivery}")
print(f"shipping fee paid: {shipping_fee:.2f} euro")
print(f"refund amount (items and shipping fee): {refund_amount:.2f} euro")
```

In `SKILL.md`, steps 2 and 3 become:

```markdown
2. Run the script `refund_facts.py` with the order number as its argument. It prints the item and its price, the delivery date, the days since delivery and the refund amount. Use its numbers: do not count days or add amounts yourself.
3. More than 30 days since delivery: no refund. Tell the customer about the 2-year warranty and that we send a free label for the repair partner, and stop.
```

Name the script and its argument, not a tool. The skill then also works in
other apps.

## EX 5

`3-skills/skills/return/SKILL.md`:

```markdown
---
name: return
description: How the team handles a customer who wants to send back an item that works, for example because of the size or the colour, or because they do not want it. Do not use it for an item that arrived broken or does not work.
---

# Return

How the team handles a customer who sends back an item that is not broken.

1. Find the order and the item. If the customer gave no order number, find it in their orders. If more than one order fits, ask which one, and stop.
2. Read the shipment of the order. The delivery date is the date of its `delivered` event. Never use the order date.
3. Count the days from the delivery date to the day the ticket was sent. More than 30 days: refuse, name the limit and the delivery date, and stop.
4. Underwear, opened hygiene products and gift cards cannot be returned: refuse, and stop.
5. The customer gets a return label by email and sends the parcel within 14 days. Do not refund now. The refund is the item price, without the shipping fee. It comes within 5 working days after the warehouse has the item.
6. If the customer wants another size: say that they can order it now, and that shipping is free on that order.

## The reply

Four sentences at most, in this order:

1. Yes or no.
2. The label, and the time to send the parcel.
3. What is refunded, and when.
4. The other size, if it applies.

Sign with "The support team".
```

The description of each skill names the case of the other one as "not for
this". That keeps the two apart.
