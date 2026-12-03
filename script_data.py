"""
script_data.py  --  coachingg101 | Equilibrium: Kc, Kp, Factors, Gibbs & Entropy
Seven bite-sized mini-episodes (~1-2 min each), 3 beats per bite.

Schema (one TTS clip per segment):
    id    -> audio file name AND key in media/audio/durations.json
    bite  -> mini-episode number (1-7)
    title -> heading shown on screen for that bite
    text  -> spoken narration (symbols spelled out for TTS)

Tag rules: [pause] after key questions/reveals, [slow down] only before a major takeaway.
"""

SEGMENTS = [
    # ------------------------------------------------------------------ BITE 1
    {
        "id": "b1_hook", "bite": 1, "title": "The Kc Expression",
        "text": (
            "Here's an exam trap that quietly steals marks every single year. "
            "Two students write an equilibrium expression for the same reaction. "
            "One gets full marks. The other gets zero. "
            "The difference? Powers. "
            "Let's fix that, right now."
        ),
    },
    {
        "id": "b1_rule", "bite": 1, "title": "The Kc Expression",
        "text": (
            "Take a general reaction: small a A plus small b B, in equilibrium with small c C plus small d D. "
            "K c is products over reactants. "
            "Concentration of C to the power c, times concentration of D to the power d, "
            "all divided by concentration of A to the power a, times concentration of B to the power b. "
            "Square brackets just mean concentration, in moles per decimetre cubed. "
            "And here's the key: each power is the number in front of that species in the balanced equation. "
            "Not the number of atoms. Not a guess. The coefficient."
        ),
    },
    {
        "id": "b1_check", "bite": 1, "title": "The Kc Expression",
        "text": (
            "Pause and predict. The Haber process: N two, plus three H two, in equilibrium with two N H three. "
            "Write K c. [pause] "
            "Products on top: N H three, squared. "
            "Reactants underneath: N two, and H two cubed. "
            "So K c equals N H three squared, over N two times H two cubed. "
            "See how the two in front of ammonia becomes a power, and the three in front of hydrogen becomes a cube?"
        ),
    },
    # ------------------------------------------------------------------ BITE 2
    {
        "id": "b2_hook", "bite": 2, "title": "Units of Kc",
        "text": (
            "Nobody warns you about this. K c doesn't always have units, "
            "and when it does, they can look really strange. "
            "Examiners love that. "
            "So here's the trick: you never memorise units. You derive them."
        ),
    },
    {
        "id": "b2_derive", "bite": 2, "title": "Units of Kc",
        "text": (
            "Back to the Haber expression. Now drop the units in. "
            "On top: mol per decimetre cubed, all squared. That's mol squared, decimetre minus six. "
            "Underneath: mol per decimetre cubed, times mol per decimetre cubed, cubed. "
            "That's mol to the four, decimetre minus twelve. "
            "Now cancel. Mol squared over mol to the four leaves mol minus two. "
            "Decimetre minus six over decimetre minus twelve leaves decimetre to the six. "
            "So K c has units mol minus two, decimetre to the six."
        ),
    },
    {
        "id": "b2_check", "bite": 2, "title": "Units of Kc",
        "text": (
            "Your turn. H two plus I two, in equilibrium with two H I. What are the units of K c? [pause] "
            "On top: concentration squared. Underneath: concentration times concentration, also squared. "
            "Everything cancels. K c has no units. "
            "Here's the shortcut: count the powers on top, minus the powers on the bottom. "
            "If they match, no units at all."
        ),
    },
    # ------------------------------------------------------------------ BITE 3
    {
        "id": "b3_hook", "bite": 3, "title": "Heterogeneous Kc",
        "text": (
            "Picture a noisy party. The guests moving around make all the noise. "
            "The ones stuck in the corner? They don't count. "
            "In equilibrium, solids are those guests in the corner."
        ),
    },
    {
        "id": "b3_rule", "bite": 3, "title": "Heterogeneous Kc",
        "text": (
            "A homogeneous equilibrium has everything in the same phase. "
            "A heterogeneous one mixes phases, like a solid and a gas. "
            "And the rule is simple: solids and pure liquids never go into the K c expression, "
            "because their concentration stays essentially constant. "
            "Only gases and aqueous species make the cut."
        ),
    },
    {
        "id": "b3_check", "bite": 3, "title": "Heterogeneous Kc",
        "text": (
            "Spot the disappearing species. "
            "Solid calcium carbonate breaks down into solid calcium oxide, plus carbon dioxide gas. "
            "Which ones vanish from K c? [pause] "
            "Both solids. Calcium carbonate and calcium oxide are gone. "
            "K c is just the concentration of carbon dioxide, in moles per decimetre cubed."
        ),
    },
    # ------------------------------------------------------------------ BITE 4
    {
        "id": "b4_hook", "bite": 4, "title": "Partial Pressure",
        "text": (
            "In a gas mixture, everyone shares the same container. "
            "But they don't share the pressure equally. "
            "Each gas pushes with its own slice of the total. "
            "That slice is its partial pressure."
        ),
    },
    {
        "id": "b4_rule", "bite": 4, "title": "Partial Pressure",
        "text": (
            "Two steps. First, mole fraction: moles of your gas, divided by total moles. "
            "Second, partial pressure: mole fraction times total pressure. "
            "And the partial pressures always add back up to the total pressure, "
            "which makes a brilliant self-check."
        ),
    },
    {
        "id": "b4_work", "bite": 4, "title": "Partial Pressure",
        "text": (
            "Let's try one. A mixture has zero point five one moles of nitrogen, "
            "zero point two eight moles of hydrogen, and zero point five two moles of ammonia, "
            "at a total pressure of two point three five atmospheres. "
            "Find the partial pressure of hydrogen. [pause] "
            "Total moles: zero point five one, plus zero point two eight, plus zero point five two, is one point three one. "
            "Mole fraction of hydrogen: zero point two eight over one point three one, about zero point two one four. "
            "Multiply by two point three five atmospheres. "
            "Partial pressure of hydrogen is about zero point five zero atmospheres."
        ),
    },
    # ------------------------------------------------------------------ BITE 5
    {
        "id": "b5_hook", "bite": 5, "title": "The Kp Expression",
        "text": (
            "K c uses concentrations. But for gases, chemists often use pressures instead. "
            "Same idea, new letter. Meet K p."
        ),
    },
    {
        "id": "b5_rule", "bite": 5, "title": "The Kp Expression",
        "text": (
            "K p has exactly the same layout as K c. Products over reactants, each to the power of its coefficient. "
            "The only change: partial pressures instead of square brackets. "
            "For the Haber process, K p equals p N H three, squared, over p N two, times p H two, cubed. "
            "Units? Kilopascals squared, over kilopascals times kilopascals cubed. "
            "That cancels down to kilopascals to the minus two."
        ),
    },
    {
        "id": "b5_check", "bite": 5, "title": "The Kp Expression",
        "text": (
            "Predict the units. Two S O two, plus O two, in equilibrium with two S O three. [pause] "
            "On top: kilopascals squared. Underneath: kilopascals squared, times kilopascals, so kilopascals cubed. "
            "Net result: kilopascals to the minus one. "
            "And heterogeneous K p follows the same rule as before. Solids are out. "
            "For calcium carbonate decomposing, K p is simply the partial pressure of carbon dioxide, in kilopascals."
        ),
    },
    # ------------------------------------------------------------------ BITE 6
    {
        "id": "b6_hook", "bite": 6, "title": "What Changes K?",
        "text": (
            "Here's a question that trips up strong students. "
            "You squeeze the container. The equilibrium shifts. So K must change, right? [pause] "
            "Wrong. Hold that thought."
        ),
    },
    {
        "id": "b6_conc_pressure", "bite": 6, "title": "What Changes K?",
        "text": (
            "Change the concentration or the pressure, and the position of equilibrium moves. "
            "The system rebalances itself. "
            "But K c and K p stay exactly the same, because the ratio simply recovers. "
            "And a catalyst? It speeds up the forward and backward reactions equally. "
            "Same position, same K. You just arrive sooner."
        ),
    },
    {
        "id": "b6_temp", "bite": 6, "title": "What Changes K?",
        "text": (
            "So what does change K? Temperature. And only temperature. "
            "If the forward reaction is exothermic, heat is a product. "
            "Raise the temperature, the equilibrium shifts backwards, and K falls. "
            "If the forward reaction is endothermic, raise the temperature and K rises. "
            "Quick prediction. The Haber process is exothermic. Heat it up. Does K go up or down? [pause] "
            "Down. [slow down] "
            "Concentration, pressure, catalyst: position maybe, K never. Only temperature changes K."
        ),
    },
    # ------------------------------------------------------------------ BITE 7
    {
        "id": "b7_hook", "bite": 7, "title": "Gibbs, Entropy and K",
        "text": (
            "Will a reaction actually happen? "
            "Thermodynamics gives a verdict, and K is its messenger."
        ),
    },
    {
        "id": "b7_eq", "bite": 7, "title": "Gibbs, Entropy and K",
        "text": (
            "Here's the link. Delta G equals minus R T natural log of K. "
            "R is eight point three one joules per kelvin per mole, and T must be in kelvin. "
            "Watch the units: delta G comes out in joules per mole, so divide by a thousand for kilojoules. "
            "A reaction is feasible when delta G is less than or equal to zero. "
            "And that happens when K is large."
        ),
    },
    {
        "id": "b7_entropy", "bite": 7, "title": "Gibbs, Entropy and K",
        "text": (
            "Now the entropy story. "
            "Delta S of the surroundings equals minus delta H over T. "
            "An exothermic reaction dumps heat into the surroundings, so their entropy rises. "
            "Add the system's entropy and you get the total: "
            "delta S total equals R natural log of K. "
            "Same verdict, told twice, because delta G equals minus T times delta S total."
        ),
    },
    {
        "id": "b7_check", "bite": 7, "title": "Gibbs, Entropy and K",
        "text": (
            "Last prediction. What if K equals exactly one? "
            "Natural log of one is zero. So delta G is... [pause] "
            "Zero. Perfectly balanced. "
            "Small K means delta G is positive, so the reaction is not feasible. "
            "[slow down] "
            "Large K means negative delta G, positive total entropy change, and a reaction that goes."
        ),
    },
]

# Convenience lookups used by scene.py / narrate.py
SEGMENT_IDS = [s["id"] for s in SEGMENTS]
BITES = sorted({s["bite"] for s in SEGMENTS})
