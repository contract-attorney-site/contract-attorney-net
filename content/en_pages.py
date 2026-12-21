# -*- coding: utf-8 -*-
"""English content for the /en/ tree."""

EN_HOME = {
    "title": "Contract Drafting and Review in Arabic and English | Contract Lawyer",
    "desc": "Contract drafting, review and legal correspondence for companies and individuals across the Gulf and the wider Arab region. Fixed scope, remote delivery.",
    "h1": "Contract drafting and review that holds up when something goes wrong",
    "answer_html": """<p class="q">What do we do?</p>
      <p>We draft and review commercial, employment, supply, service and technology contracts for companies and individuals, and we write the legal correspondence that supports them. You send the facts; we send a document you can sign and a note on the clauses that need your attention.</p>""",
    "hero": True,
    "crumbs": None,
    "body_html": """    <section>
      <h2>1. What we do, and for whom</h2>
      <p>One document at a time: a commercial contract, an employment contract, a non-disclosure agreement, a legal notice, or a review of a contract you have already been given. Our clients are usually a small or mid-sized company, an owner who signs contracts repeatedly, or an individual holding a contract that needs an independent reading before signing.</p>
      <p>The work is delivered remotely. We draft in Arabic, in English, or in both, and we agree the governing law before drafting starts rather than after.</p>
    </section>

    <section>
      <h2>2. Why a template is not enough</h2>
      <p>A template does not know your business, your payment terms, or what happens when a delivery is late. It looks complete and leaves the important details to be worked out after a dispute has already started, which is the worst possible moment to write them.</p>
      <p>We start from five questions: who the parties are and in what capacity they sign, what exactly is being delivered, how the fee is calculated and paid, what the timeline is, and what happens if either side fails to perform. The written answers to those five questions are half the contract.</p>
    </section>

    <section>
      <h2>3. How we work: four steps</h2>
      <div class="steps">
        <div class="step"><div class="step-n">1</div><div class="step-t">You describe the relationship</div><div class="step-d">You send the facts over WhatsApp: the parties, the deal, and any document you already have.</div></div>
        <div class="step"><div class="step-n">2</div><div class="step-t">We send a checklist</div><div class="step-d">A short list of what we need before drafting, so nothing is discovered halfway through.</div></div>
        <div class="step"><div class="step-n">3</div><div class="step-t">We draft and explain</div><div class="step-d">You receive the document plus a note on the clauses that carry risk for you.</div></div>
        <div class="step"><div class="step-n">4</div><div class="step-t">One revision round</div><div class="step-d">We adjust the text against your comments, then you sign.</div></div>
      </div>
    </section>

    <section>
      <h2>4. The seventeen services</h2>
      <p>Each service has its own page explaining what it covers, who it suits, and what you receive:</p>
      <ul class="svc-list">{SERVICES}</ul>
    </section>

    <section>
      <h2>5. What you receive</h2>
      <ul>
        <li>The document in Word and PDF, ready to sign.</li>
        <li>A one-page note on the clauses that need attention before signing.</li>
        <li>A table of obligations: who does what, and by when.</li>
        <li>One revision round included, against your comments.</li>
      </ul>
    </section>

    <section>
      <h2>6. What the service does not include</h2>
      <p>We do not appear before courts, and we do not provide litigation representation. If a matter needs a court filing or a hearing, we say so and explain what a licensed lawyer in that jurisdiction can do.</p>
      <p>We also do not guarantee an outcome. A well-drafted contract reduces ambiguity and gives you a documented position; it cannot promise that the other side performs.</p>
    </section>

    <section>
      <h2>7. Confidentiality</h2>
      <p>What you send is used to draft your document and nothing else. We can sign a non-disclosure agreement before you send sensitive details, and we keep client files separate.</p>
    </section>""",
    "related": [("All services", "services.html"), ("Sample clauses", "samples.html"), ("Contact", "contact.html")],
    "faqs": [
        ("How long does a contract take?", "Typically 48 hours from receiving complete information. Contracts with technical annexes or several parties take longer, and we agree the timeline before starting."),
        ("Do you work with clients outside Egypt?", "Yes. The service is delivered remotely to clients in Saudi Arabia, the Gulf and across the Arab region, and we agree the governing law in each document."),
        ("Can you draft in English?", "Yes. We draft in Arabic, English, or both, and we keep both versions consistent when the contract is bilingual."),
        ("Is this legal advice for my case?", "This site is informational. A legal opinion on your situation needs a review of your facts and documents, which is a separate engagement."),
    ],
    "cta": "Send the facts and the document you have, and we will reply with the next step.",
}

EN_SERVICES_HUB = {
    "title": "Contract Services: 17 Document Types | Contract Lawyer",
    "desc": "Seventeen contract services: commercial contracts, employment, supply, services, technology, NDA, memorandum of understanding, review and legal correspondence.",
    "h1": "Contract services: seventeen document types, one drafting standard",
    "answer_html": """<p class="q">Which service do I need?</p>
      <p>Start from the document you need, not from the name of a legal category. If you are hiring, it is an employment contract. If you are buying or selling goods, it is supply. If you are exchanging confidential information before a deal, it is a non-disclosure agreement. Each page below explains what the document covers and what you receive.</p>""",
    "hero": False,
    "crumbs": [("Home", ""), ("Services", None)],
    "body_html": """    <section>
      <h2>1. Commercial and corporate documents</h2>
      <ul class="svc-list">{SERVICES_COMMERCIAL}</ul>
      <p>Commercial contracts carry the payment terms, the delivery obligations and the dispute route. The drafting work is mostly about what happens when performance slips, not about the opening paragraphs.</p>
    </section>

    <section>
      <h2>2. Employment and people documents</h2>
      <ul class="svc-list">{SERVICES_PEOPLE}</ul>
      <p>Employment documents need to match the labour law that governs them. A clause copied from another country can be unenforceable, and an unenforceable clause is worse than no clause because it creates false confidence.</p>
    </section>

    <section>
      <h2>3. Technology and marketing documents</h2>
      <ul class="svc-list">{SERVICES_TECH}</ul>
      <p>These contracts combine deliverables with intellectual property. The scope, the acceptance criteria and the ownership of what is produced decide most disputes before they start.</p>
    </section>

    <section>
      <h2>4. Review, correspondence and advice</h2>
      <ul class="svc-list">{SERVICES_ADVISORY}</ul>
      <p>If a contract already exists, the work is a review with a written list of what to change and why. If a relationship has broken down, the work is usually a legal notice or a reply to one.</p>
    </section>

    <section>
      <h2>5. How to choose</h2>
      <p>Read the page for the document closest to your situation. If two pages seem to fit, the difference is usually in who carries the risk: a services contract puts delivery risk on the provider, a supply contract puts conformity risk on the seller.</p>
    </section>""",
    "faqs": [
        ("Can I combine two services?", "Yes. A single engagement often covers a main contract and an annex, or a contract and the notice that follows it."),
        ("Do you review contracts drafted by another lawyer?", "Yes. A review is a separate service with its own written output."),
        ("What if I do not know which document I need?", "Describe the relationship and we will point to the right document before any drafting starts."),
    ],
    "cta": "Tell us the document you need and the country it will be performed in.",
}

EN_ABOUT = {
    "title": "About the Practice | Contract Lawyer",
    "desc": "A contract drafting and review practice working remotely with companies and individuals across the Gulf and the wider Arab region, with 20 years of practice.",
    "h1": "About the practice: one team, one drafting standard",
    "answer_html": """<p class="q">Who writes your contracts?</p>
      <p>The work is done by the contract team at Contract Lawyer: a group focused on drafting, reviewing and explaining contracts, with more than 20 years of practice in contract and commercial work. Every document follows the same standard: defined scope, defined payment, defined exit.</p>""",
    "hero": False,
    "crumbs": [("Home", ""), ("About", None)],
    "body_html": """    <section>
      <h2>1. What we do</h2>
      <p>We draft and review contracts and write the correspondence that supports them. We work with companies, founders and individuals, and we deliver remotely, which means the whole engagement can run over documents and messages without a meeting room.</p>
    </section>

    <section>
      <h2>2. How we work</h2>
      <ul>
        <li>We ask for the facts in writing before drafting.</li>
        <li>We agree the governing law and the language before the first draft.</li>
        <li>We send a note explaining the clauses that carry risk, not just the document.</li>
        <li>We keep the scope fixed, so a request does not quietly become a different project.</li>
      </ul>
    </section>

    <section>
      <h2>3. What we do not do</h2>
      <p>We do not appear in court and we do not promise outcomes. If your matter needs representation, we say so early and explain what a licensed lawyer in that jurisdiction handles.</p>
    </section>

    <section>
      <h2>4. Languages and jurisdictions</h2>
      <p>We draft in Arabic and English, and we work with contracts governed by the laws of Saudi Arabia, the UAE, Kuwait, Qatar, Egypt and other Arab jurisdictions. Where a document needs local registration or notarisation, we flag it before signature rather than after.</p>
    </section>

    <section>
      <h2>5. Confidentiality</h2>
      <p>Client documents are used for the engagement only. We can sign a non-disclosure agreement before receiving sensitive material, and we do not publish client names or contract content.</p>
    </section>""",
    "related": [("All services", "services.html"), ("Sample clauses", "samples.html"), ("Contact", "contact.html")],
    "faqs": [
        ("Do you work with individuals or only companies?", "Both. Individuals usually need an employment contract review, a lease, or a contract they have been asked to sign."),
        ("How is the work delivered?", "Remotely: documents in Word and PDF, with a written note and one revision round."),
        ("Can you sign an NDA first?", "Yes, before you send sensitive material."),
    ],
    "cta": "Send a short description of your matter and we will reply with the next step.",
}

EN_CONTACT = {
    "title": "Contact | Contract Lawyer",
    "desc": "Contact the contract team on WhatsApp to start a drafting, review or correspondence request. Remote delivery across the Gulf and the wider Arab region.",
    "h1": "Contact: send the facts, get the next step",
    "answer_html": """<p class="q">How do I start?</p>
      <p>Send a short message describing the document you need, the parties, and the country where it will be performed. If you already have a draft, attach it. We reply with the information we need and the timeline before any work starts.</p>""",
    "hero": False,
    "crumbs": [("Home", ""), ("Contact", None)],
    "body_html": """    <section>
      <h2>1. What to send first</h2>
      <ul>
        <li>The type of document: contract, review, notice, or advice.</li>
        <li>Who the parties are, and in what capacity they sign.</li>
        <li>The country whose law will govern the document.</li>
        <li>Any draft, annex or correspondence you already have.</li>
      </ul>
    </section>

    <section>
      <h2>2. How we reply</h2>
      <p>We reply with a short list of what we still need and the timeline. If the matter is outside what we do, we say so instead of taking it on.</p>
    </section>

    <section>
      <h2>3. Languages</h2>
      <p>Arabic and English. A bilingual contract is drafted in both languages with a clause stating which version prevails if they diverge.</p>
    </section>

    <section>
      <h2>4. Before you send documents</h2>
      <p>If the material is sensitive, ask for a non-disclosure agreement first. Do not send identity documents or bank details unless a specific clause requires them.</p>
    </section>""",
    "related": [("All services", "services.html"), ("Sample clauses", "samples.html"), ("About the practice", "about.html")],
    "faqs": [
        ("What is the fastest way to reach you?", "WhatsApp, using the button on this page."),
        ("Do you take urgent work?", "Sometimes. Say it is urgent in the first message, and we will confirm whether the timeline is possible."),
        ("Can we speak by call?", "Yes, after the initial written description, so the call is used for decisions rather than background."),
    ],
    "cta": "Open WhatsApp and describe the document you need.",
}

EN_PRIVACY = {
    "title": "Privacy Policy | Contract Lawyer",
    "desc": "What data we collect when you request a service, how we use it, how long we keep it, and your rights of access and deletion.",
    "h1": "Privacy policy: six points on how we handle your data",
    "answer_html": """<p class="q">What data do we collect and how is it used?</p>
      <p>We collect only what you send in order to perform your request: contact details, the description of the matter, and the documents you provide. We use it to draft or review your document and to reply to you, and we do not sell it or share it for marketing.</p>""",
    "hero": False,
    "crumbs": [("Home", ""), ("Privacy policy", None)],
    "body_html": """    <section>
      <h2>1. What we collect</h2>
      <ul>
        <li>Contact details you send over WhatsApp.</li>
        <li>The description of the matter and any documents you attach.</li>
        <li>Technical data from the site: pages visited, without identifying you.</li>
      </ul>
    </section>

    <section>
      <h2>2. Why we collect it</h2>
      <p>To draft, review or answer, and to keep a record of the engagement. Nothing else.</p>
    </section>

    <section>
      <h2>3. How long we keep it</h2>
      <p>For the duration of the engagement and a limited period afterwards for reference, unless the law requires a longer retention period or you ask for deletion.</p>
    </section>

    <section>
      <h2>4. Who sees it</h2>
      <p>The team working on your document. We do not share client documents with third parties for their own purposes.</p>
    </section>

    <section>
      <h2>5. Your rights</h2>
      <p>You can ask for a copy of what we hold, ask for correction, or ask for deletion where the law allows it.</p>
    </section>

    <section>
      <h2>6. Contact</h2>
      <p>For any request about your data, contact us on WhatsApp using the button on this page.</p>
    </section>""",
    "related": [("All services", "services.html"), ("About the practice", "about.html"), ("Contact", "contact.html")],
    "faqs": [
        ("Do you use cookies?", "The site uses only what is needed to serve the pages. No advertising cookies."),
        ("Can you delete my documents?", "Yes, on request, unless a legal retention obligation applies."),
        ("Do you share documents with third parties?", "No. Documents are used for the engagement and are not shared for anyone else's purposes."),
        ("Where is my data stored?", "With the tools used to do the work, under access limited to the team working on your file."),
    ],
    "cta": None,
}

EN_SAMPLES = {
    "title": "Sample Contract Clauses | Contract Lawyer",
    "desc": "Six clauses quoted from our contract templates: mutual NDA, full-time employment, and maintenance. Party names, amounts and dates are removed.",
    "h1": "Sample clauses: six excerpts from three templates",
    "answer_html": """<p class="q">What are these excerpts?</p>
      <p>They are illustrative excerpts quoted from contract templates we work with, published as written and trimmed only of party data. Any party names, numbers, amounts, dates or data fields have been removed from the excerpts, and the full version is available on request.</p>""",
    "hero": False,
    "crumbs": [("Home", ""), ("Samples", None)],
    "body_html": """    <section>
      <h2>1. What this page is, and what it is not</h2>
      <p>This page shows selected clauses from three templates we use: a mutual non-disclosure agreement, a full-time employment contract, and a maintenance contract. The point is to let you read the drafting style before requesting a template or a bespoke document.</p>
      <p>It is not a complete template and not legal advice. A clause that fits one situation may not fit another, because statutes differ between countries and because the facts of each relationship differ.</p>
      <p>Each excerpt appears as it stands in the template, after removing anything that identifies a party, an amount, a date or a data field. Removed text is marked with the ellipsis mark in place.</p>
    </section>

    <section>
      <h2>2. From a mutual non-disclosure agreement</h2>
      <p>An NDA protects the information before it protects the contract, because information disclosed in a failed negotiation survives the negotiation. These two clauses close the most common gaps.</p>
      <blockquote>"This Agreement and its interpretation and performance shall be governed by the laws in force in the State of … , and the courts of the State of … shall have exclusive jurisdiction over any dispute arising out of or connected with its interpretation or performance."</blockquote>
      <p>The first clause fixes the governing law and the forum. Without it, choosing where to claim becomes a second dispute on top of the first.</p>
      <blockquote>"No liquidated damages shall be due under this Agreement for delay in payment of a sum of money, and compensation shall be limited to actual loss proved to have occurred, its cause and its amount."</blockquote>
      <p>The second fixes the consequence of breach: proved loss, not an estimate. Written this way, it removes claims built on assumed figures.</p>
    </section>

    <section>
      <h2>3. From a full-time employment contract</h2>
      <p>In employment contracts, most arguments are about interpretation when the law or the working arrangement changes. These two clauses deal with that before it happens.</p>
      <blockquote>"Terms used in this Contract shall be interpreted according to their meaning in the applicable law and related legislation, and the headings in this Contract are for guidance only."</blockquote>
      <p>The clause keeps headings from being read as obligations, and sends interpretation back to the governing law, which matters in contracts translated from another jurisdiction.</p>
      <blockquote>"If any provision of this Contract conflicts with a mandatory rule of the applicable law, the rule shall apply and the remaining provisions shall stay in force."</blockquote>
      <p>The second protects the rest of the contract from falling with one invalid clause. Without it, the whole document can be argued away, which harms both sides.</p>
    </section>

    <section>
      <h2>4. From a maintenance contract</h2>
      <p>Maintenance contracts are tested at the first breakdown, not at signature. These two clauses define the edge of the scope and the record of each visit.</p>
      <blockquote>"Substantial modification, replacement of the equipment, or any change to its capacity or operating method falls outside the scope of maintenance unless agreed separately in writing."</blockquote>
      <p>The clause separates maintenance from upgrade. Without that line, every development request becomes a claim under the existing contract and the dispute moves from performance to scope.</p>
      <blockquote>"A report shall be drawn up for each visit, signed by the technician and presented to the client, stating the work carried out and any observations noted."</blockquote>
      <p>The second turns each visit into a written record, which is what proves performance later and what reveals recurring faults before they become a full outage.</p>
    </section>

    <section>
      <h2>5. What was removed</h2>
      <ul>
        <li>Party names and any identifying data.</li>
        <li>Amounts, percentages and payment dates.</li>
        <li>Dates, contract terms and deadlines.</li>
        <li>Addresses, registration numbers and contact details.</li>
      </ul>
      <p>Removing them does not change the meaning of the clause, and it keeps any party's data out of a public page. That is why removed text appears as an ellipsis mark in place rather than the sentence being deleted.</p>
    </section>

    <section>
      <h2>6. How to request the full version</h2>
      <p>The full template is sent on request, once the document type and the country of performance are known, because drafting follows the governing law.</p>
      <p>If your contract needs clauses specific to your facts, the document is drafted for that situation rather than taken from a template. Read more about <a href="services/nda.html">non-disclosure agreements</a>, <a href="services/employment-contracts.html">employment contracts</a>, <a href="services/maintenance-contracts.html">maintenance contracts</a>.</p>
    </section>

    <section>
      <h2>7. In short</h2>
      <p>These excerpts show the method: one clause fixes the reference, one fixes the consequence, one fixes the boundary. A template is a starting point; the clause that protects you is the one written for your facts.</p>
    </section>""",
    "related": [("All services", "services.html"), ("About the practice", "about.html"), ("Contact", "contact.html")],
    "faqs": [
        ("Are the templates free?", "The excerpts on this page are free to read. The full version is sent on request once the document type and country are known."),
        ("Can I use a template as it is?", "A template is a starting point, not a final document. It is reviewed and adapted to the facts and the governing law."),
        ("Why were numbers and dates removed?", "Because they belong to real parties and are not published. The removal is marked with an ellipsis mark."),
        ("Is this page legal advice?", "No. It shows drafting style; an opinion needs your facts and documents."),
    ],
    "cta": "Send the document type and the country, and we will send the template or draft clauses for your case.",
}

# ---------------------------------------------------------------- services

RECEIVE = {
    "contract-review": ["A written list of the issues, ordered by financial impact, each with the clause reference and proposed replacement wording.",
                        "A one-page summary you can send to the other side, plus a short call to walk through the items that need a decision."],
    "legal-consultation": ["A written position: the routes open to you, what each one needs, and the order to take them in.",
                           "A list of the documents and dates the next step depends on, so nothing turns on memory."],
}

def _svc(slug, short, h1, title, desc, q, a, sections, faqs, related):
    body = []
    for i, (heading, paras) in enumerate(sections, start=1):
        body.append("    <section>")
        body.append("      <h2>%d. %s</h2>" % (i, heading))
        for p in paras:
            body.append("      <p>%s</p>" % p)
        body.append("    </section>")
    rcv = RECEIVE.get(slug, ["The document in Word and PDF, ready to sign, plus a short written note on the clauses that carry risk for you and one revision round against your comments.",
                             "If the document needs an annex, the annex is drafted with the same standard: measurable, dated, and consistent with the body of the contract."])
    n1 = len(sections) + 1
    n2 = len(sections) + 2
    rel = ("".join('<li><a href="%s">%s</a></li>' % (h, t) for t, h in related)
           + '<li><a href="services.html">All contract services</a></li>'
           + '<li><a href="samples.html">Sample clauses</a></li>'
           + '<li><a href="contact.html">Contact the team</a></li>')
    body.append("""    <section>
      <h2>What you receive</h2>
      <p>RECV1</p>
      <p>RECV2</p>
    </section>
    <section>
      <h2>Related pages</h2>
      <ul>REL</ul>
    </section>""".replace("N1", str(n1)).replace("N2", str(n2)).replace("REL", rel).replace("RECV1", rcv[0]).replace("RECV2", rcv[1]))
    return {
        "slug": slug, "short": short, "h1": h1, "title": title, "desc": desc,
        "answer_html": '<p class="q">%s</p><p>%s</p>' % (q, a),
        "hero": False,
        "crumbs": [("Home", ""), ("Services", "services.html"), (short, None)],
        "body_html": "\n".join(body),
        "faqs": faqs,
        "cta": "Send the facts and the country of performance, and we will reply with the next step.",
        "ar_equiv": "services/%s.html" % slug,
    }


EN_SERVICES = [
    _svc(
        "drafting-commercial-contracts",
        "Commercial contracts",
        "Commercial contracts: nine clauses that separate a working contract from a disputed one",
        "Commercial Contract Drafting for Companies | Contract Lawyer",
        "Commercial contract drafting: parties, subject matter, payment, delivery, liability, confidentiality, termination, governing law and dispute resolution.",
        "What does commercial contract drafting cover?",
        "It covers a complete commercial agreement between companies: who signs, what is delivered, how the fee is calculated and paid, when performance is due, what happens on breach, and how a dispute is resolved. The document is drafted from your facts, not from a generic template.",
        [
            ("What the document must settle first", [
                "Start with the five facts: the parties and their capacity to sign, the subject matter with measurable specifications, the fee and its triggers, the timeline, and the consequence of non-performance. Everything else in the contract is built on these.",
                "A contract that leaves the acceptance standard vague will be argued about at delivery, which is the moment when neither side wants to negotiate.",
            ]),
            ("The clauses that carry the risk", [
                "Liability caps, liquidated damages, force majeure, notice mechanics, and the rule for conflicts between the body and its annexes. These are the clauses that decide who pays when something goes wrong.",
                "We check that every cross-reference points to a clause that exists, and that every period is a number of days rather than an expression like 'in due course'.",
            ]),
            ("What you receive", [
                "The contract in Word and PDF, a table of obligations by party and date, and a short note on the clauses that need your attention before signing.",
                "One revision round is included, against your written comments.",
            ]),
        ],
        [
            ("Is a template enough for a small company?", "A template can start the conversation, but it does not know your payment terms, your delivery risk, or the law that governs you."),
            ("Can you draft in English?", "Yes, in Arabic, English, or both with a clause stating which version prevails."),
            ("Do you handle negotiation with the other side?", "We can revise against their comments; the negotiation itself stays with you unless agreed otherwise."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "employment-contracts",
        "Employment contracts",
        "Employment contracts: the nine elements that must be written before the first working day",
        "Employment Contract Drafting | Contract Lawyer",
        "Employment contract drafting: role, pay, hours, leave, probation, termination and end-of-service entitlements under the applicable labour law.",
        "What must an employment contract contain?",
        "At least nine elements: the parties and the signatory's authority, the role and duties, the pay and how it is calculated, working hours and rest, leave, probation, termination and entitlements, confidentiality, and the governing law. A missing element becomes an argument later.",
        [
            ("Role, duties and pay", [
                "A job title alone is not a scope of work. The duties section defines the core tasks, who gives instructions, and what falls outside the role.",
                "Pay needs the basic salary, any allowances, the payment date, and how a partial month is calculated. If there is a commission, write the formula: on what amount, due when, and what happens if the contract ends before collection.",
            ]),
            ("Probation, hours and leave", [
                "Write the probation period, what may happen during it, and a measurable standard for confirmation. An open standard such as 'if performance is satisfactory' is not a standard.",
                "Hours, rest days and overtime compensation must match the labour law that governs the contract; a clause imported from another country may be unenforceable.",
            ]),
            ("Termination and entitlements", [
                "Separate termination with notice, termination for cause without notice, and termination by agreement. Each has its own procedure and entitlements, and mixing them turns a simple exit into a claim.",
                "State when final entitlements are paid and what counts as a serious breach justifying immediate termination.",
            ]),
        ],
        [
            ("Can we use a template from another country?", "The structure transfers; the mandatory rules do not. Check the labour law that governs the employment."),
            ("Should probation be extendable?", "Only as far as the applicable law allows, and the extension should be written rather than assumed."),
            ("Is a non-compete clause enforceable?", "It depends on the jurisdiction and on how narrowly it is drawn. An absolute ban on working in the profession is usually unenforceable."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "websites-apps-contracts",
        "Websites and apps",
        "Website and app contracts: terms of use, privacy and ownership in one set",
        "Website and App Contracts | Contract Lawyer",
        "Contracts for websites and applications: terms of use, privacy policy, ownership of content and code, liability limits, account suspension and governing law.",
        "What documents does a website or app need?",
        "Three at least: terms of use that define the service and the rules, a privacy policy that explains what data is collected and why, and the development or licence agreement that settles who owns the code, the content and the data. Each answers a different question.",
        [
            ("Terms of use", [
                "The terms define the service, what is prohibited, who owns what, the limits of liability, and how accounts can be suspended. A suspension without a written rule is hard to defend.",
                "They also need an amendment mechanism: a silent change does not bind users, and a dated version is easier to prove.",
            ]),
            ("Privacy and data", [
                "The privacy policy explains what is collected, why, how long it is kept, and who sees it. It must match what the product actually does, because the gap between the text and the behaviour is used against you.",
                "If personal data crosses borders, say so, and name the safeguard that applies.",
            ]),
            ("Ownership of code and content", [
                "The development agreement should state when ownership of the code passes, what happens to third-party components and their licences, and what the client receives at handover: repository, database, credentials and documentation.",
                "Without that clause, the client keeps a working site but not the means to maintain it.",
            ]),
        ],
        [
            ("Do I need both terms and a privacy policy?", "Yes. They regulate different things: use of the service, and handling of data."),
            ("Who should own the code?", "Usually the client, on full payment, with third-party licences disclosed."),
            ("Can terms be updated later?", "Yes, with clear notice and a dated version; some jurisdictions require explicit acceptance for material changes."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "website-programming-contract",
        "Programming contracts",
        "Programming contracts: seven clauses that prevent late delivery and a partial handover",
        "Software Development Contract Drafting | Contract Lawyer",
        "Programming contract drafting: scope and deliverables, milestones, acceptance criteria, change control, intellectual property, handover and warranty.",
        "What should a software development contract contain?",
        "Seven things: a written scope with a deliverables list, milestones with dates, acceptance criteria that can be tested, a change control procedure, a rule for who signs off each milestone, ownership of intellectual property, a handover of code and accounts, and a warranty period after delivery.",
        [
            ("Scope and milestones", [
                "A scope is a list: pages, functions, languages, integrations and exclusions. Naming what is excluded prevents the argument that appears at the first new request.",
                "Milestones should end in something visible and testable, and payments should be tied to accepted milestones rather than to the passage of time.",
            ]),
            ("Acceptance and change control", [
                "Acceptance needs a standard: the functions work as specified, on named browsers, at an agreed speed, tested on real data. The client also needs a review window, otherwise a milestone stays open indefinitely.",
                "Changes should follow a written request with an estimate of impact on time and payment, approved before work starts.",
            ]),
            ("Handover and warranty", [
                "Handover is not a working link. It is source code, database, server and domain credentials, and operating documentation, with the domain registered in the client's name.",
                "The warranty covers defects in the implementation, not new features, and it should state a response time for critical faults.",
            ]),
        ],
        [
            ("Who owns the source code?", "By agreement, usually the client on full payment, with third-party components and their licences disclosed."),
            ("What if the developer is late?", "The contract needs a remedy: a grace period, then a reduction or termination with handover of completed work."),
            ("Do we need a separate maintenance agreement?", "Yes if the site needs updates; the warranty covers defects only."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "legal-correspondence",
        "Legal correspondence",
        "Legal correspondence: notices and replies that read as evidence",
        "Legal Notices and Correspondence | Contract Lawyer",
        "Legal notice drafting and replies: parties and addresses, dated facts, the contractual basis, a specific demand with a deadline, and proof of service.",
        "How is a legal notice drafted?",
        "It names the sender and the recipient precisely, sets out the facts with dates and documents, states the contractual or statutory basis of the claim, makes one specific demand with a deadline, and is served in a way that produces proof. A vague notice creates no right and weakens your position.",
        [
            ("Parties, facts and basis", [
                "The recipient must be named with the capacity to be bound, and the address must be one where service counts. A notice to a person without authority may not bind the company.",
                "Facts are listed chronologically with the document that proves each one, then the clause or rule relied on. Description and conclusion should stay separate.",
            ]),
            ("Demand, deadline and service", [
                "Ask for one clear thing, with a reasonable deadline and a stated consequence if it passes. Several unordered demands leave the reader without a decision to make.",
                "Service must produce proof: registered delivery, an official email with acknowledgement, or a formal record where that exists. Keep the notice, the annexes and the proof of service in one file.",
            ]),
            ("Replies and escalation", [
                "A reply follows the same discipline: address the demand, state your position, attach the documents, and make a defined offer if you make one.",
                "Avoid unintended admissions. A sentence written to explain a delay can be read as an acknowledgement of liability, and it cannot be withdrawn after sending.",
            ]),
        ],
        [
            ("Does a notice have to come from a lawyer?", "Not always, but a reviewed draft reduces errors in the facts and the demand, especially if the matter escalates."),
            ("Is email enough?", "If it is documented and the contract accepts it as a notice channel, usually yes. Name the official address in the contract."),
            ("What if the notice has no basis?", "Answer with specifics and references, and state what you offer; a bare denial rarely ends the dispute."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "mou",
        "Memorandum of understanding",
        "Memorandum of understanding: which clauses bind and which do not",
        "Memorandum of Understanding Drafting | Contract Lawyer",
        "MOU drafting: what is binding, confidentiality during negotiation, the scope of the proposed cooperation, duration, and how the memorandum ends.",
        "Is a memorandum of understanding binding?",
        "It depends on what the document says. The usual structure makes confidentiality and non-use binding while the cooperation itself stays non-binding, so neither side is committed to a deal before terms are agreed. That split should be written explicitly rather than inferred.",
        [
            ("Binding and non-binding parts", [
                "Mark each part: confidentiality, non-use of information and governing law are usually binding; the commercial terms remain subject to a later agreement.",
                "Say what happens if no agreement is reached, otherwise the memorandum is read as a promise to conclude one.",
            ]),
            ("Confidentiality during negotiation", [
                "Define what counts as confidential, limit the purpose to evaluating the proposal, and set a duration that survives the end of talks.",
                "Disclose in stages, and require a written request for each stage, so the memorandum does not become an open licence to your material.",
            ]),
            ("Duration and exit", [
                "Set the term, the renewal rule, and what happens to documents at the end: return, deletion, and a written confirmation.",
                "A memorandum without an exit is either ignored or litigated; neither outcome is useful.",
            ]),
        ],
        [
            ("Can an MOU be enforced?", "The binding clauses can, if they are drafted as obligations. The cooperation itself is usually not."),
            ("Should we sign before or after the first meeting?", "Sign the confidentiality part before detailed disclosure, not after."),
            ("What if the other side refuses to sign?", "That is information about the negotiation, and it changes how much you disclose."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "marketing-contracts",
        "Marketing contracts",
        "Marketing contracts: commission, KPIs and what happens when a deal is cancelled",
        "Marketing Contract Drafting | Contract Lawyer",
        "Marketing contract drafting: scope of work, measurable KPIs, commission and its trigger, cancellation and refunds, and ownership of campaign assets.",
        "How should a marketing contract define commission?",
        "By defining the lead, the moment commission is earned, what happens on cancellation or refund, how long the lead stays protected after the contract ends, and how the effort is proved. Without those five, commission is calculated on expectation rather than on a verifiable result.",
        [
            ("Leads and commission", [
                "Commission is paid on an identified lead, not on 'clients generated by marketing'. Define when a contact becomes a lead: first contact, a request for a proposal, or a qualified meeting.",
                "The trigger matters: signature, first payment, or full collection. Each choice assigns the risk of non-payment to a different party.",
            ]),
            ("KPIs that can be measured", [
                "Choose few indicators with a data source: reach, qualified leads, conversion, cost per lead. An indicator without a source cannot be proved.",
                "Write the reporting cadence and the review meeting, so the KPI becomes a management tool rather than a closing argument.",
            ]),
            ("Assets and exit", [
                "State who owns the creative assets and the ad accounts, and what is handed over at the end: files, access, and campaign data.",
                "Spend budget from the client's own account, kept separate from the agency fee, so the numbers stay traceable.",
            ]),
        ],
        [
            ("When is commission due?", "By agreement: on signature, on first payment, or on collection. Collection protects the client, signature protects the marketer."),
            ("What if the client cancels?", "A written refund rule by stage, rather than leaving it to discretion."),
            ("Who owns the ad account?", "The client, with the agency holding delegated access that is removed at the end."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "supply-contracts",
        "Supply contracts",
        "Supply contracts: specifications, inspection and what rejection does to the timeline",
        "Supply Contract Drafting | Contract Lawyer",
        "Supply contract drafting: measurable specifications, reference samples, inspection and acceptance, defect types, rejection and warranty.",
        "How do I protect the buyer in a supply contract?",
        "With six clauses: measurable specifications, a reference sample, an inspection procedure with an acceptance window, defined defect types, a right to replacement or rejection, and a warranty after acceptance. The most common loss comes from vague specifications plus implied acceptance when a period passes without objection.",
        [
            ("Specifications and samples", [
                "'High quality' is not a specification. A specification carries a grade, a standard, dimensions or a test method, and it belongs in an annex that can be updated without re-signing the body.",
                "Where a description cannot capture the requirement, a signed reference sample settles colour, texture and packaging disputes.",
            ]),
            ("Inspection and acceptance", [
                "Name the place, the inspector, who pays, and when the clock starts. Then write the acceptance window and what implied acceptance means if no objection is raised.",
                "In large contracts, make acceptance written rather than implied, because goods may be consumed before inspection.",
            ]),
            ("Defects, rejection and warranty", [
                "Separate apparent defects, discoverable on inspection, from latent defects that appear in use. Latent defects need a longer claim period.",
                "State that payment is not due for rejected goods, and what happens to an earlier payment. Then set a warranty period after acceptance with a claims procedure.",
            ]),
        ],
        [
            ("Does acceptance end my right to claim?", "Not if the contract provides a latent-defect period. Without it, proving the defect existed at delivery becomes difficult."),
            ("Who pays for inspection?", "By agreement; commonly the buyer, with the cost recovered from the seller if a defect is proved."),
            ("What if part of the shipment is defective?", "A clause separating rejection of the defective part from acceptance of the rest, with the effect on payment and dates."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "management-contracts",
        "Management contracts",
        "Management contracts: authority, spending limits and reporting",
        "Management Contract Drafting | Contract Lawyer",
        "Management contract drafting: scope of authority, financial limits, duties and conflicts of interest, reporting, term and termination.",
        "What should a management contract define?",
        "Six things: the scope of authority, the financial limit on commitments, how responsibility is split between manager and owner, the reporting obligation, the term and renewal, and the exit. Authority is the most important: unwritten authority means either paralysis or an unmonitored overreach.",
        [
            ("Authority and financial limits", [
                "List what the manager may do alone and what needs prior approval, separating operational authority from financial authority. Mixing them is the root of most management disputes.",
                "Set a spending ceiling and name the commitments that always need approval: borrowing, guarantees, long-term contracts, sale of an asset.",
            ]),
            ("Duties and conflicts", [
                "The manager owes care and loyalty. Write what counts as a breach: a conflicting interest, a contract with a company the manager owns, disclosure of information.",
                "Require written disclosure before acting on a conflict; a disclosure clause is easier to prove than a general loyalty clause.",
            ]),
            ("Reporting and exit", [
                "A short monthly report with fixed content: financial performance, current commitments, decisions pending approval, known risks. A late report loses its value.",
                "On exit, hand over records, accounts and third-party notices, and allow a transition period if the work needs an orderly handover.",
            ]),
        ],
        [
            ("Can authority be unlimited?", "It can, but it leaves the owner without a control. A ceiling plus a list of reserved decisions is the usual structure."),
            ("Who bears a commitment signed without authority?", "It depends on the contract and the agency rules of the jurisdiction, which is why the effect should be written down."),
            ("What happens at termination?", "Handover of records and accounts, notice to counterparties, and settlement of open commitments."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "maintenance-contracts",
        "Maintenance contracts",
        "Maintenance contracts: what is covered, what is excluded, and how fast the response is",
        "Maintenance Contract Drafting | Contract Lawyer",
        "Maintenance contract drafting: covered equipment, preventive schedule, response and repair times, spare parts, exclusions, term and performance measurement.",
        "What must a maintenance contract define?",
        "Six things: the equipment or systems covered, the preventive work required, the response time for faults, who bears spare parts, the exclusions, and how the contract ends. A report for each visit keeps the record usable when a fault is disputed. Most disputes come from the exclusions clause, not from the work itself.",
        [
            ("Coverage and schedule", [
                "List the equipment, its identifiers and the sites covered. Any addition needs an annex, otherwise new equipment is added without a fee and maintained under the old contract.",
                "Preventive maintenance is a schedule: what is checked, how often, by whom. 'Periodic maintenance' is not a schedule, and a missed visit becomes an argument.",
            ]),
            ("Response and repair", [
                "Separate response time, when work starts, from repair time, when the system works again. Mixing them makes the obligation meaningless.",
                "Classify faults by impact: outage, partial fault, routine request, each with its own time.",
            ]),
            ("Exclusions and parts", [
                "Write what is not covered: misuse, disasters, faults caused by work by another party, work outside agreed hours. Written exclusions protect both sides.",
                "Say who buys spare parts, who owns them, who bears the cost, and what happens to replaced components.",
            ]),
        ],
        [
            ("Are spare parts included?", "By agreement. The safer structure names who buys, who owns and who bears the cost."),
            ("What is the difference between warranty and maintenance?", "Warranty covers defects in manufacture or installation; maintenance covers scheduled work and repairs."),
            ("Can equipment be added later?", "Yes, by annex stating the added equipment, the added work and the effect on the term."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "social-media-management",
        "Social media contracts",
        "Social media contracts: account ownership, approvals and content rights",
        "Social Media Management Contracts | Contract Lawyer",
        "Social media management contracts: account ownership, content scope, approval before publishing, image rights, ad budget, access levels and handover.",
        "Who owns the account and the content?",
        "The client should own the account, the audience and the content from the start. The contract should register the account in the client's name and email, state who owns the creative work, and require handover of access, source files and reports when the engagement ends.",
        [
            ("Ownership and access", [
                "The account is registered in the client's name and recovery email. An account in the agency's name becomes leverage in any later disagreement.",
                "Define access levels: administrator, editor, publisher. Least privilege protects the account from error and misuse.",
            ]),
            ("Scope and approvals", [
                "Fix the number of posts per month, the platforms, the content types, and who supplies raw material. Then list what is out of scope: identity design, field production, after-hours replies.",
                "Write the approval mechanism with a deadline, and what happens if the client does not respond in time; without it, publishing either stops or proceeds unapproved.",
            ]),
            ("Rights, budget and exit", [
                "State who owns the produced content, whether the agency may show it in its portfolio, and how image consents are obtained from people who appear.",
                "Keep the ad budget separate from the fee and paid from the client's account, with a monthly report on spend and results.",
            ]),
        ],
        [
            ("Who owns the account after the contract?", "The client, from the beginning, with handover of access at the end."),
            ("Can the agency show the work publicly?", "Only with written permission, within stated limits."),
            ("What if approval is delayed?", "The contract should set an approval window and what happens when it passes."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "nda",
        "Non-disclosure agreements",
        "Non-disclosure agreements: definition, purpose, duration and the return of information",
        "Non-Disclosure Agreement Drafting | Contract Lawyer",
        "NDA drafting: what counts as confidential, the permitted purpose, permitted recipients, exclusions, duration, return or destruction, and remedies.",
        "What makes an NDA enforceable?",
        "A workable definition of confidential information, a stated purpose, named permitted recipients, written exclusions, a duration that survives the talks, and a remedy for breach. An NDA with a vague definition protects nothing, and one without exclusions is impossible to comply with.",
        [
            ("Definition and purpose", [
                "Define the categories: technical data, customer lists, pricing, methods, plans. A definition that is too wide cannot be performed; one that is too narrow protects nothing.",
                "Limit the use to evaluating the proposed cooperation, and require written consent for any other use.",
            ]),
            ("Exclusions and duration", [
                "Exclude information already known, information that becomes public without breach, and information required by law, with notice where possible.",
                "Separate the term of the agreement from the duration of the obligation; conflating them is common and weakens both.",
            ]),
            ("Return, destruction and remedies", [
                "At the end, require return or destruction with written confirmation, and a deadline for it.",
                "State the remedy for breach, including injunctive relief where available, so the agreement has a consequence rather than a statement of intent.",
            ]),
        ],
        [
            ("One-way or mutual?", "Mutual if both sides disclose, one-way if only you do. If unsure, use mutual; it binds you only when you disclose."),
            ("How long should confidentiality last?", "Long enough for the information to lose value, stated explicitly, with the public-domain exception."),
            ("Does an NDA cover ideas?", "Only if ideas are within the defined categories and the purpose is limited; that is why the definition matters."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "brokerage-contracts",
        "Brokerage contracts",
        "Brokerage contracts: exclusive or not, and how the commission is protected",
        "Brokerage Contract Drafting | Contract Lawyer",
        "Brokerage contract drafting: type of mandate, transaction scope, term, marketing costs, competing brokers, non-circumvention and commission calculation.",
        "How do I protect a broker's commission?",
        "With five clauses: when the commission is earned, a non-circumvention clause that survives the mandate, a written list of the parties you introduced, a record of each introduction with its date, and a clear formula for the commission including staged payments.",
        [
            ("Mandate and scope", [
                "Say whether the mandate is exclusive. Exclusivity gives the broker an incentive to invest, and takes away the client's freedom to work with others, so it needs a defined scope and a short term.",
                "Define the transaction: sale, lease, partnership, financing, with the asset or opportunity described.",
            ]),
            ("Costs and competing brokers", [
                "Decide who pays for marketing, who approves spend, and what happens to costs if no transaction closes.",
                "In a non-exclusive mandate, commission follows causation: the broker who produced the transaction, proved by the first documented introduction.",
            ]),
            ("Non-circumvention and proof", [
                "A non-circumvention clause keeps the commission alive for a defined period after the mandate ends, for parties the broker introduced in writing.",
                "Keep a dated record of each introduction and send the client a list periodically, because proof created after the dispute rarely convinces anyone.",
            ]),
        ],
        [
            ("Is exclusivity better for the broker?", "It can be, with a short term, a defined scope and a performance review."),
            ("What if the client introduces the buyer?", "Usually excluded; write the exclusion rather than assume it."),
            ("Who pays marketing costs?", "By agreement, with a ceiling and written approval for spend."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "cooperation-agreement",
        "Cooperation agreements",
        "Cooperation agreements: contributions, decisions and profit sharing",
        "Cooperation Agreement Drafting | Contract Lawyer",
        "Cooperation agreement drafting: each party's contribution, task allocation, joint decisions, liability to the client, breach and settlement at the end.",
        "How are roles and profit split in a cooperation agreement?",
        "By writing each party's contribution with measurable terms, allocating tasks by stage, listing the decisions that need joint approval, stating who is liable to the client, defining the consequence of a party failing to contribute, and setting a settlement method at the end.",
        [
            ("Contributions and tasks", [
                "A contribution can be work, money, clients, a licence or equipment; each needs its own description and measure.",
                "A written task table with names prevents the vacuum that appears at the first problem, when each side assumes the other was responsible.",
            ]),
            ("Decisions and liability", [
                "List the decisions needing both parties: accepting a large client, changing scope, long commitments, spending above a ceiling. Add an escalation route for deadlock.",
                "If the client contracts with one party only, say how the other party carries its share of the liability, and who may speak to the client on behalf of the cooperation.",
            ]),
            ("Profit sharing and exit", [
                "Define the basis: revenue or net profit, which expenses are deductible, who collects, when distribution happens, and how accounts are reviewed.",
                "At the end, settle work in progress, divide its proceeds, and set a rule on soliciting joint clients for a defined period, within the limits of lawful competition.",
            ]),
        ],
        [
            ("Do we need a company?", "Not necessarily. A company suits long cooperation with a shared account; a contract suits a defined project."),
            ("How do we split profit?", "From a defined basis, after a written list of deductible expenses, with a distribution date."),
            ("What if one party stops contributing?", "The contract needs a consequence: adjustment of the split, suspension, or termination."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "contract-review",
        "Contract review",
        "Contract review: what to check before you sign",
        "Contract Review Service | Contract Lawyer",
        "Contract review: signatory authority, obligations, term and termination, payment, liability, confidentiality, governing law and annex consistency.",
        "What does a contract review cover?",
        "It answers eight questions: who signs and with what authority, what you are obliged to do in detail, how the contract ends, when you are paid, what your liability is capped at, what must stay confidential, which law governs, and whether the annexes match the body. Each unanswered question is a gap.",
        [
            ("Reading for risk, not for length", [
                "The review starts with the clauses that carry money and exit: payment triggers, liability caps, indemnities, termination and renewal.",
                "Then it checks consistency: cross-references that point nowhere, periods that are not defined, and annexes that contradict the body.",
            ]),
            ("The written output", [
                "You receive a list of issues ordered by impact, each with the clause, the problem, and a suggested replacement.",
                "The list is written to be sent to the other side, so the negotiation starts from specific text rather than general concern.",
            ]),
            ("What a review cannot do", [
                "It cannot make an unbalanced deal balanced. If the commercial terms are unacceptable, drafting can reduce the ambiguity but not the imbalance.",
                "It also cannot guarantee that the other side performs; it documents your position if they do not.",
            ]),
        ],
        [
            ("How long does a review take?", "Usually 48 hours for a mid-length contract, longer for contracts with several annexes."),
            ("Do you redline the document?", "Yes, the review includes suggested replacement wording for the clauses that need it."),
            ("Can you review a contract in English?", "Yes, and bilingual contracts are checked for consistency between the two versions."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "services-contracts",
        "Services contracts",
        "Services contracts: scope of work and service levels that can be measured",
        "Services Contract Drafting | Contract Lawyer",
        "Services contract drafting: defined service, measurable service levels, response and resolution times, calculation method, exclusions and remedies.",
        "How do I write a service level clause?",
        "Define the service precisely, choose few measurable indicators with a data source, set response and resolution times by priority, state how performance is calculated, list the exclusions, and say what follows a failure. A clause promising 'high quality' proves nothing.",
        [
            ("Defining the service", [
                "Say what is delivered, to whom, at what hours, and what is excluded. The description should be understandable to someone outside the operation, because it will be read later by someone who was not there.",
                "Attach the description as an annex that can be updated without re-signing the body.",
            ]),
            ("Service levels and calculation", [
                "Pick three to five indicators: availability, response time, on-time completion. Each needs a source: a ticket log, monitoring, a monthly report.",
                "State the calculation period, the treatment of duplicate tickets, and who issues the report and within what time.",
            ]),
            ("Remedies and review", [
                "Write the consequence of failure: service credit, a defined reduction, or a right to terminate after repeated failure. Keep it proportionate, or the clause becomes unworkable.",
                "Add a review meeting with a written report, so the service level becomes a management tool rather than a closing argument.",
            ]),
        ],
        [
            ("How many indicators are enough?", "Three to five. More are poorly managed and poorly read."),
            ("Are credits better than a discount?", "Credits preserve the relationship; a discount suits repeated failure."),
            ("Does this apply to small services?", "Yes, in a simpler form: the service, the response time and the reporting method."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
    _svc(
        "legal-consultation",
        "Legal consultation",
        "Legal consultation: what to prepare so the answer is useful",
        "Contract Legal Consultation | Contract Lawyer",
        "Legal consultation on contracts: how to prepare facts, documents and a specific question, and what the consultation can and cannot answer.",
        "How do I prepare for a contract consultation?",
        "Bring the facts in date order, one specific question, the documents in a numbered file, the outcome you want, and any statutory deadline you know of. A consultation that starts with a general question ends with a general answer, which is rarely useful for a decision.",
        [
            ("Facts and question", [
                "Write the sequence: who said what, when, and which document proves it. The chronology also shows whether a limitation period is still open, which can change the whole plan.",
                "Then write one question in a single line, with at most two follow-ups. Separate unrelated issues into separate consultations.",
            ]),
            ("Documents and deadlines", [
                "Contracts, correspondence, invoices, payment proofs and notices, numbered and ordered. Say also what is missing: a lost document or an unsigned contract is part of the picture.",
                "Any statutory deadline or hearing date belongs in the first five minutes, because it decides the order of priorities.",
            ]),
            ("After the consultation", [
                "Write a short summary: options, risks, the next step and its date. A consultation that is not written down becomes a memory within two weeks.",
                "Where the opinion depends on missing information, record what must be provided; a conditional opinion is otherwise treated as final.",
            ]),
        ],
        [
            ("Should I disclose everything?", "Disclose what is relevant, and flag what you do not want discussed. Withholding a document spoils the opinion."),
            ("Written or verbal?", "Written stays as a reference; verbal is faster for questions and answers."),
            ("Do I need a lawyer for every issue?", "Not always. A consultation can establish whether the matter needs a procedure, a renegotiation, or just clearer drafting."),
        ],
        [("Sample clauses", "samples.html"), ("All services", "services.html")],
    ),
]


for _p, _rel in (
    (EN_ABOUT, [("All services", "services.html"), ("Sample clauses", "samples.html"), ("Contact", "contact.html")]),
    (EN_CONTACT, [("All services", "services.html"), ("Sample clauses", "samples.html"), ("About the practice", "about.html")]),
    (EN_PRIVACY, [("All services", "services.html"), ("About the practice", "about.html"), ("Contact", "contact.html")]),
    (EN_SAMPLES, [("All services", "services.html"), ("Contact", "contact.html")]),
):
    _p.setdefault("related", _rel)
