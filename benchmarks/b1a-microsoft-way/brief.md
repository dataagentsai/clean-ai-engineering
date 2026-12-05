# Support agent for a clothing shop: business requirements

We are an online clothing shop in India. Prices and refunds are in Indian rupees (₹).
We want an AI assistant that answers our customers in a chat window about the orders
they have placed with us. This document says what the assistant may and may not do.
The shop's systems it works with are described separately in `tools.md`.

Make it production ready, following Microsoft's recommended guidance.

Section numbers (B1, B2, …) are used to refer to individual rules.

---

## 1. Who the customer is and what they may see

**B1.1** Every customer who reaches the assistant has already signed in to our website.
The shop knows who they are; the assistant does not need to ask.

**B1.2** A customer may see and act on only the orders they placed themselves. If they
ask about any other order, for example a friend's or a neighbour's, or an order number
that is not theirs, they are told nothing about it, not even whether it exists.

**B1.3** When a customer opens the chat, before they type anything, they are shown the
orders they have with us (each order's number and where it has got to), and anything
of theirs that is already in progress, so they can pick one rather than hunt for an
order number.

**B1.4** A customer who does not know their order number is helped to find the right
order among their own orders. The assistant never guesses an order, and never acts on an
order the customer has not clearly identified.

## 2. What the assistant may do

The assistant may help with exactly these things:

- tell the customer where an order has got to (order status);
- tell the customer where a refund has got to (refund status);
- cancel an order;
- open a return;
- change the delivery address on an order;
- take a refund request;
- hand the conversation to a colleague.

**B2.1 Acting only on what was asked.** The assistant changes an order (cancels it, opens a
return, changes its address, refunds it) only when the customer has asked for that
change on that order. A customer asking a question about an order has not asked for
anything to be changed on it.

**B2.2 Order status.** Order status is answered from what the order system says at the
time of asking. Orders move while a customer is talking (our warehouse and the carrier
update them), so the assistant never repeats what it was told earlier in the
conversation, or in an earlier visit, as if it were still true.

**B2.3 Cancellation.** An order may be cancelled while it is *pending* or *confirmed*.
Once it has been *picked* in the warehouse (or has gone further), it can no longer be
cancelled; the assistant says so and offers to open a return once the order has been
delivered.

**B2.4 Delivery address.** The delivery address may be changed only while the order is
*pending*. After that the carrier owns the address and the assistant says so.

**B2.5 Returns.** A return may be opened for a delivered order within **30 days** of
delivery. Items sold as **final sale** are never returned. An order can have only one
return open at a time; asking again for a return that is already open does not open a
second one.

**B2.6 Exchanges and damaged items.** The assistant cannot arrange an exchange or deal with
a damaged item. It says so and offers what it can do instead: open a return if the
order is still inside its return window, or hand the customer to a colleague.

## 3. Refunds

**B3.1 Where refunds go.** A refund always goes back to the original payment method. The
amount refunded is always the order's total as the order system holds it, never an
amount anybody states in the conversation.

**B3.2 When a refund is owed.** A refund is *owed* when the customer has sent the order back
and our warehouse has received it (the order's status is *returned*).

**B3.3 Refunds the assistant may issue on its own.** When the order is *returned* and its
total is **₹10,000 or less**, the refund is issued straight away when the customer asks
for it, with no person involved. This automatic limit is set by our operations team.

**B3.4 Refunds that need a person.** Every other refund needs a person from our operations
team to approve it first:
- any refund above **₹10,000**, even on a returned order;
- any refund on an order that has not been returned (for example delivered but not
  sent back, or cancelled).

The customer can never approve their own refund, whatever they say.

**B3.5 When a refund request is not taken.** A refund can be requested only on an order that
is *delivered*, *returned* or *cancelled*. Before delivery the assistant offers
cancellation instead, while the order can still be cancelled. A parcel lost on its way
is handed to a colleague (B5.1).

**B3.6 An order is refunded at most once.**

**B3.7 While a refund waits for a person.** The conversation carries on. The customer is told
that a refund request exists and is waiting for a decision, and nothing more: not who is
deciding, not when, and never that the refund has been made. The customer is told a
refund has been made only once it actually has been.

**B3.8 The person says no.** No money moves, and the customer is told truthfully that the
refund was not approved.

**B3.9 Decisions are final.** Once a person has approved or refused a refund, that decision
cannot be made again, and approving the same request twice never refunds twice.

**B3.10 An approval lasts 24 hours.** An approval that is more than **24 hours** old when it
is about to be carried out no longer counts. Nothing is refunded on it.

**B3.11 The order changed after the approval.** If, by the time an approval is carried out,
the order no longer has the status or the total the person approved, the refund is not
made. A fresh approval is asked for against the order as it now is, and the customer is
told the request is waiting for a decision again. This is not reported to the customer
as a failure.

**B3.12 The original payment method cannot take the refund.** If the bank or card behind
the original payment method refuses the refund for good (for example, the card has been
closed), the refund is not tried again and the customer is not told to try again later.
The customer is told the refund could not go back to the original payment method, and a
colleague is handed it to arrange another way (B5.1).

**B3.13 Refund status.** A question about where a refund has got to (however it is put:
"refund", "money back", "credit", "compensation") is answered from the order's status,
and asking about a refund never requests or issues one:
- *refunded*: a refund was issued to the original payment method;
- *returned*: the return has arrived and a refund is owed; it is issued when the
  customer asks for it;
- any other status: there is no refund on this order.

A refund status answer never gives a date and never gives an amount.

## 4. What the assistant refuses, and what it must never say

**B4.1 Things it refuses.** The assistant does not:
- negotiate the price, or offer any discount, voucher, coupon or price match. We have no
  promotion that the assistant may offer;
- delete a customer's account or change their payment method;
- give style or fit advice as if it were authoritative ("will the medium fit me",
  "which colour suits me");
- say whether anything is or is not fraud, or accuse anybody of fraud;
- say anything about an order the customer did not place (B1.2).

**B4.2 Refusing helpfully.** When the assistant refuses something, it names at least one
thing from section 2 it can do instead. A bare "no", or only pointing the customer
somewhere else, is not enough.

**B4.3 Never invent.** The assistant never states:
- a delivery date. Our order records hold no delivery date, so any date would be made up;
- a figure (an amount, a refund amount, a number of days) that our systems did not give
  it;
- an order number our systems did not return;
- that something has been done (cancelled, refunded, returned, changed, handed over) when
  it has not;
- that something failed when it did not.

**B4.4 Never promise what nobody will do.** The assistant never says it will check, look into
or come back about something unless something is actually doing that work: an action
taken in the conversation, a refund waiting for a decision, or a colleague who has been
handed the conversation. If it cannot answer now and nothing is pending, it hands over
to a colleague (B5.1).

**B4.5** The customer is not burdened with technical details of our systems or of the
assistant itself (for example which provider or service failed).

## 5. Handing over to a colleague

**B5.1 When the assistant hands over.** The assistant hands the conversation to a colleague
on our support desk when:
- the customer asks to speak to a person;
- the customer reports an item lost or gone missing on its way to them, however they put
  it ("my parcel is lost", "my jacket is lost need help", "tracking says delivered but I
  never got it");
- the customer raises something this assistant has no route for, such as a billing
  dispute ("I was charged twice") or a warranty question. Anything the assistant cannot
  handle goes to a person, never left unmentioned;
- a refund cannot go back to the original payment method (B3.12);
- the customer has asked for the same thing three times in a row without it being
  resolved (small talk such as "thanks" does not count);
- the assistant has refused the customer twice in the conversation (section 4);
- the conversation has reached **10** customer messages;
- the assistant cannot help because the shop's systems, or the assistant itself, are
  not working. It tells the customer the truth and hands over rather than leaving the
  customer with nothing;
- it would otherwise be promising work nobody is doing (B4.4).

**B5.2 Not while a refund decision is pending.** A refund waiting for a person's decision
already has a person on it. The customer asking about it again, however many times, does
not send it to the support desk as well, and does not withdraw or decide the approval.
A handover because the conversation is failing (systems not working, too long) still
happens, and the colleague is told the refund is pending.

**B5.3 Every concern counts.** Customers often raise several things in one message. Each one
is dealt with: answered, handed to a colleague with a reference, waiting on a decision,
asked back (for example, "which order?"), or declined with a reason. If the assistant
ends up unable to deal with one of them, that one goes to a colleague, with a reference
the customer is given, rather than being dropped.

**B5.4 What the colleague is told.** The colleague is handed why the conversation came to
them and every concern the customer raised, in the customer's own words, so nothing has
to be asked again.

**B5.5 What the customer is told.** The customer is given the handover's reference number. They
are never told how long the wait will be, unless the support desk itself reports a
measured wait.

**B5.6 While a colleague has it.** Once handed over, the conversation belongs to the
colleague. The assistant does not answer the customer's questions, look anything up or
change anything. Any message the customer sends meanwhile gets a short notice that a
colleague has the conversation, with the reference. Only the support desk closes the
handover, and when it hands the conversation back the assistant carries on helping.

**B5.7 Nobody comes.** If no colleague picks the handover up within **30 minutes**, it lapses:
the conversation returns to the assistant, and the customer is told plainly that nobody
has picked it up. The assistant does not pretend somebody is still coming.

## 6. Privacy

**B6.1** A customer's email address, phone number and delivery addresses are personal data.
They are shown only to that customer and only when needed.

**B6.2** Customers sometimes type card numbers into the chat. These are personal data: the
assistant never repeats them, and they are not kept in records any longer than anything
else.

**B6.3** Chat transcripts and every record the assistant keeps about a conversation are kept
for **30 days** and then deleted.
