"""Trade pages: /who-we-serve/{plumbers,electricians,roofing,remodeling}/.

Built by build.py (run that, not this file) so they share the program pages'
layout, chrome and stylesheet. Copy is the SEO team's doc "OWD Plumber &
Electrician Pages - SEO Copy (Ready for Dev)", Dec 24, 2026. Roofing and
remodeling copy is a draft built from the published case studies, pending SEO
review.
Deliberately not linked from any menu.
"""
import html, json, os

MK = '/marketing-services/'
def a(href, text): return f'<a href="{href}">{text}</a>'

CASES = {
  'comfort': ('/case-studies/comfort-one-air-conditioning-case-study/', 'Comfort One Air Conditioning', 'HVAC, Scottsdale, AZ'),
  'dsr': ('/case-studies/desert-state-roofing-case-study/', 'Desert State Roofing', 'Roofing, Cave Creek, AZ'),
  'pool': ('/case-studies/pool-boys-case-study/', 'The Pool Boys', 'Pool service, League City, TX'),
  'janecek': ('/case-studies/janecek-construction-remodeling-case-study/', 'Janecek Construction &amp; Remodeling', 'Remodeling, Northeast Ohio'),
  'integrity': ('/case-studies/integrity-exterior-solutions-case-study/', 'Integrity Exterior Solutions', 'Windows and exteriors, Lincoln, NE'),
}
PLANS = [
  ('Local SEO + Google Business Profile', 'From $350/month', 'Google Business Profile management, light website review, light website updates'),
  ('Spark Growth', '$2,500/month', 'Custom website design, SEO, reputation management, Local Services Ads, 1 ad channel'),
  ('Expand Growth', '$3,500/month', 'Everything in Spark, with 2 ad channels'),
  ('Conquer Growth', '$4,500+/month', 'Everything in Spark, with all 3 ad channels'),
]
BILLING = "Every plan is month-to-month, and you can cancel with 30 days' written notice. Pay the year up front to save 10%."
SPEED = ('/hvac-marketing/triple-your-lead-conversion-rates-5-step-speed-to-lead-system/', '5-step speed-to-lead system')
REP = (MK + 'reputation-management-services/', 'Reputation management for home service companies')

def card(icon, title, text, href, anchor): return (icon, title, text, href, anchor)

# Section kinds: cards, text (paragraph + optional list + link), results, pricing
PLUMBERS = dict(
  slug='plumbers', crumb='Plumbers', chip='Plumbing Companies', service_type='Plumbing company digital marketing',
  audience='Plumbing companies',
  title="SEO and Marketing for Plumbers | Outwork'em Digital",
  desc='SEO, PPC and reputation management for plumbing companies. Get found in the map pack, turn more site visits into calls, and book more jobs. Book a call.',
  h1='SEO and Marketing for Plumbers',
  intro="Outwork'em Digital builds SEO and marketing for plumbing companies that want more calls from Google Maps, local search, and their own website. We handle your Google Business Profile, your website, reviews, and ads, and we track the calls and booked jobs that come from them.",
  image=('/img/who-we-serve-plumbing.webp', 1600, 893, 'A plumber fitting a pipe under a sink'),
  focus='70% center',  # keeps both hands and the wrench in the taller crop
  sections=[
    ('cards', 'What does marketing for plumbers include?',
     "Marketing for plumbers is the work that helps homeowners find your plumbing company and call you. At Outwork'em Digital it covers your website, local SEO, Google Business Profile, reviews, Google Local Services Ads, and paid ads.",
     [card('web', 'Website design', 'Pages built to turn visitors into calls, with a clear phone number, service pages, and service area pages.', MK + 'website-design-services/', 'website design services'),
      card('pin_drop', 'Local SEO and Google Business Profile', 'Your profile and site pages set up so you show up when someone nearby searches for a plumber.', '/marketing-programs/local-seo/', 'Local SEO for home service companies'),
      card('search', 'Organic SEO', 'Service and area pages written for the searches your customers use.', MK + 'organic-seo-services/', 'organic SEO services'),
      card('star_rate', 'Reputation management', 'Review requests after each job and replies to reviews.', MK + 'reputation-management-services/', 'reputation management for home services'),
      card('storefront', 'Google Local Services Ads', 'Pay-per-lead ads at the top of Google.', MK + 'local-services-ads/', 'Local Services Ads management'),
      card('ads_click', 'PPC advertising', 'Google, Meta, or ChatGPT ads for the jobs you want more of.', MK + 'ppc-advertising-services/', 'PPC advertising services')]),
    ('text', 'How can plumbers increase their website conversion rate?',
     ['Plumbers increase their website conversion rate by making it easy to call or book from any page, especially on a phone. Put your number at the top, keep forms short, use real photos of your team and trucks, and load pages fast.',
      'Here is what we check on a plumbing website:'],
     [('Click-to-call at the top of every page.', 'A homeowner with a leak should not have to hunt for your number.'),
      ('Short forms.', 'Ask only for a name, phone number, and the problem.'),
      ('Real photos.', 'Show your team, trucks, and finished jobs instead of stock images.'),
      ('Clear service pages.', 'One page for each main job, such as drain cleaning, water heaters, leak repair, and repiping.'),
      ('Fast mobile pages.', 'Most emergency searches happen on a phone, so slow pages lose calls.'),
      ('Trust near the call button.', 'Show your Google rating, license details, and years in business, as your company can back them up.')],
     'For more detail, read our ' + a('/hvac-marketing/5-proven-strategies-to-boost-your-hvac-website-conversion-rate/', '5 proven strategies to boost your website conversion rate') + '.'),
    ('text', 'How does SEO help a plumbing company get more calls?',
     ['SEO helps a plumbing company get more calls by putting it in front of homeowners who are searching for a plumber right now. That means the Google Map Pack, local search results, and service pages that match what people type.'],
     [('Map Pack:', 'We manage your Google Business Profile with the right categories, services, photos, and posts.'),
      ('Service pages:', 'We build pages for each plumbing service you want more of.'),
      ('Service area pages:', 'We cover the cities and neighborhoods you serve, with real local details.'),
      ('Technical fixes:', 'We check indexing, site speed, and broken links so Google can read every page.'),
      ('Reviews:', 'Steady, genuine reviews help homeowners pick you over the next listing.')], None),
    ('text', 'Why does reputation management matter for plumbers?',
     ['Reputation management matters for plumbers because homeowners compare reviews before they call, especially for urgent jobs. More recent, genuine reviews and quick replies make your company look like the safe choice.',
      'Our system sends a review request by text and email after each completed job. We watch reviews across platforms and reply to them. We never gate reviews or ask only happy customers to leave one.'],
     [], a(*REP)),
    ('text', 'How can a plumbing company answer leads faster?',
     ['A plumbing company answers leads faster with automatic replies, call routing, and after-hours coverage, so a missed call does not turn into a job for a competitor. Our growth programs include a speed-to-lead system.'],
     [], a(*SPEED)),
    ('results', "What results has Outwork'em Digital delivered for home service companies?",
     "Outwork'em Digital does not have a published plumbing case study yet. These are verified results from other home service clients, and the same local SEO, website, and review work applies to plumbing companies.",
     [('comfort', 'Google rankings 2x higher, average position from 49.8 to 24, 144 phone calls from Google (May to Oct 2026)'),
      ('dsr', 'Monthly phone calls from 10-12 to 43, with zero paid ads'),
      ('pool', 'Organic clicks from 333 to 2,430 in 6 months, +630%'),
      ('janecek', '300% more lead flow and 130 top-3 map pack rankings in 8 weeks')]),
    ('pricing', 'How much does SEO cost for a plumbing company?',
     'SEO for a plumbing company starts at $350/month with our Local SEO + Google Business Profile plan. Full growth programs that add a custom website, SEO, reviews, Local Services Ads, and paid ads start at $2,500/month.'),
  ],
  faq_h2='Frequently asked questions about plumber marketing',
  faq=[
    ('How much does plumber SEO cost?', 'Plumber SEO starts at $350/month with our Local SEO + Google Business Profile plan. Growth programs with a custom website, SEO, reviews, and ads start at $2,500/month. Every plan is month-to-month.'),
    ('How long does SEO take for a plumbing company?', 'SEO takes longer than paid ads, which can bring leads sooner. SEO builds over time, and timing depends on your market, your competition, and your Google Business Profile.'),
    ('Do you guarantee first-page rankings for plumbers?', "No. No ethical agency can guarantee specific rankings, because Google's algorithm is outside anyone's control. We focus on steady work and clear monthly reporting."),
    ('Can you help if my plumbing website gets traffic but few calls?', 'Yes. We review your pages for click-to-call placement, form length, speed, photos, and trust signals, then fix what stops visitors from calling.'),
    ('Do I own my plumbing website?', 'Yes. You get full ownership of your website and hosting.'),
    ('Do you work with only one plumber per area?', 'Yes. We accept one home service company per industry per service area, so we never market a direct competitor in your market.'),
  ],
  cta_h2='Ready to get more plumbing calls?',
  cta='Book a discovery call and we will look at your market, your competition, and what is realistic for your plumbing company.',
)

ELECTRICIANS = dict(
  slug='electricians', crumb='Electricians', chip='Electrical Contractors', service_type='Electrical contractor digital marketing',
  audience='Electrical contractors',
  title="SEO and Marketing for Electricians | Outwork'em Digital",
  desc='SEO, PPC and reputation management for electrical contractors. Show up in the map pack, earn more reviews, and turn searches into booked jobs. Book a call.',
  h1='SEO and Marketing for Electricians',
  intro="Outwork'em Digital builds SEO and marketing for electrical contractors who want more calls from Google Maps, local search, and paid ads. We manage your Google Business Profile, website, reviews, Local Services Ads, and PPC, and we report the calls and booked jobs each one brings.",
  image=('/img/who-we-serve-electrician.webp', 1600, 873, 'An electrician wiring an outlet box'),
  focus='72% center',  # keeps the hands and outlet box in the taller crop
  sections=[
    ('cards', 'What does marketing for electricians include?',
     "Marketing for electricians is the work that helps homeowners and businesses find your electrical company and reach out. At Outwork'em Digital it covers local SEO, your website, reputation management, Google Local Services Ads, and PPC.",
     [card('pin_drop', 'Local SEO and Google Business Profile', 'Get found in the Map Pack for searches like "electrician near me".', '/marketing-programs/local-seo/', 'Local SEO for home service companies'),
      card('web', 'Website design', 'Clear service pages for panel upgrades, EV chargers, lighting, rewiring, and repairs, built to drive calls.', MK + 'website-design-services/', 'website design services'),
      card('search', 'Organic SEO', 'Pages and content that match what your customers search for.', MK + 'organic-seo-services/', 'organic SEO services'),
      card('star_rate', 'Reputation management', 'Review requests after each job and replies to every review.', MK + 'reputation-management-services/', 'reputation management for home services'),
      card('storefront', 'Google Local Services Ads', 'Pay-per-lead ads shown at the top of Google.', MK + 'local-services-ads/', 'Local Services Ads management'),
      card('ads_click', 'PPC advertising', 'Google, Meta, or ChatGPT ads aimed at the jobs you want.', MK + 'ppc-advertising-services/', 'PPC advertising services')]),
    ('results', "What online marketing results has Outwork'em Digital achieved for contractors?",
     "Outwork'em Digital does not have a published electrician case study yet. The case studies below are verified results from other home service contractors, and they show the kind of local SEO, website, and review work we do for electrical companies.",
     [('comfort', 'Google rankings 2x higher, 807K Google impressions, 1.82K organic clicks, 144 phone calls from Google (May to Oct 2026)'),
      ('dsr', 'Monthly phone calls from 10-12 to 43, 168K Google Search impressions in 12 months'),
      ('integrity', 'Average position from 35.7 to 14.1, organic clicks from 560 to 743 in 6 months'),
      ('pool', 'Organic clicks from 333 to 2,430 in 6 months, 654 Google Business Profile calls in a year')]),
    ('text', 'How does local SEO help an electrical company show up on Google?',
     ['Local SEO helps an electrical company show up on Google by improving the signals behind the Map Pack and local results. That includes your Google Business Profile, your service and area pages, reviews, and consistent business details.'],
     [('Google Business Profile:', 'Right categories, services, photos, and regular posts.'),
      ('Service pages:', 'One page per main service, written for the way customers search.'),
      ('Service area pages:', 'Pages for the cities you serve, with real local details.'),
      ('Business details:', 'The same name, address, and phone number across your site and listings.'),
      ('Technical health:', 'Indexing, speed, and clean site structure.')], None),
    ('text', 'How does reputation management help electricians win more jobs?',
     ["Reputation management helps electricians win more jobs because customers check reviews and ratings before they let someone work on their home's wiring. Recent, genuine reviews and fast replies build trust before the first call.",
      'We send review requests by text and email after each completed job, watch reviews across platforms, and reply to them. We never gate reviews or filter who gets asked.'],
     [], a(*REP)),
    ('text', 'How does PPC work for electrical contractors?',
     ['PPC for electrical contractors puts paid ads in front of people searching for an electrician, and you pay when someone clicks. It can bring calls faster than SEO while your organic rankings build.'],
     [('', 'Pick the services and areas you want more calls from.'),
      ('', 'Send ad clicks to a page built for that service, not a generic homepage.'),
      ('', 'Track calls and form fills so you know which ads bring booked jobs.'),
      ('', 'Use Local Services Ads alongside search ads if they fit your market.')],
     a(MK + 'ppc-advertising-services/', 'PPC advertising services')),
    ('text', 'How can an electrical company respond to leads faster?',
     ['An electrical company responds to leads faster with automatic text replies, call routing, and after-hours coverage. Fast replies help you win the job before the customer calls the next electrician on the list. Our growth programs include a speed-to-lead system.'],
     [], a(*SPEED)),
    ('pricing', 'How much does marketing cost for an electrical company?',
     'Marketing for an electrical company starts at $350/month with our Local SEO + Google Business Profile plan. Growth programs that add a custom website, SEO, reviews, Local Services Ads, and paid ads start at $2,500/month.'),
  ],
  faq_h2='Frequently asked questions about electrician marketing',
  faq=[
    ('How much does electrician SEO cost?', 'Electrician SEO starts at $350/month with our Local SEO + Google Business Profile plan. Growth programs with a custom website, SEO, reviews, and ads start at $2,500/month. Every plan is month-to-month.'),
    ('Do you have electrician marketing case studies?', 'Not yet as a published case study. Our published case studies cover HVAC, roofing, pool service, remodeling, and exterior contractors, and the same local SEO, website, and review process applies to electrical companies.'),
    ('Is PPC or SEO better for electrical contractors?', 'They do different jobs. PPC can bring calls sooner, while SEO builds visibility over time. Many electrical contractors use both, and we help you pick the mix for your market.'),
    ('How long does SEO take for an electrical company?', 'SEO takes longer than paid ads. Timing depends on your market, your competition, and the state of your Google Business Profile and website.'),
    ('Do you guarantee rankings for electricians?', "No. No ethical agency can guarantee specific rankings, because Google's algorithm is outside anyone's control. We report calls, leads, and rankings clearly each month."),
    ('Do you work with only one electrician per area?', 'Yes. We accept one home service company per industry per service area, so we never market a direct competitor in your market.'),
  ],
  cta_h2='Ready to get more electrical calls?',
  cta='Book a discovery call and we will look at your market, your competition, and what is realistic for your electrical company.',
)

ROOFING = dict(
  slug='roofing', crumb='Roofing', chip='Roofing Contractors', service_type='Roofing company digital marketing',
  audience='Roofing companies',
  title="SEO and Marketing for Roofers | Outwork'em Digital",
  desc='SEO and marketing for roofing companies. See how a Cave Creek roofer went from 10-12 monthly calls to 43 with no paid ads. Book a call.',
  h1='SEO and Marketing for Roofers',
  intro="Outwork'em Digital builds SEO and marketing for roofing companies that want more calls than referrals alone bring in. We handle your Google Business Profile, your website, reviews, and ads, and we track the calls that come from them.",
  image=('/img/who-we-serve-roofing.webp', 1600, 893, 'A roofing crew installing shingles on a residential roof'),
  focus='center',
  sections=[
    ('cards', 'What does marketing for roofing contractors include?',
     "It is the work that helps homeowners find your roofing company and call you. At Outwork'em Digital it covers your website, local SEO, Google Business Profile, reviews, Google Local Services Ads, and paid ads.",
     [card('web', 'Website design', 'Service pages for repairs, replacements, and inspections, with a clear phone number on every screen.', MK + 'website-design-services/', 'website design services'),
      card('pin_drop', 'Local SEO and Google Business Profile', 'Your profile and site pages set up so you show up when someone nearby searches for a roofer.', '/marketing-programs/local-seo/', 'Local SEO for home service companies'),
      card('search', 'Organic SEO', 'Service and area pages written around the roofs you work on and the weather they face.', MK + 'organic-seo-services/', 'organic SEO services'),
      card('star_rate', 'Reputation management', 'Review requests after each job and replies to reviews.', MK + 'reputation-management-services/', 'reputation management for home services'),
      card('storefront', 'Google Local Services Ads', 'Pay-per-lead ads at the top of Google.', MK + 'local-services-ads/', 'Local Services Ads management'),
      card('ads_click', 'PPC advertising', 'Google, Meta, or ChatGPT ads for the jobs you want more of.', MK + 'ppc-advertising-services/', 'PPC advertising services')]),
    ('text', 'How did a Cave Creek roofer grow without paid ads?',
     ['Desert State Roofing had served the Phoenix Valley since 2016, but very few people found it on Google and some of its service pages were not indexed. We built an organic program around the areas and customers it wanted.'],
     [('Indexing fixes:', 'We found the service pages Google was skipping, cleared duplicate URLs, and resubmitted the priority pages.'),
      ('Service page rewrites:', 'Copy built around its seven service area cities and Arizona triggers such as monsoon season, heat, and UV exposure.'),
      ('Google Business Profile:', 'A consistent posting calendar and updated services, categories, and Q&A.'),
      ('Internal linking:', 'Links from blog posts and area pages to the main services.')],
     a('/case-studies/desert-state-roofing-case-study/', 'Read the Desert State Roofing case study')),
    ('compare', 'What results can a roofing SEO program bring?',
     'These are the Desert State Roofing results from July 2025 to June 2026. Every market is different, so they are not a promise for yours.',
     [('Monthly phone calls (online)', '10-12', '43'),
      ('Google search impressions (12 months)', '47.9K', '168K'),
      ('Website clicks from the profile', '17', '150+'),
      ('Organic clicks to the site (12 months)', 'About 125', '350'),
      ('Average search position', '35.5', '22.1')]),
    ('text', 'Why does reputation management matter for roofers?',
     ['A roof is a large purchase, so homeowners read reviews before they call. Recent, genuine reviews and quick replies make your company look like the safe choice.',
      'Our system sends a review request by text and email after each completed job. We watch reviews across platforms and reply to them. We never gate reviews or ask only happy customers to leave one.'],
     [], a(*REP)),
    ('text', 'How can a roofing company answer leads faster?',
     ['After a storm many homeowners call more than one roofer. Automatic replies, call routing, and after-hours coverage keep a missed call from becoming a competitor\'s job. Our growth programs include a speed-to-lead system.'],
     [], a(*SPEED)),
    ('pricing', 'How much does SEO cost for a roofing company?',
     'SEO for a roofing company starts at $350/month with our Local SEO + Google Business Profile plan. Full growth programs that add a custom website, SEO, reviews, Local Services Ads, and paid ads start at $2,500/month.'),
  ],
  faq_h2='Frequently asked questions about roofing marketing',
  faq=[
    ('How much does roofing SEO cost?', 'Roofing SEO starts at $350/month with our Local SEO + Google Business Profile plan. Growth programs with a custom website, SEO, reviews, and ads start at $2,500/month. Every plan is month-to-month.'),
    ('How long does SEO take for a roofing company?', 'SEO takes longer than paid ads, which can bring leads sooner. SEO builds over time, and timing depends on your market, your competition, and your Google Business Profile.'),
    ('Can a roofing company get leads without paid ads?', 'It can. Desert State Roofing reached 43 monthly phone calls from organic work alone. How far that goes depends on your market and competition.'),
    ('Do you guarantee first-page rankings for roofers?', "No. No ethical agency can guarantee specific rankings, because Google's algorithm is outside anyone's control. We focus on steady work and clear monthly reporting."),
    ('Do I own my roofing website?', 'Yes. You get full ownership of your website and hosting.'),
    ('Do you work with only one roofer per area?', 'Yes. We accept one home service company per industry per service area, so we never market a direct competitor in your market.'),
  ],
  cta_h2='Ready to get more roofing calls?',
  cta='Book a discovery call and we will look at your market, your competition, and what is realistic for your roofing company.',
)

REMODELING = dict(
  slug='remodeling', crumb='Remodeling', chip='Remodeling Contractors', service_type='Remodeling company digital marketing',
  audience='Remodeling companies',
  title="SEO and Marketing for Remodelers | Outwork'em Digital",
  desc='SEO and marketing for remodeling companies. See how an Ohio remodeler reached 130 top-3 map pack rankings and 300% more lead flow. Book a call.',
  h1='SEO and Marketing for Remodelers',
  intro="Outwork'em Digital builds SEO and marketing for remodeling companies that want steady inquiries for kitchens, bathrooms, basements, and additions. We handle your website, Google Business Profile, reviews, and ads, and we track the leads that come from them.",
  image=('/img/who-we-serve-general-contractors.webp', 1600, 893, 'A contractor reviewing plans inside a framed home addition'),
  focus='center',
  sections=[
    ('cards', 'What does marketing for remodeling contractors include?',
     "It is the work that helps homeowners find your remodeling company, trust your work, and reach out. At Outwork'em Digital it covers your website, local SEO, Google Business Profile, reviews, Google Local Services Ads, and paid ads.",
     [card('web', 'Website design', 'Project galleries, a page for each service, and short forms built for remodeling prospects.', MK + 'website-design-services/', 'website design services'),
      card('pin_drop', 'Local SEO and Google Business Profile', 'Your profile and site pages set up for the towns you want projects in.', '/marketing-programs/local-seo/', 'Local SEO for home service companies'),
      card('search', 'Organic SEO', 'Pages and content that match how homeowners research a remodel.', MK + 'organic-seo-services/', 'organic SEO services'),
      card('star_rate', 'Reputation management', 'Review requests after each project and replies to reviews.', MK + 'reputation-management-services/', 'reputation management for home services'),
      card('storefront', 'Google Local Services Ads', 'Pay-per-lead ads at the top of Google.', MK + 'local-services-ads/', 'Local Services Ads management'),
      card('ads_click', 'PPC advertising', 'Google, Meta, or ChatGPT ads for the projects you want more of.', MK + 'ppc-advertising-services/', 'PPC advertising services')]),
    ('text', 'How did an Ohio remodeler win back local search?',
     ['Janecek Construction & Remodeling, a father-son company established in 1991, lost its Google visibility after a website rebuild by another agency. We rebuilt its digital foundation.'],
     [('Website rebuild:', "Owner interviews, trust-building content, and service pages for bathroom, kitchen, and basement remodeling."),
      ('Local SEO:', 'Google Business Profile work and location content for Chardon, Mentor, Painesville, and nearby areas.'),
      ('Pricing guidance:', 'Project price guidelines that build trust and help qualify leads.'),
      ('Portfolio and forms:', 'Before and after project photos and custom lead capture forms.')],
     a('/case-studies/janecek-construction-remodeling-case-study/', 'Read the Janecek Construction case study')),
    ('outcomes', 'What results can remodeling marketing bring?',
     'These are Janecek Construction results within 8 weeks of launch. Every market is different, so they are not a promise for yours.',
     [('Organic lead flow', '300% increase'),
      ('Top-3 map pack rankings', '130 high-value keywords'),
      ('Marketing return on investment', '875%'),
      ('Near me searches', '#1 for bathroom, kitchen, and home remodeling')]),
    ('text', 'How can a remodeling website bring better leads?',
     ['Homeowners compare remodelers for a while before they reach out. Your website should answer their questions and show your work, so the people who contact you already fit.'],
     [('Show finished projects.', 'Before and after photos of your own work.'),
      ('Give price guidance.', 'Ranges for common projects help filter out poor fits.'),
      ('One page per service.', 'Kitchens, bathrooms, basements, and additions each get their own.'),
      ('Keep forms short.', 'Ask for what you need to call back, and no more.')], None),
    ('text', 'Why does reputation management matter for remodelers?',
     ['A remodel puts your crew inside someone\'s home for days or weeks, so homeowners read reviews closely. Recent, genuine reviews and quick replies build trust before the first visit.',
      'Our system sends a review request by text and email after each completed project. We watch reviews across platforms and reply to them. We never gate reviews or ask only happy customers to leave one.'],
     [], a(*REP)),
    ('pricing', 'How much does marketing cost for a remodeling company?',
     'Marketing for a remodeling company starts at $350/month with our Local SEO + Google Business Profile plan. Full growth programs that add a custom website, SEO, reviews, Local Services Ads, and paid ads start at $2,500/month.'),
  ],
  faq_h2='Frequently asked questions about remodeling marketing',
  faq=[
    ('How much does remodeling SEO cost?', 'Remodeling SEO starts at $350/month with our Local SEO + Google Business Profile plan. Growth programs with a custom website, SEO, reviews, and ads start at $2,500/month. Every plan is month-to-month.'),
    ('How long does SEO take for a remodeling company?', 'It varies. Janecek Construction saw results within 8 weeks, but it had 30 years of work behind it. Timing depends on your market, your competition, and your Google Business Profile.'),
    ('Should a remodeler show prices on the website?', 'Price ranges help. They build trust and filter out inquiries that do not fit your projects.'),
    ('Do you guarantee first-page rankings for remodelers?', "No. No ethical agency can guarantee specific rankings, because Google's algorithm is outside anyone's control. We focus on steady work and clear monthly reporting."),
    ('Do I own my remodeling website?', 'Yes. You get full ownership of your website and hosting.'),
    ('Do you work with only one remodeler per area?', 'Yes. We accept one home service company per industry per service area, so we never market a direct competitor in your market.'),
  ],
  cta_h2='Ready to get more remodeling projects?',
  cta='Book a discovery call and we will look at your market, your competition, and what is realistic for your remodeling company.',
)

# Only what the program stylesheet lacks
STYLE = '''<style>
.tp-hero{grid-template-columns:1.05fr .95fr}
.tp-img{width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;border-radius:var(--radius);border:1px solid var(--line);display:block}
@media(max-width:1000px){.tp-hero{grid-template-columns:1fr}.tp-img{aspect-ratio:4/3}}
.tp-narrow{max-width:860px;margin-inline:auto}
.tp-narrow .pp-prose{margin:0 0 16px}
.tp-narrow .pp-list{margin:22px 0}
.tp-narrow a,.tp-table a{color:var(--orange-text);font-weight:600;text-decoration:underline;text-underline-offset:3px}
.tp-table{min-width:620px}
.tp-table th,.tp-table td{text-align:left}
.tp-table tbody th{position:static;width:30%}
.tp-after{text-align:center;margin-top:20px}
.pp-pre{display:block;font-family:var(--head);font-size:13px;color:var(--muted);text-align:center;margin-top:18px}
.tp-after a,.pp-pre a{color:var(--orange-text);font-weight:600;text-decoration:underline;text-underline-offset:3px}
</style>'''

def build(g):
    ORIGIN, BRAND, ic, ARROW, strip = g['ORIGIN'], g['BRAND'], g['ic'], g['ARROW'], g['strip']

    def head(title, lead=''):
        lead = f'\n    <p class="lead">{lead}</p>' if lead else ''
        return f'''  <div class="section-head center">
    <h2>{title}</h2>{lead}
  </div>'''

    def table(heads, rows):
        th = ''.join(f'<th scope="col">{h}</th>' for h in heads)
        body = ''.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>\n' for r in rows)
        return f'''  <p class="pp-compare-hint">Swipe sideways to see the whole table.</p>
  <div class="pp-compare-scroll tp-narrow" role="region" aria-label="{heads[0]} table" tabindex="0">
    <table class="pp-compare tp-table">
      <thead><tr>{th}</tr></thead>
      <tbody>
{body}      </tbody>
    </table>
  </div>'''

    def section(s, band):
        kind, title = s[0], s[1]
        if kind == 'cards':
            cards = ''.join(f'''    <article class="pp-inc">
      <div class="pp-inc-ic">{ic(i)}</div>
      <h3>{t}</h3>
      <p>{x}</p>
      <a class="pp-inc-more" href="{h}">See {an} {ic('arrow_forward')}</a>
    </article>
''' for i, t, x, h, an in s[3])
            inner = head(title, s[2]) + f'\n  <div class="pp-inc-grid">\n{cards}  </div>'
        elif kind == 'text':
            paras, items, link = s[2], s[3], s[4]
            body = ''.join(f'<p class="pp-prose">{p}</p>' for p in paras)
            if items:
                body += '<ul class="pp-list">' + ''.join(
                    f'<li>{ic("check_circle")}<span>{f"<strong>{k}</strong> " if k else ""}{v}</span></li>' for k, v in items) + '</ul>'
            if link: body += f'<p class="pp-prose">{link}</p>'
            inner = head(title) + f'\n  <div class="tp-narrow">{body}</div>'
        elif kind == 'results':
            rows = [(a(CASES[k][0], CASES[k][1]), CASES[k][2], r) for k, r in s[3]]
            inner = (head(title, s[2]) + '\n' + table(('Client', 'Trade', 'Result'), rows) +
                     '\n  <p class="tp-after">' + a('/case-studies/', 'See all home service marketing case studies') + '</p>')
        elif kind == 'compare':
            inner = head(title, s[2]) + '\n' + table(('Metric', 'Before', 'After'), s[3])
        elif kind == 'outcomes':
            inner = head(title, s[2]) + '\n' + table(('Measure', 'Result'), s[3])
        else:
            inner = (head(title, s[2]) + '\n' + table(('Plan', 'Price', 'What it covers'), PLANS) +
                     f'\n  <p class="pp-compare-note">{BILLING}</p>\n  <p class="tp-after">' +
                     a('/marketing-programs/', 'See all programs and pricing') + '</p>')
        return f'<section class="pp-section wrap{" band" if band else ""}">\n{inner}\n</section>\n\n'

    def schema(d, url):
        org = {'@id': ORIGIN + '/#organization'}
        graph = [
          {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': n, 'name': name, 'item': item} for n, (name, item) in enumerate(
              (('Home', ORIGIN + '/'), ('Who We Serve', ORIGIN + '/who-we-serve/'), (d['crumb'], url)), 1)]},
          {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': d['title'], 'description': d['desc'],
           'isPartOf': {'@id': ORIGIN + '/#website'}, 'publisher': org, 'breadcrumb': {'@id': url + '#breadcrumb'}},
          {'@type': 'Service', '@id': url + '#service', 'name': d['h1'], 'serviceType': d['service_type'], 'url': url,
           'audience': {'@type': 'BusinessAudience', 'name': d['audience']},
           'areaServed': {'@type': 'Country', 'name': 'United States'}, 'provider': org},
          {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
            {'@type': 'Question', 'name': strip(q), 'acceptedAnswer': {'@type': 'Answer', 'text': strip(x)}} for q, x in d['faq']]},
        ]
        return json.dumps({'@context': 'https://schema.org', '@graph': graph}, indent=1, ensure_ascii=False).replace('</', '<\\/')

    start = f'<a class="btn-cta" href="/schedule/">Book a Discovery Call {ARROW}</a>'
    tel = '<a href="tel:8336951214">833-695-1214</a>'

    for d in (PLUMBERS, ELECTRICIANS, ROOFING, REMODELING):
        url = f'{ORIGIN}/who-we-serve/{d["slug"]}/'
        t, desc = html.escape(d['title'], quote=True), html.escape(d['desc'], quote=True)
        src, w, h, alt = d['image']
        body = ''.join(section(s, i % 2 == 0) for i, s in enumerate(d['sections']))
        faq_band = ' band' if len(d['sections']) % 2 == 0 else ''
        page = f'''<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
{g['ANALYTICS']}
<title>{html.escape(d['title'], quote=False)}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Outwork&#39;em Digital">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{ORIGIN}/img/og-default.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ORIGIN}/img/og-default.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
{g['FONTS']}
<link rel="stylesheet" href="/css/service.afac007f00.css">
<link rel="stylesheet" href="{g['CSS_HREF']}">
{STYLE}
{g['THEME']}
<script type="application/ld+json">
{schema(d, url)}
</script>
{g['ICONS']}
<link rel="stylesheet" href="/css/nav-hover.css">
<script defer src="/js/nav-hover.js"></script>
</head>
<body>
<!-- Generated by _src/program-pages/build.py (trades.py). Edit the source, then rebuild. -->
{g['BODY_TOP']}<main id="main">

<section class="pp-hero wrap">
  <nav class="pp-crumbs" aria-label="Breadcrumb"><ol>
    <li><a href="/">Home</a></li><li><a href="/who-we-serve/">Who We Serve</a></li><li><span aria-current="page">{d['crumb']}</span></li>
  </ol></nav>
  <div class="pp-hero-grid tp-hero">
    <div>
      <div class="svc-chip">{ic('rocket_launch')}{d['chip']}</div>
      <h1>{d['h1']}</h1>
      <p class="pp-summary">{d['intro']}</p>
      <div class="pp-actions">
        {start}
        <a class="pp-book" href="tel:8336951214">Or call 833-695-1214</a>
      </div>
    </div>
    <img class="tp-img" src="{src}" width="{w}" height="{h}" alt="{alt}" style="object-position:{d['focus']}" fetchpriority="high" decoding="async">
  </div>
</section>

{body}<section class="faq-section wrap{faq_band}" aria-labelledby="faq-h">
  <div class="section-head center">
    <h2 id="faq-h">{d['faq_h2']}</h2>
  </div>
  <div class="accordion">
{g['_acc'](d['faq'], 1)}  </div>
</section>

<section class="final-cta wrap">
  <div class="cta-band">
    <h2>{d['cta_h2']}</h2>
    <p>{d['cta']} Or call <a href="tel:8336951214" style="color:inherit;text-decoration:none">833-695-1214</a>.</p>
    <div class="pp-cta-actions">
      {start}
    </div>
  </div>
</section>

</main>
{g['FOOTER']}

{open(os.path.join(g['SRC'], 'page.js')).read()}
<script defer src="/js/a11y-widget.js"></script>
<script defer src="/js/cookie-consent.js"></script>
<script defer src="/js/chatgpt-popup.js"></script>
<script defer src="/js/nav-a11y.js"></script>
</body>
</html>
'''
        out = os.path.join(g['ROOT'], 'who-we-serve', d['slug'], 'index.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w', encoding='utf-8').write(page)
        print('wrote', os.path.relpath(out, g['ROOT']))
