from tpl import *

# ---------------------------------------------------------------- CSR
C = lambda t, x, s: card(t, x, tag='Schedule VII ' + s)
body = sec(split(
    head('Why AARTI', 'A CSR partner with an IIT behind every programme') + tick([
        '<b>Registered to undertake CSR.</b> Form CSR-1 registration number CSR00079260, as a company under Section 8 of the Companies Act, 2013.',
        '<b>Delivered at IIT Roorkee.</b> Programmes run in the Institute\'s laboratories with its faculty, on industrial equipment.',
        '<b>Strong governance.</b> A Board chaired by the Director of IIT Roorkee, with ICAT represented, and accounts audited every year.',
        '<b>Recognised by industry.</b> CII Grand Jury Winner 2026 and CII Women in STEM Special Recognition 2025.',
        '<b>Every rupee traceable.</b> Each grant has its own project code, utilisation certificate and completion report.']),
    fig('isvc-women.jpg', 'Women of a self-help group at a Smart Village Centre funded through CSR', 'Members of a women\'s group at an Integrated Smart Village Centre, set up with CSR support from Rallis India Limited.')), 'white')
body += sec(head('Programmes you can fund', 'Eight ways to turn a CSR budget into skills and livelihoods', 'Each programme can start with a single batch or a single centre and grow with your commitment. We prepare the budget to the size you choose.') + grid([
    C('Women in STEM skilling', 'Sponsor batches of young women in industrial automation, Industry 4.0 and EV technology, trained on real equipment at IIT Roorkee.', '(ii) and (iii)'),
    C('Drone pilots for rural livelihoods', 'Sponsor seats for rural youth and members of women\'s self-help groups in our DGCA-authorised remote pilot training, leading to work in crop spraying and survey.', '(ii), (iii) and (x)'),
    C('Integrated Smart Village Centres', 'Set up and run a centre in a hill district: appropriate technology, training and women-led enterprise. Three centres are running in Uttarakhand.', '(x) and (iii)'),
    C('EV and green skills', 'Training for ITI, polytechnic and rural youth at the EV Innovation Lab: batteries, motors, controllers and charging.', '(ii) and (iv)'),
    C('Train the trainers', 'Faculty of ITIs, polytechnics and engineering colleges learn at the iFactory to teach smart manufacturing in their own institutions.', '(ii)'),
    C('STEM exposure for schools', 'Hands-on days at the iFactory and the laboratories for students and teachers of government schools.', '(ii)'),
    C('Research for public good', 'Assistive devices, waste-to-value and clean technology, developed with IIT Roorkee faculty and taken to users.', '(ix) and (iv)'),
    C('Equipment and laboratories', 'Add a training cell or a laboratory that carries your name and is used for skilling throughout the year.', '(ii)')], 4) +
            '<p class="small" style="margin-top:16px">The references are to the areas listed in Schedule VII of the Companies Act, 2013. Each company decides eligibility under its own CSR policy; we provide the documents its CSR committee needs.</p>')
body += sec(head('How your funds are managed', 'From first conversation to completion report') + grid([
    flat('1. Proposal', 'Tell us your focus area and geography. We send a short proposal with outcomes, budget and timeline within two weeks.'),
    flat('2. Agreement', 'A Memorandum of Understanding sets out the outcomes, the payment schedule and the reporting.'),
    flat('3. Delivery', 'The grant is recorded under its own project code. Your team is welcome to visit, volunteer and meet the participants.'),
    flat('4. Reporting', 'Quarterly progress reports with numbers and photographs, and data for your impact assessment where you need one.'),
    flat('5. Closure', 'A completion report and a utilisation certificate, supported by our audited accounts.')], 5), 'navy')
body += sec(split(
    head('Partners so far', 'Companies that have funded work through AARTI') + '<table>'
    '<tr><th>Rallis India Limited, a Tata enterprise</th><td>Integrated Smart Village Centres in Uttarakhand, under the guidance of SETU Aayog</td></tr>'
    '<tr><th>ICICI Foundation</th><td>EV Innovation Lab at IIT Roorkee</td></tr>'
    '<tr><th>Hella India Lighting</th><td>Research for cleaner manufacturing and safer vehicles</td></tr></table>'
    '<h3 style="margin-top:28px">Our credentials</h3><table>'
    '<tr><th>CSR registration (Form CSR-1)</th><td>CSR00079260</td></tr><tr><th>Legal form</th><td>Section 8 company, CIN U72100UT2024NPL017533</td></tr>'
    '<tr><th>Income-tax registration</th><td>Registered under Sections 12A and 80G of the Income-tax Act, 1961</td></tr><tr><th>NGO Darpan</th><td>Registered</td></tr></table>'
    '<div class="btns"><a class="btn alt" href="assets/docs/AARTI-Foundation-CSR-brief.pdf">Download the CSR brief (PDF)</a><a class="btn alt" href="disclosures.html">Statutory details</a></div>',
    head('Request a proposal', 'Tell us what your company cares about') +
    '<form class="enq" data-to="%s" data-subject="CSR proposal request"><input type="hidden" name="iam" value="A CSR or funding partner"><label>Your name<input name="name" required autocomplete="name"></label><label>Company<input name="org" data-l="Company" required autocomplete="organization"></label>'
    '<label>Focus area<select name="topic" data-l="Focus area"><option>Women in STEM skilling</option><option>Drone pilots for rural livelihoods</option><option>Integrated Smart Village Centres</option><option>EV and green skills</option><option>Train the trainers</option><option>STEM exposure for schools</option><option>Research for public good</option><option>Equipment and laboratories</option><option>Not sure yet</option></select></label>'
    '<label>Geography, budget range and timeline, if known<textarea name="msg" data-l="Geography, budget and timeline" required></textarea></label><button class="btn" type="submit">Open e-mail to send</button><p class="small" style="margin:0">This form opens your e-mail program with the details filled in. Nothing is stored on this website.</p></form>' % MAIL, top=True), 'white', 'proposal')
body += cta('Plan next year\'s CSR with AARTI and IIT Roorkee', 'Request a proposal', '#proposal')
page('csr.html', 'CSR partnerships', 'CSR partnerships with AARTI Foundation at IIT Roorkee (Form CSR-1 No. CSR00079260): fund Women in STEM skilling, drone pilots for rural livelihoods, Smart Village Centres, EV skills and research for public good.', body,
     h1='CSR partnerships', lead='Fund skills, women in technology and village enterprises, delivered in the laboratories of IIT Roorkee and reported in full.', eyebrow='For CSR teams')
