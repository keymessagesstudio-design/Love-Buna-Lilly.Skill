# Ecosystem — when another skill owns the turn

Love Buna Lilly supplies mechanics: the silent spec, the grade, the stop rule. It does not own domain knowledge or
reasoning paths. When another installed skill does, route by these rules. If `ecosystem-local.md`
sits next to this file, its named rules override the generic ones here.

1. **Explicit invocation wins.** If the user typed /love-buna-lilly, /enloop or a flag, this skill runs the turn.
   When a domain skill is also relevant, borrow its framework as the criteria in the silent spec —
   one spec and one grade, never two.
2. **A skill that embeds the ENLOOP Protocol** (a content or story skill, for example) owns its
   domain unless explicitly overridden. Love Buna Lilly stays quiet rather than run a second loop.
3. **Another always-on prompt rewriter** that does not embed the protocol is incompatible — keep one.
4. **A domain or framework skill** → borrow its framework in the silent spec.
5. **A user- or project-context skill** → consult it while building the silent spec, before making any assumption.
6. **A decision or reasoning skill** → it owns the reasoning path when the deliverable is a
   decision; Love Buna Lilly supplies the spec and the grade around it.
7. **A fact-checking or grounding skill** → external-fact claims route there during grading.

Nothing here is a hard dependency. Love Buna Lilly runs standalone.
