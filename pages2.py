from tpl import *
from pages1 import IITR_CREDIT, slideshow

# ---------------------------------------------------------------- RPTO
body = sec(split(
    head('Authorisation', 'A DGCA-authorised training organisation for remote pilots') +
    '<p>AARTI Foundation is authorised by the Directorate General of Civil Aviation (DGCA), Government of India, under Rule 39 of the Drone Rules, 2021, as a Remote Pilot Training Organisation (RPTO). Flying and ground training are based at the Greater Noida Extension Centre of IIT Roorkee.</p>'
    '<table><tr><th>Authorisation number</th><td>RPTO202600093</td></tr><tr><th>Valid</th><td>6 February 2026 to 5 February 2036</td></tr>'
    '<tr><th>Scope of approval</th><td>Rotorcraft, Medium class, Visual Line of Sight (day and night)</td></tr>'
    '<tr><th>Base of operations</th><td>GNEC, IIT Roorkee, Plot No. 20, Knowledge Park II, Greater Noida, Uttar Pradesh 201310</td></tr>'
    '<tr><th>Accountable Manager</th><td>Mr Vishal Tiwari</td></tr></table>',
    '<h3>Why medium-class training matters</h3><p>Medium-class drones carry the payloads that agriculture, surveying and logistics need: crop spraying, seeding, mapping and delivery. Operators need pilots who hold a Remote Pilot Certificate for this class, and few organisations train for it.</p>' +
    tick(['Training on a medium-class agricultural rotorcraft', 'Ground school, simulator practice and supervised flying', 'Day and night visual-line-of-sight operations',
          'On successful completion, the Remote Pilot Certificate is issued through the DGCA Digital Sky platform']), top=True), 'white')
body += sec(head('Courses', 'What we offer') + grid([
    card('Remote Pilot Certificate course', 'The DGCA-syllabus course for medium-class rotorcraft. Open to applicants aged 18 to 65 who have passed Class 10, as the Drone Rules require.', tag='Register your interest', tagcls='soon'),
    card('Drone technology workshops for colleges', 'A five-day hands-on workshop: regulations, components, assembly, calibration and flying. Our first, at JBIT Dehradun in April 2025, trained 41 students.', tag='On request', tagcls='open'),
    card('Drone-as-a-Service', 'Spraying, survey and mapping services for farmers, institutions and industry, operated by certified pilots. In preparation.', tag='In preparation', tagcls='soon')]) +
           '<p class="small" style="margin-top:18px">Batch dates and fees are announced on this page. To be told when the next batch opens, <a href="contact.html">write to us</a>.</p>')
body += sec(head('Opportunities', 'Who should talk to us') + grid([
    flat('Rural youth and farmer groups', 'A certificate that leads to work as a spraying or survey pilot. Sponsored seats are possible through CSR partners.'),
    flat('Women pilots', 'We reserve attention and, where sponsors allow, seats for women, in line with our Women in STEM work.'),
    flat('Drone start-ups', 'Test, demonstrate and train on your platform with us at Greater Noida.'),
    flat('Agri-input and survey companies', 'Train your field teams as certified pilots, or sponsor pilots in the districts you serve.')], 4), 'navy')
body += cta('Ask about the next remote pilot batch')
page('rpto.html', 'Drone Remote Pilot Training Organisation (RPTO)', 'AARTI Foundation RPTO: DGCA-authorised Remote Pilot Training Organisation (No. RPTO202600093) for medium-class rotorcraft, based at IIT Roorkee Greater Noida Extension Centre.', body,
     h1='Drone Remote Pilot Training Organisation', lead='Authorised by DGCA until 2036 to train remote pilots on medium-class rotorcraft, at the Greater Noida Extension Centre of IIT Roorkee.', eyebrow='Centres')

# ---------------------------------------------------------------- PROGRAMMES
body = sec(split(
    head('Business Accelerator and Leadership Programme', 'A week that changes how a factory is run') +
    '<p>Residential cohorts for owners and senior managers of manufacturing MSMEs and for start-up founders. Experts from IITR and ICAT, along with practising industry leaders, lead sessions on lean operations, quality, digital manufacturing, finance, leadership and access to government schemes.</p>' +
    tick(['Four cohorts completed; the first three reached more than 180 industries and start-ups', 'The fourth cohort was held with ICAT from 28 September to 1 October 2026',
          'Seats are added in each cohort for young start-ups and students', 'The fifth cohort is planned for December 2026']) +
    '<div class="btns"><a class="btn" href="contact.html">Nominate participants for the next cohort</a></div>',
    fig('bac-talk-wide.png', 'A speaker addressing participants of the Business Accelerator cohort', 'Session during the fourth cohort, September 2026.') + '<div class="btns"><a class="btn alt" href="events.html">All programmes, conferences and workshops, with photographs</a></div>'), 'white', 'bac')
body += sec(credit('The Business Accelerator cohorts are conducted under the Industry Accelerator project of IIT Roorkee, funded by the Ministry of Heavy Industries, Government of India, in collaboration with ICAT. The project\'s mandate is to train 300 industries.'), 'tight')
body += sec(head('Skilling', 'Training that ends with a skill you can use', 'Our standard operating procedure for capacity building commits us to equal access, safe learning environments and measured outcomes.') + grid([
    card('Industry 4.0 and smart manufacturing', 'From a three-hour introduction to multi-day programmes on the iFactory line.', 'ifactory-demo.jpg', 'Industry team watching a demonstration at the iFactory', 'ifactory.html', 'iFactory training'),
    card('Industrial automation', 'Controllers, motion, vision, safety and robotics on industrial training kits at the Centre for Precision Manufacturing.', 'cpm-safety.jpg', 'Safety automation training kit', 'cpm.html', 'CPM courses'),
    card('Drone technology', 'DGCA remote pilot training and hands-on workshops for colleges.', 'rpto-drone.png', 'Quadcopter drone with illuminated arms', 'rpto.html', 'Drone RPTO')]), '', 'skilling')
body += sec(split(
    head('EV Innovation Lab', 'Electric vehicle skills for students and rural youth') +
    '<p>The EV Innovation Lab at IIT Roorkee, supported by ICICI Foundation, trains participants to build, test and service electric-vehicle systems: battery packs, motors, controllers and charging.</p>' +
    tick(['EV training facility launched in March 2025 under "Tech for Transformation"', 'A two-day capacity-building course on EV batteries drew 116 participants', 'Trainees from rural Uttarakhand have been trained in EV technology and 3D printing']),
    head('Courses with partners', 'Certificates that carry the IIT Roorkee name') +
    '<p>Short courses in drone technology and electric vehicles are run with the Continuing Education Centre of IIT Roorkee.</p>'
    '<p>At IIT Roorkee, we also support the International Conference on Transforming Waste Management (March 2026) and the International Conference on Vision 2047 (April 2026).</p>', top=True), 'white', 'ev')
body += sec(split(
    '<p class="eyebrow">Women in STEM</p><h2>Opening the factory floor to women</h2>'
    '<p>In December 2025 the Confederation of Indian Industry gave AARTI Foundation a Special Recognition in the Young Organisation category of its Awards for Excellence in Women in STEM.</p>' +
    tick(['A three-day hands-on training programme in industrial automation for young women, March 2026', 'Capacity building for more than 200 young women alongside the Transforming Waste Management conference, March 2026',
          'Women-led Smart Village Centres and self-help-group enterprises in the hill districts of Uttarakhand',
          'Support to the Women in STEM Stakeholder Convergence Workshop of IIT Roorkee and Uttarakhand Technical University, Dehradun, 19 November 2026, attended by more than 200 women students, faculty and entrepreneurs']),
    '<blockquote>Strong industry-academia partnerships are the foundation of a self-reliant, innovation-led India. AARTI gives startups, industry and our researchers a common platform to co-create solutions.<footer>Prof. Vivek Kumar Malik, Dean, Sponsored Research and Industrial Consultancy, IIT Roorkee</footer></blockquote>'
    '<div class="btns"><a class="btn gold" href="csr.html">Sponsor seats for women</a></div>'), 'navy', 'women')
body += cta('Want a programme designed for your team or your district?')
page('programmes.html', 'Programmes and skilling', 'AARTI Foundation programmes: Business Accelerator and Leadership cohorts, Industry 4.0 and industrial automation training, EV Innovation Lab, drone courses and Women in STEM.', body,
     h1='Programmes and skilling', lead='Cohorts for business owners, hands-on courses for engineers and students, and focused programmes for women and rural youth.', eyebrow='Programmes')

# ---------------------------------------------------------------- RURAL
body = sec(split(
    head('Smart Village Centres', 'Technology that stays in the village') +
    '<p>A Smart Village Centre is a small, locally run hub where proven technologies are demonstrated, hired out and turned into livelihoods, mostly by women\'s groups. AARTI Foundation develops the model, trains the operators and brings in technology from IIT Roorkee.</p>'
    '<p>The first RuTAGe Smart Village Centre (RSVC) is at Khunt in Almora district, run with our partner NEHIR Himalayan Sansthan. In 2026, three Integrated Smart Village Centres were set up in Uttarakhand under the guidance of SETU Aayog, with CSR support from Rallis India Limited, a Tata enterprise.</p>',
    fig('isvc-women.jpg', 'Women of a self-help group outside a Smart Village Centre', 'Members of a women\'s group at a Smart Village Centre, Uttarakhand, March 2026.')), 'white')
body += sec(head('What the centres offer', 'Technologies and enterprises') + grid([
    flat('Sericulture', 'Mulberry plantation and silk rearing as a household enterprise; 70,000 mulberry saplings planted with women\'s groups.'),
    flat('Solar wool charkha', 'A solar-powered version of the Bageshwari charkha that raises a spinner\'s daily output.'),
    flat('Pico-hydro cold storage', 'Cold storage for hill produce run on small streams, so that farmers can wait for a fair price.'),
    flat('Air-cooled vending cart', 'A low-cost cart that keeps fruit and vegetables fresh through the selling day.')], 4))
champawat = '<figure class="champawat" id="champawat">' + slideshow([
    ('champawat-opening.webp', 'Ribbon cutting at the opening of the Integrated Smart Village Centre in Champawat'),
    ('champawat-address.webp', 'A speaker addresses the community at the launch in Champawat'),
    ('champawat-centre.webp', 'Guests at the entrance to the Integrated Smart Village Centre'),
    ('champawat-community.webp', 'Community members and guests outside the centre in Champawat')
], 'Integrated Smart Village Centre opening in Champawat') + '<figcaption class="cap">Launch of an Integrated Smart Village Centre, Champawat district, 2026.</figcaption></figure>'
body += sec(split(champawat,
                  head('Recognition and partners', 'A model others can copy') + tick([
                      'First prize for the RuTAGe Smart Village Centre framework at the Social Stock Exchange event of the National Stock Exchange, Varanasi, 31 August 2024',
                      'Harit Khulgad Nari Shakti Utsav, Almora, January 2026, with our partner NEHIR Himalayan Sansthan',
                      '"Roots of Resilience", a women-led plantation drive at the Harela festival, July 2025']) +
                  '<p>The centres follow the RuTAGe Smart Village Centre concept and are developed with IIT Roorkee.</p><div class="btns"><a class="btn" href="csr.html">Support a centre through CSR</a></div>'), 'white')
page('rural.html', 'Rural innovation: Smart Village Centres', 'AARTI Foundation Smart Village Centres in Uttarakhand: women-led rural enterprises built on appropriate technology, with SETU Aayog, Rallis India and IIT Roorkee.', body,
     h1='Rural innovation', lead='Women-led Smart Village Centres that turn appropriate technology into livelihoods in the hill districts of Uttarakhand.', eyebrow='Rural')

# ---------------------------------------------------------------- OPPORTUNITIES
O = lambda t, x, s='open': card(t, x, tag='Open now' if s == 'open' else 'Opening in 2027: register interest', tagcls=s)
body = sec(head('For students and young engineers', 'Learn on real machines, work on real problems') + grid([
    card('Industry 4.0 hands-on training', 'A three-hour session on the iFactory line for college batches of 15 to 18.', href='ifactory.html#book', more='Book a batch', tag='Open now', tagcls='open'),
    O('Industrial automation courses', 'Controllers, motion, vision, safety and robotics on industrial kits.'),
    O('Projects on industry problems', 'B.Tech., M.Tech. and Ph.D. projects on problem statements from our industry partners, through IIT Roorkee faculty.'),
    O('Internships at AARTI', 'Work with our teams on programmes, facilities and start-up support.'),
    O('Drone and EV workshops', 'Five-day drone technology workshops and EV capacity-building courses at your college or ours.'),
    O('Business Accelerator cohorts', 'Places for young founders in every cohort.'),
    O('AARTI Industry Fellowship', 'A paid semester inside a partner company, with a faculty mentor and a defined problem to solve.', 'soon'),
    O('Certified micro-credentials', 'Stackable certificates in smart manufacturing, automation, EV and drone operations.', 'soon'),
    O('Women in STEM sponsored seats', 'Sponsored places for women in automation, EV and remote pilot courses.', 'soon')]), 'white', 'students')
body += sec(head('For start-ups and innovators', 'Prove it, make it, sell it') + grid([
    O('Facility access', 'Prototype and test at the Centre for Precision Manufacturing, the iFactory and the EV Innovation Lab.'),
    O('Business Accelerator and Leadership Programme', 'A residential cohort with faculty, ICAT specialists and industry leaders.'),
    O('Mentoring and technology development', 'Work with IIT Roorkee faculty on the hard technical step in your product.'),
    O('Industry problem statements', 'Respond to problems posted by our partner companies.'),
    O('Prototype-to-production clinic', 'A monthly review of your design for manufacture, costing and vendor plan by practising engineers.', 'soon'),
    O('Pilot with industry', 'Structured, paid pilots of your product in a partner plant.', 'soon'),
    O('Testing and certification guidance', 'A guided route to automotive testing and certification with ICAT.', 'soon'),
    O('Demo day with investors and CSR funders', 'An annual showcase with ICAT for start-ups ready to raise or to deploy.', 'soon'),
    O('Drone and EV sandbox', 'A place to test and demonstrate drone and EV products at our Greater Noida and Roorkee facilities.', 'soon')]), '', 'startups')
body += sec(head('For industry', 'Research, people and a place to try things') + grid([
    O('Sponsored research', 'Send a problem statement; receive concept notes from IIT Roorkee faculty; fund the one you choose.'),
    O('Workforce training', 'Industry 4.0, industrial automation, EV and drone courses, standard or built around your plant.'),
    card('Technology demonstration visits', 'A guided half-day at the iFactory for your leadership team.', href='ifactory.html#book', more='Book a visit', tag='Open now', tagcls='open'),
    O('Membership of the Centre for Precision Manufacturing', 'Shape the research agenda and get priority access to facilities and students.'),
    O('CSR partnerships', 'Skilling, Women in STEM and Smart Village programmes with clear outcomes and reporting.'),
    O('Business Accelerator cohorts for your suppliers', 'Nominate your MSME suppliers to a cohort.'),
    card('CXO Leadership Course with iHUB', 'A leadership course for senior executives, offered in collaboration with iHUB DivyaSampark, IIT Roorkee.', tag='Opens in 2027', tagcls='soon'),
    O('Industry 4.0 readiness assessment', 'An assessment of your plant and a practical roadmap, starting with what pays back first.', 'soon'),
    O('Pilot-line trials', 'Try automation, vision and robot solutions on our lines before you buy.', 'soon'),
    O('Supplier development programmes', 'Cluster programmes for an OEM\'s suppliers on quality, delivery and digital readiness.', 'soon'),
    O('Annual smart manufacturing and EV conclave', 'A meeting of industry, start-ups and researchers, planned with ICAT.', 'soon')]), 'white', 'industry')
body += cta('Tell us which opportunity interests you')
page('opportunities.html', 'Opportunities for students, start-ups and industry', 'Opportunities at AARTI Foundation, IIT Roorkee: training, projects and internships for students; facilities, cohorts and pilots for start-ups; sponsored R&D, training and CSR for industry.', body,
     h1='Opportunities', lead='What is open today for students, start-ups and industry, and what we are opening next.', eyebrow='For you')

# ---------------------------------------------------------------- PARTNER
body = sec(head('Ways to work with us', 'Choose the kind of partnership that fits') + grid([
    card('Sponsor research', 'Your problem statement is circulated to IIT Roorkee faculty as a Request for Proposals. You choose the concept note you want to fund; the project runs under the Institute\'s sponsored-research rules.', href='cpm.html', more='How it works at CPM'),
    card('Train your people', 'Standard and customised programmes in Industry 4.0, industrial automation, electric vehicles and drones, at Roorkee, Greater Noida or your plant.', href='programmes.html#skilling', more='Training programmes'),
    card('Join a centre', 'Become a member of the Centre for Precision Manufacturing, or place your equipment and solutions in our laboratories for training and demonstration.', href='cpm.html', more='Centre for Precision Manufacturing'),
    card('Work with start-ups', 'Post a challenge, host a pilot or mentor a founder.', href='startups.html', more='Start-ups'),
    card('Fund a programme through CSR', 'Skilling for rural youth, Women in STEM, and Smart Village Centres.', href='csr.html', more='CSR partnerships'),
    card('Collaborate internationally', 'Joint programmes, delegations and research with universities and industry bodies abroad.', href='contact.html', more='Write to us')]), 'white')
body += sec(split(
    '<p class="eyebrow">CSR partnerships</p><h2>CSR that leaves skills and enterprises behind</h2>'
    '<p>AARTI Foundation is registered with the Ministry of Corporate Affairs to undertake CSR activities, and works with companies that want their CSR spending to produce employable skills and working rural enterprises.</p>' +
    tick(['Sponsored seats for women and rural youth in automation, EV and remote pilot courses', 'Setting up and running Smart Village Centres', 'Equipment and laboratories for skilling', 'Women in STEM programmes with schools, colleges and universities']) +
    '<p>Our CSR partners include Rallis India Limited (Integrated Smart Village Centres), Hella India Lighting and ICICI Foundation (EV Innovation Lab).</p>',
    '<table><tr><th>CSR registration (Form CSR-1)</th><td>CSR00079260</td></tr><tr><th>Legal form</th><td>Company registered under Section 8 of the Companies Act, 2013</td></tr>'
    '<tr><th>Income-tax registration</th><td>Registered under Sections 12A and 80G of the Income-tax Act, 1961</td></tr><tr><th>NGO Darpan</th><td>Registered</td></tr>'
    '<tr><th>Reporting</th><td>Utilisation certificates, progress reports and audited accounts for every funded programme</td></tr></table>'
    '<div class="btns"><a class="btn gold" href="csr.html">CSR programmes you can fund</a><a class="btn alt" style="color:#fff;border-color:#fff" href="disclosures.html">Statutory details</a></div>', top=True), 'navy', 'csr')
body += sec(head('Partners', 'Agreements and partnerships in force') + '<table>'
            '<tr><th>IIT Roorkee</th><td>Memorandum of Understanding, 25 September 2024, ten years</td></tr>'
            '<tr><th>Samarth Udyog Technology Forum (C4i4 Lab, Pune)</th><td>iFactory Industry 4.0 experience centre, 2025</td></tr>'
            '<tr><th>iHub DivyaSampark</th><td>Founding member, Centre for Precision Manufacturing, 2025</td></tr>'
            '<tr><th>OMRON Automation</th><td>Industrial automation, September 2026</td></tr>'
            '<tr><th>Hella India Lighting</th><td>Research and CSR, 2025</td></tr>'
            '<tr><th>Notofire</th><td>Research and internships, 2024</td></tr>'
            '<tr><th>Rallis India Limited</th><td>Integrated Smart Village Centres, December 2025</td></tr>'
            '<tr><th>Continuing Education Centre, IIT Roorkee</th><td>Courses and certification, May 2025</td></tr>'
            '<tr><th>NEHIR Himalayan Sansthan</th><td>Partner for the RuTAGe Smart Village Centre at Khunt, Almora</td></tr></table>', 'white')
body += cta('Start a conversation about partnering with AARTI')
page('partner.html', 'Partner with us', 'Partner with AARTI Foundation at IIT Roorkee: sponsored research, workforce training, centre membership, start-up pilots and CSR partnerships (CSR-1 registered).', body,
     h1='Partner with us', lead='Sponsored research, workforce training, centre membership and CSR programmes, with IIT Roorkee\'s faculty and facilities behind them.', eyebrow='For industry and CSR')

# ---------------------------------------------------------------- AWARDS
body = sec('<p class="eyebrow">Awards</p><h2>Recognition</h2>' +
           award('2026', 'Grand Jury Winner, Section 8 Accelerator category', 'CII Industry Academia Partnership Awards 2026. The award was received on 27 November 2026 by Prof. K. K. Pant, Prof. Vivek Kumar Malik, Prof. Akshay Dvivedi, Ms Shinjinee Mishra and Mr Vishal Tiwari.') +
           '<div style="max-width:820px;margin:4px 0 34px">' + fig('award-cii-2026.jpg', 'The Grand Jury award being received on stage at the CII Global Summit on Industry-Academia Partnership', 'The Grand Jury award being received at the CII Global Summit on Industry-Academia Partnership, New Delhi, 27 November 2026.', 1400, 980) + '</div>' +
           award('2025', 'Special Recognition, Young Organisation category', 'CII Awards for Excellence in Women in STEM 2025, presented in New Delhi on 17 December 2025.') +
           '<figure style="max-width:820px;margin:4px 0 34px"><div style="aspect-ratio:598/353;overflow:hidden;border-radius:var(--radius)">' +
           img('award-stem-2025.png', 'Award recipients on stage at the CII Global Summit in New Delhi', 603, 435) +
           '</div><figcaption class="cap">CII Awards for Excellence in Women in STEM, New Delhi, 17 December 2025.</figcaption></figure>' +
           award('2024', 'First prize, RuTAGe Smart Village Centre framework', 'Social Stock Exchange event of the National Stock Exchange, Varanasi, 31 August 2024.') +
           '<figure style="max-width:820px;margin:4px 0 34px"><div style="aspect-ratio:860/580;overflow:hidden;border-radius:var(--radius)">' +
           img('award-rutage-2024.png', 'The RuTAGe Smart Village Centre team receiving first prize on stage', 901, 624) +
           '</div><figcaption class="cap">First prize for the RuTAGe Smart Village Centre framework at the NSE Social Stock Exchange event in Varanasi, 31 August 2024.</figcaption></figure>' +
           '<div class="split" style="margin-top:40px"><blockquote>When industry and academia work as true partners, ideas become technologies, technologies become enterprises, and enterprises create national value.<footer>Prof. K. K. Pant, Director, IIT Roorkee</footer></blockquote>'
           '<blockquote>Strong industry-academia partnerships are the foundation of a self-reliant, innovation-led India. AARTI gives startups, industry and our researchers a common platform to co-create solutions, and this award motivates us to build deeper and more lasting collaborations.<footer>Prof. Vivek Kumar Malik, Dean, Sponsored Research and Industrial Consultancy, IIT Roorkee</footer></blockquote></div>', 'navy')
body += sec(split(head('Milestones', 'The story so far') + '<ul class="tl">' + ''.join('<li><time>%s</time><b>%s</b> %s</li>' % x for x in [
    ('June 2024', 'AARTI Foundation incorporated', 'as a Section 8 company at IIT Roorkee.'),
    ('August 2024', 'First prize at the Social Stock Exchange event', 'for the RuTAGe Smart Village Centre model.'),
    ('September 2024', 'Memorandum of Understanding with IIT Roorkee', 'signed for ten years.'),
    ('March 2025', 'EV training facility launched', 'under "Tech for Transformation".'),
    ('December 2025', 'CII Special Recognition', 'for excellence in Women in STEM; partnership with Rallis India for Integrated Smart Village Centres.'),
    ('February 2026', 'DGCA authorisation', 'as a Remote Pilot Training Organisation, valid for ten years.'),
    ('April 2026', 'Industrial Automation facilities inaugurated', 'by the Hon\'ble Governor of Himachal Pradesh.'),
    ('2026', 'iFactory opens', 'as part of the national C4i4 Industry 4.0 network.'),
    ('September 2026', 'OMRON Automation joins', 'the Centre for Precision Manufacturing; fourth Business Accelerator cohort held with ICAT.'),
    ('November 2026', 'Grand Jury Winner', 'at the CII Industry Academia Partnership Awards 2026.')]) + '</ul>',
    head('In the news', 'Coverage') + tick([
        'Garhwal Post, March 2026: Integrated Smart Village Centre at Kanwad, Champawat, set up with Rallis India and AARTI',
        'IIT Roorkee, February 2026: trainees from rural Uttarakhand trained in 3D printing and EV technology at the EV Innovation Lab',
        'SETU Aayog, December 2025: partnership of SETU Aayog, IIT Roorkee and Rallis India with AARTI Foundation',
        'BW Education, March 2025: "Tech for Transformation" EV training facility launched']) +
    '<article id="harit-khulgad" style="margin-top:26px;scroll-margin-top:100px">' +
    fig('harit-khulgad-eduadvice.jpg', 'Participants gathered under a patterned canopy in Khunt, Almora', 'Harit Khulgad, Khunt village, Almora. Photo courtesy of EduAdvice.', 943, 530) +
    '<h3 style="margin:18px 0 8px">Harit Khulgad celebrates women farmers in Almora</h3>'
    '<p>In Khunt village, farmers grow turmeric and ginger alongside mulberry to protect the soil and earn income from several crops. IIT Roorkee leads this work through the RuTAG Smart Village Centre in partnership with AARTI Foundation, SETU Aayog, Nehir Himalayan Sansthan and local residents.</p>'
    '<p>At the Harit Khulgad Nari Shakti Utsav on 17 January 2026, women shared how farming had helped them earn an income and speak up in village meetings.</p>'
    '<a href="https://eduadvice.in/educational-news-details/multistakeholders-effort/9480">Read the EduAdvice report, 22 January 2026</a></article>', top=True), 'white')
page('awards.html', 'Awards and news', 'Awards and news of AARTI Foundation: Grand Jury Winner at the CII Industry Academia Partnership Awards 2026, CII Women in STEM Special Recognition 2025, milestones and media coverage.', body,
     h1='Awards and news', lead='Recognition from the Confederation of Indian Industry in 2025 and 2026, and the milestones behind it.', eyebrow='Recognition')

# ---------------------------------------------------------------- CONTACT
body = sec(split(
    head('Write to us', 'Tell us what you need') +
    '<form class="enq" data-to="%s"><label>Your name<input name="name" required autocomplete="name"></label><label>Organisation or institution<input name="org" autocomplete="organization"></label>'
    '<label>I am<select name="iam"><option>From industry</option><option>A start-up founder</option><option>A student</option><option>From a college or university</option><option>A CSR or funding partner</option><option>From the media</option><option>Other</option></select></label>'
    '<label>I am interested in<select name="topic"><option>Sponsored research or a problem statement</option><option>Training for my team</option><option>A visit to the iFactory or CPM</option><option>Start-up support</option><option>Remote pilot (drone) training</option><option>Business Accelerator cohort</option><option>CSR partnership</option><option>Internship or project</option><option>Something else</option></select></label>'
    '<label>Your message<textarea name="msg" required></textarea></label><button class="btn" type="submit">Open e-mail to send</button><p class="small" style="margin:0">This form opens your e-mail program with the details filled in. Nothing is stored on this website.</p></form>' % MAIL,
    '<h3>AARTI Foundation</h3><p>Indian Institute of Technology Roorkee<br>Roorkee, Uttarakhand 247667, India</p><p><a href="mailto:%s">%s</a></p>'
    '<h3 style="margin-top:28px">iFactory and Centre for Precision Manufacturing</h3><p>6th Floor, New Chemistry Building, IIT Roorkee<br><a href="mailto:ifactory.iit_roorkee@c4i4.org">ifactory.iit_roorkee@c4i4.org</a></p>'
    '<h3 style="margin-top:28px">Remote Pilot Training Organisation</h3><p>GNEC, IIT Roorkee, Plot No. 20, Knowledge Park II<br>Greater Noida, Uttar Pradesh 201310</p>'
    '<h3 style="margin-top:28px">Registered office</h3><p>Main Building, IIT Roorkee, Haridwar Highway<br>Roorkee, Uttarakhand 247667</p>'
    '<h3 style="margin-top:28px">Reaching Roorkee</h3><p class="small">Roorkee is on the Delhi to Haridwar rail line and National Highway 334, about 180 km from Delhi. The nearest airport is Jolly Grant, Dehradun.</p>' % (MAIL, MAIL), top=True), 'white')
body += sec(head('Careers and tenders', 'Work with AARTI') + grid([
    card('Current openings', 'Open positions are advertised here with the last date and the method of application. There are no open advertisements at present.'),
    card('Tenders and calls for bids', 'Tenders are published here with their documents and corrigenda. There are no open tenders at present.'),
    card('Internships and projects', 'Students may write to us at any time with a CV and the area they wish to work in.', href='opportunities.html#students', more='Opportunities for students')]), '', 'careers')
page('contact.html', 'Contact', 'Contact AARTI Foundation, IIT Roorkee: enquiries from industry, start-ups, students and CSR partners; addresses of the iFactory, CPM and the drone RPTO; careers and tenders.', body,
     h1='Contact', lead='One e-mail reaches the whole team. Tell us who you are and what you need, and the right person will reply.', eyebrow='Get in touch')

# ---------------------------------------------------------------- DISCLOSURES
body = sec(head('Statutory information', 'Who we are in law') + '<table>'
           '<tr><th>Name</th><td>AARTI (Automotive and Allied Research and Technology Innovations) Foundation</td></tr>'
           '<tr><th>Legal form</th><td>Company limited by guarantee, registered under Section 8 of the Companies Act, 2013 (not for profit)</td></tr>'
           '<tr><th>Corporate Identity Number (CIN)</th><td>U72100UT2024NPL017533</td></tr><tr><th>Date of incorporation</th><td>11 June 2024</td></tr>'
           '<tr><th>Registrar of Companies</th><td>Uttarakhand</td></tr><tr><th>Registered office</th><td>Main Building, IIT Roorkee, Haridwar Highway, Roorkee, Uttarakhand 247667</td></tr>'
           '<tr><th>CSR registration (Form CSR-1)</th><td>CSR00079260</td></tr><tr><th>Income-tax registration</th><td>Registered under Sections 12A and 80G of the Income-tax Act, 1961</td></tr>'
           '<tr><th>Goods and Services Tax</th><td>Registered</td></tr><tr><th>NGO Darpan (NITI Aayog)</th><td>Registered</td></tr>'
           '<tr><th>DGCA authorisation</th><td>Remote Pilot Training Organisation No. RPTO202600093, valid to 5 February 2036</td></tr>'
           '<tr><th>Accounts</th><td>Audited every year by an independent statutory auditor. Audited statements are shared with funding partners on request.</td></tr>'
           '<tr><th>Board of Directors</th><td><a href="about.html#board">See the Board</a></td></tr></table>'
           '<p class="small" style="margin-top:14px">As a Section 8 company, AARTI Foundation applies its income solely to its objects and pays no dividend to its members.</p>', 'white')
body += sec(split(
    '<h2 id="privacy">Privacy</h2><p>This website does not use cookies for tracking and does not collect personal information automatically. If you write to us, we use your name and contact details only to reply and to work with you, and we do not share them with others except where the programme you have joined requires it. To ask what we hold about you, or to have it corrected or removed, write to <a href="mailto:%s">%s</a>.</p>'
    '<h3>Policies</h3><p>AARTI Foundation follows written policies and standard operating procedures, including a procedure for capacity-building programmes that covers equal access, safe conduct, prevention of harassment and data privacy. Copies are available to partners on request.</p>' % (MAIL, MAIL),
    '<h2 id="terms">Terms of use</h2><p>The content of this website is provided for information. Programme dates, fees and eligibility are confirmed only in writing by AARTI Foundation. Names and marks of other organisations belong to their owners and are used here to describe our work with them.</p>'
    '<p>Projects described as projects of IIT Roorkee are those of the Institute; AARTI Foundation works on them under its Memorandum of Understanding with IIT Roorkee.</p>'
    '<p>Photographs are from AARTI Foundation\'s own events and facilities. If you appear in a photograph and would like it removed, please write to us.</p>', top=True))
page('disclosures.html', 'Statutory disclosures, privacy and terms', 'Statutory information of AARTI Foundation: Section 8 company, CIN, CSR-1 registration, 12A and 80G, DGCA RPTO authorisation, privacy and terms of use.', body,
     h1='Statutory disclosures', lead='The registrations and rules under which AARTI Foundation works.', eyebrow='Transparency')
