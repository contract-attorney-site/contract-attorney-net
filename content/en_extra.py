# -*- coding: utf-8 -*-
"""English service pages: numbered titles, comparison table, mistakes, success checks."""

EN_SERVICE_EXTRA = {
 "drafting-commercial-contracts": {
  "h1": "Commercial contracts: 5 clauses that separate a working contract from a disputed one",
  "compare": ("A contract that holds, and one that gets argued about", ["Item", "Holds", "Gets argued about"], [
    ["Payment", "Trigger and date", "“On completion”"], ["Liability", "Written cap", "Silent"],
    ["Exit", "Defined procedure", "One-sided right"], ["Annexes", "Named and attached", "Referred to but missing"]]),
  "mistakes": ["Leaving payment triggers vague.", "Copying a template from another jurisdiction.",
               "No rule for conflicts between the body and its annexes.", "Unlimited liability."],
  "success": ["Every obligation has a date.", "The liability cap is a number.", "The exit route is one page.",
              "Every annex referred to exists."],
 },
 "employment-contracts": {
  "h1": "Employment contracts: 5 elements that must be written before the first working day",
  "compare": ("A compliant contract, and one that creates claims", ["Item", "Compliant", "Creates claims"], [
    ["Duties", "Written and measurable", "“As assigned”"], ["Probation", "Period and standard", "Period only"],
    ["Termination", "Procedures and entitlements", "One clause"], ["Overtime", "Rate and rule", "Silent"]]),
  "mistakes": ["Importing a clause from another labour law.", "Probation with no confirmation standard.",
               "No written termination procedure.", "A non-compete that bans the profession outright."],
  "success": ["Every element matches the governing labour law.", "Entitlements are calculated in writing.",
              "Termination has a documented route.", "The employee can explain the contract back to you."],
 },
 "websites-apps-contracts": {
  "h1": "Website and app contracts: 5 documents that decide who owns what",
  "compare": ("A documented product, and an undocumented one", ["Item", "Documented", "Undocumented"], [
    ["Terms", "Defined service and rules", "No page"], ["Privacy", "Matches the product", "Generic text"],
    ["Code ownership", "Transfer on payment", "Unclear"], ["Data", "Named owner", "Whoever holds the account"]]),
  "mistakes": ["Terms copied from another product.", "Privacy text that does not match the data actually collected.",
               "No clause on third-party licences.", "Handover of a live site without the repository."],
  "success": ["Terms and privacy are separate and consistent.", "Ownership is written with a trigger.",
              "Third-party components are listed.", "Handover includes code and credentials."],
 },
 "website-programming-contract": {
  "h1": "Programming contracts: 5 clauses that prevent late delivery and a partial handover",
  "compare": ("A project with controls, and one without", ["Item", "With controls", "Without"], [
    ["Scope", "Deliverables list", "“A full website”"], ["Milestones", "Dates and outputs", "“Soon”"],
    ["Acceptance", "Test criteria", "“When it looks right”"], ["Changes", "Written request", "Verbal"]]),
  "mistakes": ["Scope written as an adjective.", "Payments tied to time rather than acceptance.",
               "No review window for the client.", "Domain registered in the developer's name."],
  "success": ["Every milestone ends in something testable.", "Acceptance criteria are written before the build.",
              "Change requests have a procedure.", "Handover covers code, accounts and documentation."],
 },
 "legal-correspondence": {
  "h1": "Legal correspondence: 5 elements that turn a letter into evidence",
  "compare": ("A notice that works, and one that does not", ["Item", "Works", "Does not"], [
    ["Recipient", "Named with capacity", "“The responsible person”"], ["Facts", "Dated and documented", "General"],
    ["Demand", "Specific with deadline", "Open request"], ["Service", "Provable method", "Ordinary post"]]),
  "mistakes": ["Facts with no dates.", "A demand with no deadline.", "No proof of service.",
               "Language that reads as an admission."],
  "success": ["The recipient can be bound.", "Each fact has a document.", "The deadline is stated.",
              "Service is proven in the file."],
 },
 "mou": {
  "h1": "Memoranda of understanding: 5 points that decide what binds you",
  "compare": ("A memorandum with effect, and one without", ["Item", "With effect", "Without"], [
    ["Binding parts", "Marked clause by clause", "Unclear"], ["Purpose", "Defined", "“Cooperation”"],
    ["Duration", "Written", "Open"], ["Exit", "Return and confirmation", "Nothing"]]),
  "mistakes": ["No statement of which clauses bind.", "A purpose wide enough to cover any use.",
               "Confidentiality added after disclosure.", "Signed by someone without authority."],
  "success": ["Each clause is marked binding or not.", "The purpose limits the use of information.",
              "The term and its effect are written.", "Documents are returned with confirmation."],
 },
 "marketing-contracts": {
  "h1": "Marketing contracts: 5 clauses that decide how commission is calculated",
  "compare": ("Commission defined, and commission assumed", ["Item", "Defined", "Assumed"], [
    ["Lead", "Written definition", "“Clients we brought”"], ["Trigger", "Signature or collection", "“After the deal”"],
    ["Cancellation", "Refund rule", "Silent"], ["Protection", "Stated period", "None"]]),
  "mistakes": ["A definition that covers every contact.", "Commission with no trigger.",
               "No rule for refunds.", "Campaign data left with the agency."],
  "success": ["The lead is defined before the campaign.", "The trigger is a single event.",
              "Cancellation has a written consequence.", "Reports show spend and result."],
 },
 "supply-contracts": {
  "h1": "Supply contracts: 5 clauses that protect the buyer when goods do not match",
  "compare": ("Specified supply, and vague supply", ["Item", "Specified", "Vague"], [
    ["Specification", "Measurable standard", "“High quality”"], ["Sample", "Signed reference", "None"],
    ["Inspection", "Procedure and window", "On arrival only"], ["Warranty", "Period and claims route", "Unstated"]]),
  "mistakes": ["Specifications written as adjectives.", "Implied acceptance with no objection window.",
               "No latent-defect period.", "Paying for rejected goods."],
  "success": ["Specifications sit in an annex.", "A reference sample is kept.",
              "Inspection has a written procedure.", "Rejection has a consequence for payment and dates."],
 },
 "management-contracts": {
  "h1": "Management contracts: 5 limits that keep authority under control",
  "compare": ("Authority defined, and authority assumed", ["Item", "Defined", "Assumed"], [
    ["Authority", "Written list", "“Runs the company”"], ["Spending", "Ceiling", "None"],
    ["Conflicts", "Disclosure duty", "Silent"], ["Reporting", "Fixed content and date", "On request"]]),
  "mistakes": ["Authority described in one sentence.", "No spending ceiling.",
               "No disclosure of related-party dealings.", "Reports that arrive after the decision."],
  "success": ["Each reserved decision is listed.", "The ceiling is a number.",
              "Conflicts are disclosed before the act.", "Reports arrive on a fixed date."],
 },
 "maintenance-contracts": {
  "h1": "Maintenance contracts: 5 boundaries that prevent disputes at the first breakdown",
  "compare": ("Coverage written, and coverage assumed", ["Item", "Written", "Assumed"], [
    ["Equipment", "Listed with sites", "“All equipment”"], ["Schedule", "Visits per year", "“Periodic”"],
    ["Response", "Times by priority", "“As soon as possible”"], ["Exclusions", "Listed", "Nothing"]]),
  "mistakes": ["Coverage described in one line.", "No distinction between response and repair time.",
               "Spare parts left undefined.", "No record of each visit."],
  "success": ["The equipment list is an annex.", "The visit schedule is dated.",
              "Exclusions are written and accepted.", "Each visit produces a report."],
 },
 "social-media-management": {
  "h1": "Social media contracts: 5 ownership points to settle before the first post",
  "compare": ("Owned by the client, and held by the agency", ["Item", "Client-owned", "Agency-held"], [
    ["Account", "Client name and email", "Agency name"], ["Content", "Ownership stated", "Unclear"],
    ["Access", "Least privilege", "Full admin"], ["Handover", "Files and access", "Nothing"]]),
  "mistakes": ["Account registered in the agency's name.", "No approval window.",
               "Image consents not collected.", "Ad budget mixed with the fee."],
  "success": ["The account belongs to the client.", "Approval has a deadline.",
              "Consents are kept with dates.", "Handover is a written list."],
 },
 "nda": {
  "h1": "Non-disclosure agreements: 5 elements that decide whether it holds",
  "compare": ("An NDA that holds, and one that protects nothing", ["Item", "Holds", "Protects nothing"], [
    ["Definition", "Categories with examples", "“Confidential information”"], ["Purpose", "Evaluation only", "Open"],
    ["Duration", "Stated after talks", "Unstated"], ["Remedy", "Written consequence", "None"]]),
  "mistakes": ["A definition too wide to perform.", "No exclusions for public or pre-known information.",
               "No duration after the negotiation ends.", "No route to prove a breach."],
  "success": ["The definition names categories.", "The purpose limits use.",
              "Duration survives the talks.", "Breach has a written consequence."],
 },
 "brokerage-contracts": {
  "h1": "Brokerage contracts: 5 clauses that protect the commission",
  "compare": ("A protected mandate, and an open one", ["Item", "Protected", "Open"], [
    ["Mandate", "Exclusive or not, in writing", "Unstated"], ["Parties", "Written list", "Verbal"],
    ["Term", "Fixed with review", "Open"], ["Non-circumvention", "Stated period", "None"]]),
  "mistakes": ["Exclusivity with no term.", "No written list of introduced parties.",
               "No record of the first introduction.", "Commission formula with no staged rule."],
  "success": ["The mandate type is explicit.", "Introductions are dated and listed.",
              "The commission formula handles staged payment.", "Protection survives the mandate."],
 },
 "cooperation-agreement": {
  "h1": "Cooperation agreements: 5 clauses that keep a partnership workable",
  "compare": ("Roles written, and roles assumed", ["Item", "Written", "Assumed"], [
    ["Contribution", "Measured", "“Both parties cooperate”"], ["Tasks", "Named owner per stage", "Unclear"],
    ["Profit", "Defined basis", "“Profits”"], ["Exit", "Settlement method", "Nothing"]]),
  "mistakes": ["Contributions described in one line.", "No task table.",
               "Profit defined after the first invoice.", "No settlement method at the end."],
  "success": ["Each contribution is measurable.", "Every stage has a named owner.",
              "The profit basis and deductible costs are written.", "Exit includes settlement and client rules."],
 },
 "contract-review": {
  "h1": "Contract review: 5 passes that find the expensive problems first",
  "compare": ("A review with priorities, and a general read", ["Item", "Prioritised", "General"], [
    ["Money", "Triggers and caps first", "Read start to end"], ["Exit", "Checked early", "Noticed late"],
    ["Annexes", "Compared with the body", "Skipped"], ["Output", "Written list by impact", "Verbal comments"]]),
  "mistakes": ["Reading only the clauses that sound legal.", "Skipping the annexes.",
               "Reporting concerns without proposed wording.", "Reviewing without the commercial context."],
  "success": ["The list is ordered by impact.", "Each issue has a suggested replacement.",
              "Annexes match the body.", "The client can send the list to the other side."],
 },
 "services-contracts": {
  "h1": "Services contracts: 5 clauses that keep the scope from growing for free",
  "compare": ("Scope protected, and scope open", ["Item", "Protected", "Open"], [
    ["Deliverables", "Listed and dated", "“Full service”"], ["Exclusions", "Written", "None"],
    ["Changes", "Request and estimate", "Verbal"], ["Service level", "Measured", "“High quality”"]]),
  "mistakes": ["No list of deliverables.", "No exclusions.", "Changes accepted by message.",
               "Service levels with no data source."],
  "success": ["Deliverables are countable.", "Exclusions are agreed before the start.",
              "Every change has an estimate.", "Each service level has a source."],
 },
 "legal-consultation": {
  "h1": "Legal consultation: 5 things to prepare so the answer is usable",
  "compare": ("A consultation that decides, and one that circles", ["Item", "Decides", "Circles"], [
    ["Facts", "Dated timeline", "Story in order of feeling"], ["Question", "One specific", "“What do you think?”"],
    ["Documents", "Numbered file", "Scattered"], ["Deadlines", "Flagged first", "Discovered later"]]),
  "mistakes": ["Bringing the whole archive instead of what matters.", "Asking a general question.",
               "Leaving out a statutory deadline.", "Leaving with no written next step."],
  "success": ["The timeline is written.", "The question fits in one line.",
              "The documents are numbered.", "The next step has an owner and a date."],
 },
}
