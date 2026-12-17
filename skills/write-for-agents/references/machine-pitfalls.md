# What a machine misreads

The book (chapter 12) names five places where guidance written for people fails an agent. Use them to mark the guidance.

| Pitfall | What it looks like | Question that fixes it |
|---|---|---|
| **Broken structure** | A PDF whose tables, columns or lists come apart when read as text; rows no longer match | "Can you share the original table, or confirm which value belongs to which row?" |
| **Undefined word** | *significant*, *reasonable*, *fast*, *defective*, *warm*, *professional* | "What does this mean in practice? Give the line or an example on each side." |
| **Exception only experienced staff know** | "Usually…", "in principle…", or nothing at all where everyone knows a special case | "When is this rule not followed? Which customer or situation gets an exception, and who decides?" |
| **Appeal to judgement** | "Use your judgement", "case by case", "as appropriate" | "Which cases have you decided recently, and how? Where is the line?" |
| **No rule for asking a human** | The guidance never says when to stop | "When should the agent hand over, to whom, and may it answer 'I don't know'?" |

Two further checks:

- **System data inside guidance.** Prices, customer data, stock, order status. These stay in the system. The file keeps only how they are interpreted.
- **A limit that must hold even if the agent errs.** Refund limits, discounts, access to personal data. Write it in the file and say that it must also be set in the system.

## Writing rules for agents

- Imperative, one rule per line: "Use the informal 'sinä' unless the customer uses 'te'."
- Checkable: someone can look at an output and say whether the rule was followed.
- Examples beat rules: three good and three bad examples teach tone better than any adjective.
- Say what to do when unsure: hand over, to whom, or answer "I don't know".
- Refer to other files instead of repeating them: "Refund limits: see authority-limits.md."

## Finnish output

When the user writes in Finnish, the file is written in Finnish using the glossary terms. Write full, explanatory sentences. Avoid consultant words (hyödyntää, mahdollistaa, toteuttaa, kokonaisvaltainen, laadukas, and "ratkaisu" as a vague noun for a product) unless the owner uses them as quoted examples.
