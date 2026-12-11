from tpl import *


def slideshow(tiles, label):
    # photographs that move on by themselves, with small photographs below to pick one
    slides = ''.join('<div class="ifs-slide%s">%s</div>' % (' on' if i == 0 else '', img(src, alt, 880, 550, lazy=i > 0)) for i, (src, alt) in enumerate(tiles))
    thumbs = ''.join('<button type="button" class="%s" aria-label="Show photograph %d of %d">%s</button>' % ('on' if i == 0 else '', i + 1, len(tiles), img(src, '', 880, 550)) for i, (src, alt) in enumerate(tiles))
    return '<div class="ifs" aria-roledescription="carousel" aria-label="%s"><div class="ifs-main">%s<span class="ifs-bar"><i></i></span></div><div class="ifs-thumbs">%s</div></div>' % (label, slides, thumbs)



IITR_CREDIT = ('The Industry Accelerator and the Centre of Excellence are projects of IIT Roorkee, funded by the Ministry of Heavy Industries, '
               'Government of India, under the Scheme for Enhancement of Competitiveness in the Indian Capital Goods Sector (Phase II), in collaboration with ICAT. '
               'AARTI Foundation carries out the industry-facing work of these projects under its Memorandum of Understanding with IIT Roorkee.')

# ---------------------------------------------------------------- HOME
body = '''
<section class="hero"><div class="wrap">
<div>
<a class="badge" href="awards.html"><i>New</i> Grand Jury Winner, CII Industry Academia Partnership Awards 2026</a>
<h1>Where research becomes industry.</h1>
<p class="lead">AARTI Foundation is the industry accelerator at IIT Roorkee. We help start-ups and manufacturers take technology from the laboratory to the shop floor, and we train the people who will run it.</p>
<div class="btns"><a class="btn" href="partner.html">Work with us</a><a class="btn alt" href="opportunities.html">See opportunities</a></div>
</div>
<figure>%s<figcaption>Tata Steel team at the collaborative robot in the iFactory, IIT Roorkee, November 2026.</figcaption></figure>
</div>
<div class="wrap statwrap"><div class="stats">
<div><b>180+</b><span>industries and start-ups in our first three Business Accelerator cohorts</span></div>
<div><b>1 of 10</b><span>iFactory centres in the national C4i4 Industry 4.0 network</span></div>
<div><b>10 years</b><span>of DGCA authorisation as a Remote Pilot Training Organisation, 2026 to 2036</span></div>
<div><b>3</b><span>Integrated Smart Village Centres set up in Uttarakhand</span></div>
</div></div>
</section>
''' % img('hero-tata.jpg', 'Tata Steel team watching a demonstration of the collaborative robot on the iFactory line', 1137, 853, lazy=False)

body += sec(split(
    head('Who we are', 'A not-for-profit company built to connect IIT Roorkee\'s research with Indian industry') +
    '<p>AARTI (Automotive and Allied Research and Technology Innovations) Foundation is a company registered under Section 8 of the Companies Act, 2013. It was established at IIT Roorkee in collaboration with the International Centre for Automotive Technology (ICAT), under the aegis of the Ministry of Heavy Industries, Government of India, and is governed by its own Board of Directors.</p>'
    '<p>Our work is to move good ideas across the gap between a laboratory result and a product that a factory can make: from technology readiness to manufacturing readiness.</p>'
    '<div class="btns"><a class="btn alt" href="about.html">About AARTI</a></div>',
    tick(['<b>Accelerate start-ups</b> with mentoring, facilities and industry access',
          '<b>Solve industry problems</b> through sponsored research with IIT Roorkee faculty',
          '<b>Run shared facilities</b> for precision manufacturing, Industry 4.0, electric vehicles and drones',
          '<b>Train people</b>: students, working engineers, entrepreneurs and rural youth',
          '<b>Take technology to villages</b> through women-led Smart Village Centres',
          '<b>Bring partners together</b> through cohorts, conferences and international collaboration'])), 'white')

body += sec(head('Start here', 'Three doors into AARTI', 'Tell us who you are and we will show you what is open to you today.') + grid([
    '<a class="door" href="opportunities.html#students"><span class="n">01</span><h3>Students and young engineers</h3><ul><li>Hands-on Industry 4.0 and automation training</li><li>Projects on real industry problems</li><li>Internships, drone and EV courses</li></ul><b class="go">Opportunities for students &rarr;</b></a>',
    '<a class="door" href="opportunities.html#startups"><span class="n">02</span><h3>Start-ups and innovators</h3><ul><li>Prototype and test in our facilities</li><li>Business Accelerator cohorts</li><li>Mentors from IIT Roorkee, ICAT and industry</li></ul><b class="go">Opportunities for start-ups &rarr;</b></a>',
    '<a class="door" href="opportunities.html#industry"><span class="n">03</span><h3>Industry and CSR partners</h3><ul><li>Sponsored R&amp;D and problem statements</li><li>Workforce training in smart manufacturing</li><li>CSR programmes with measurable outcomes</li></ul><b class="go">Opportunities for industry &rarr;</b></a>']))

body += sec(head('Centres and facilities', 'Places where things actually get built', 'Three working facilities, open to industry, start-ups and students.') + grid([
    card('Centre for Precision Manufacturing', 'Industrial research with industry, set up at IIT Roorkee in collaboration with the University of Akron, USA. Industrial automation, smart manufacturing and metrology under one roof.', 'cpm-cell.jpg', 'Robotic cell with automatic tool changer at the Centre for Precision Manufacturing', 'cpm.html', 'Visit CPM'),
    card('iFactory: Industry 4.0 experience centre', 'A working model factory in the C4i4 iFactory Network, an initiative of the Ministry of Heavy Industries. See, try and learn digital manufacturing on a live assembly line.', 'ifactory-students.jpg', 'Students working on the assembly line of the iFactory', 'ifactory.html', 'Visit the iFactory'),
    card('Drone Remote Pilot Training Organisation', 'Authorised by the Directorate General of Civil Aviation (DGCA) to train and certify remote pilots, with its base at the IIT Roorkee Greater Noida Extension Centre.', 'rpto.svg', 'Illustration of a quadcopter drone', 'rpto.html', 'About the RPTO')]), 'white')

body += sec(split(
    '<p class="eyebrow">Recognition</p><h2>Recognised by Indian industry, two years in a row</h2>' +
    award('2026', 'Grand Jury Winner, Section 8 Accelerator category', 'CII Industry Academia Partnership Awards 2026, received on 27 November 2026.') +
    award('2025', 'Special Recognition, Young Organisation category', 'CII Awards for Excellence in Women in STEM 2025, New Delhi.') +
    award('2024', 'First prize for the RuTAGe Smart Village Centre model', 'Social Stock Exchange event of the National Stock Exchange, Varanasi.') +
    '<div class="btns"><a class="btn gold" href="awards.html">All awards and news</a></div>',
    '<blockquote>When industry and academia work as true partners, ideas become technologies, technologies become enterprises, and enterprises create national value.<footer>Prof. K. K. Pant, Director, IIT Roorkee and Chairperson, AARTI Foundation</footer></blockquote>'), 'navy')

body += sec(head('Programmes', 'Skills, enterprise and inclusion', 'See every <a href="events.html">capacity-building programme, conference and workshop</a>, with photographs.') + grid([
    card('Business Accelerator and Leadership Programme', 'Residential cohorts for MSME owners, plant heads and founders. Four cohorts completed, the fourth with ICAT.', 'bac-room.jpg', 'Participants in a Business Accelerator cohort session', 'programmes.html#bac', 'About the cohorts'),
    card('Women in STEM', 'Hands-on training for young women in automation and manufacturing, and women-led rural enterprises. Recognised by CII in 2025.', 'isvc-women.jpg', 'Women members of a Smart Village Centre in Uttarakhand', 'programmes.html#women', 'Our work with women'),
    card('Smart Village Centres', 'Appropriate technology and enterprise for hill villages of Uttarakhand, with SETU Aayog and CSR partners.', 'isvc-audience.jpg', 'Community gathering at the launch of an Integrated Smart Village Centre', 'rural.html', 'Rural innovation')]))

body += sec(split(
    '<p class="eyebrow">For CSR teams</p><h2>Put your CSR where skills and enterprises are built</h2>'
    '<p>AARTI Foundation is registered to undertake CSR (Form CSR-1 No. CSR00079260). Programmes are delivered in the laboratories of IIT Roorkee, and every grant has its own project code, utilisation certificate and completion report.</p>'
    '<div class="btns"><a class="btn gold" href="csr.html">CSR programmes you can fund</a><a class="btn alt" style="color:#fff;border-color:#fff" href="csr.html#proposal">Request a proposal</a></div>',
    tick(['Women in STEM skilling on industrial equipment', 'Drone pilot certification for rural youth and women\'s groups', 'Integrated Smart Village Centres in hill districts', 'EV and green skills for ITI and polytechnic students', 'Research for public good with IIT Roorkee faculty'])), 'navy')
body += sec(head('Our ecosystem', 'The institutions we work with') + chips(['IIT Roorkee', 'ICAT', 'C4i4 Lab, Pune', 'iHub DivyaSampark', 'OMRON Automation', 'Hella India Lighting', 'Notofire', 'Rallis India', 'ICICI Foundation', 'SETU Aayog, Uttarakhand', 'Continuing Education Centre, IIT Roorkee', 'JBIT Dehradun', 'NEHIR Himalayan Sansthan']) +
            '<p class="small" style="margin-top:16px">Names are listed with reference to signed agreements or completed programmes. <a href="partner.html">How to partner with AARTI</a></p>', 'white tight')
body += cta('Have a manufacturing problem, a prototype or a training need?')
page('index.html', 'AARTI Foundation | Industry Accelerator, IIT Roorkee', 'AARTI Foundation is the industry accelerator at IIT Roorkee: start-up acceleration, precision manufacturing, Industry 4.0 iFactory, DGCA drone pilot training and skilling.', body)

# ---------------------------------------------------------------- ABOUT
P = lambda role, name, note: '<div class="person"><i>%s</i><b>%s</b><span>%s</span></div>' % (role, name, note)
body = sec(split(
    head('Mandate', 'Why AARTI exists') +
    '<p>India produces excellent research and has a large manufacturing base, but too few ideas travel from one to the other. AARTI Foundation was incorporated on 11 June 2024 to close that gap in the automotive and allied technology sectors.</p>'
    '<p>As a Section 8 company, AARTI applies all its income to its objects. It pays no dividend, and its accounts are audited every year.</p>',
    '<h3>What our Memorandum of Association asks us to do</h3>' + tick([
        'Serve as an accelerator for start-ups, using the knowledge of IIT Roorkee and the industry insight of ICAT',
        'Take technology from readiness in the laboratory (TRL) to readiness for manufacture (MRL)',
        'Develop intellectual property and support its licensing and commercialisation',
        'Bring innovative technologies to market in the automotive and allied sectors',
        'Share knowledge through seminars, workshops, exhibitions and delegations',
        'Build international collaborations',
        'Provide training, certification and short-term courses',
        'Build an innovation and start-up ecosystem linking academia, industry and finance']), top=True), 'white')

body += sec(head('How we fit together', 'AARTI, IIT Roorkee, ICAT and the Ministry of Heavy Industries') + grid([
    flat('IIT Roorkee', 'Home of the research, faculty and laboratories. AARTI works with the Institute under a ten-year Memorandum of Understanding signed on 25 September 2024.'),
    flat('ICAT', 'The International Centre for Automotive Technology brings testing, certification and automotive industry experience, and is represented on our Board.'),
    flat('Ministry of Heavy Industries', 'Funds the Industry Accelerator and Centre of Excellence projects of IIT Roorkee and the national C4i4 iFactory Network.'),
    flat('AARTI Foundation', 'The independent, not-for-profit company that runs the industry-facing programmes, facilities and partnerships.')], 4) + credit(IITR_CREDIT))

body += sec(split(
    '<p class="eyebrow">Vision</p><blockquote>To establish a global ecosystem where every innovation seamlessly transitions from concept to commercialization, creating a self-reliant and economically empowered society.</blockquote>'
    '<h3 style="margin-top:34px">Core values</h3>' + chips(['Innovation and excellence', 'Commitment to sustainability', 'Technological advancement', 'Ethics and integrity', 'Commitment to social responsibilities']),
    '<p class="eyebrow">Mission</p>' + tick([
        'Foster dynamic collaboration between research and industry to bridge the gap from innovation to commercialization',
        'Support start-up ecosystems and accelerate the development of transformative technologies',
        'Advance Technology Readiness Levels (TRL) and Manufacturing Readiness Levels (MRL) to enable seamless innovation scaling',
        'Promote skill development and sustainability to empower societies and drive self-reliance',
        'Build global partnerships to position communities for sustainable economic growth and global competitiveness']), top=True), 'navy')

body += sec(head('Governance', 'Board of Directors', 'The Board provides strategic guidance, policy oversight and fiduciary accountability.') + '<div class="people">' +
            P('Chairperson', 'Prof. Kamal Kishore Pant', 'Director, IIT Roorkee') +
            P('Managing Director', 'Prof. Akshay Dvivedi', 'Professor and Head, Mechanical and Industrial Engineering, IIT Roorkee') +
            P('Director and Chief Executive Officer', 'Mr Ankit Trivedi', 'International Centre for Automotive Technology (ICAT)') +
            P('Director', 'Mr Saurabh Dalela', 'Director, ICAT') +
            P('Director', 'Mr Madhusudan Joshi', 'ICAT') +
            P('Director', 'Mr Gopal Kumar Rastogi', 'Finance Officer, IIT Roorkee') +
            P('Ex-officio', 'Prof. Praveen Kumar', 'Deputy Director, IIT Roorkee') +
            P('Ex-officio', 'Prof. Vivek Kumar Malik', 'Dean, Sponsored Research and Industrial Consultancy, IIT Roorkee') +
            '</div>', 'white', 'board')

def M(name, role, note, photo=None):
    ini = ''.join(w[0] for w in name.replace('Prof. ', '').split()[:2])
    pic = img(photo, name, 480, 480) if photo else '<div class="ph" aria-hidden="true">%s</div>' % ini
    return '<div class="member">%s<div class="in"><b>%s</b><i>%s</i><span>%s</span></div></div>' % (pic, name, role, note)

body += sec(head('Our team', 'The people who run AARTI', 'A small team, backed by the faculty, researchers and students of IIT Roorkee.') + '<div class="team">' +
            M('Prof. Akshay Dvivedi', 'Managing Director', 'Strategy, Partnerships and Research Direction', 'team-akshay-dvivedi.jpg') +
            M('Ankit Trivedi', 'Chief Executive Officer', 'Operations, Finance and Compliance', 'team-ankit-trivedi.jpg') +
            M('Shinjinee Mishra', 'Chief Operating Officer', 'Programmes, Partnerships, Cohorts, Women Empowerment and Rural Innovation', 'team-shinjinee-mishra.jpg') +
            M('Vishal Tiwari', 'Accountable Manager, RPTO', 'Remote Pilot Training at Greater Noida', 'team-vishal-tiwari.jpg') +
            M('Yeshika Sharma', 'Accounts and Compliance', 'Accounts, Payments and Statutory Returns', 'team-yeshika-sharma.jpg') +
            M('Navjot Singh', 'Programmes and Outreach', 'Events, Visits and Reporting', 'team-navjot-singh.jpg') +
            M('Aniket Motiwal', 'Web and Digital', 'Website and Digital Communication', 'team-aniket-motiwal.jpg') + '</div>', '', 'team')

body += sec('<div class="profile"><div>%s</div><div><p class="eyebrow">Managing Director</p><h2>Prof. Akshay Dvivedi</h2>'
            '<p>Prof. Dvivedi is Professor and Head of the Department of Mechanical and Industrial Engineering at IIT Roorkee, where he earlier served as Dean, Sponsored Research and Industrial Consultancy, and as Associate Dean, Corporate Interaction. He set up the Centre for Precision Manufacturing with the University of Akron, USA, and the iFactory at IIT Roorkee.</p>'
            '<p>His research is in advanced manufacturing processes and micro-machining, quality and supply-chain management, and product design, including healthcare and assistive devices. Several of his patented technologies have been transferred to industry.</p>%s</div></div>' % (
                img('team-akshay-dvivedi.jpg', 'Prof. Akshay Dvivedi', 480, 480),
                tick(['Grand Jury member, CII Awards for Excellence in Industrial R&amp;D 2026',
                      'Jury member, CII Awards for Excellence in Women in STEM 2026',
                      'Co-Chair, BRICS Business Council Working Group on Skills, Advanced Technology and Innovation',
                      'Member, CII National Startup Council and CII National Committee on Technology, Innovation and R&amp;D',
                      'Manufacturing and Industry 4.0 Lead, Bharat Innovates',
                      'Outstanding Teacher Award, IIT Roorkee (2016 and 2021)',
                      'More than 4,800 citations of his published research (Google Scholar)'])), '', 'md')
body += cta('Read our statutory information and policies', 'Disclosures', 'disclosures.html')
page('about.html', 'About', 'About AARTI Foundation: mandate, vision and mission, relationship with IIT Roorkee, ICAT and the Ministry of Heavy Industries, Board of Directors and leadership.', body,
     h1='An accelerator with an institute behind it and industry beside it', lead='AARTI Foundation is a Section 8 not-for-profit company established at IIT Roorkee, in collaboration with ICAT, under the aegis of the Ministry of Heavy Industries, Government of India.', eyebrow='About AARTI')

# ---------------------------------------------------------------- CPM
body = sec(split(
    head('The Centre', 'Industrial research, done with industry') +
    '<p>The Centre for Precision Manufacturing (CPM) at IIT Roorkee was established in collaboration with the University of Akron, USA, to carry out industrial research. Industry partners bring problem statements; IIT Roorkee faculty and researchers answer them; AARTI Foundation manages the partnership and the facility.</p>'
    '<p>iHub DivyaSampark, the Technology Innovation Hub at IIT Roorkee, is a founding member of the Centre. OMRON Automation joined as an industrial automation partner in September 2026.</p>'
    '<p>The Industrial Automation facilities of the Centre were inaugurated by the Hon\'ble Governor of Himachal Pradesh on 24 April 2026.</p>',
    slideshow([('cpm/cobot-cell.jpg', 'Cobot training cell with automatic tool changer'),
               ('cpm/lean-kit-1.jpg', 'Lean automation training kit 1 with servo drives and linear axis'),
               ('cpm/lean-kit-2.jpg', 'Lean automation training kit 2 with motors, drive and temperature control'),
               ('cpm/io-link-kit.jpg', 'IO-Link automation training kit'),
               ('cpm/process-kit.jpg', 'Process automation training kit with tanks and flow control valves'),
               ('cpm/vision-kit.jpg', 'Vision automation training kit with two cameras over a conveyor'),
               ('cpm/complex-motion-kit.jpg', 'Complex motion training kit with a three-axis gantry'),
               ('cpm/cnc-mill.jpg', 'Desktop CNC milling machine')], 'Industrial automation laboratory of the Centre for Precision Manufacturing')), 'white')
body += sec(head('Facilities', 'What is on the floor') + grid([
    card('Industrial automation laboratory', 'Training and development kits for lean, complex, process, safety and vision automation, IO-Link, motion control, programmable controllers and human-machine interfaces.', 'cpm-kits.jpg', 'Lean automation training kit at the Centre'),
    card('Collaborative robot cell', 'A cobot cell for assembly, handling and inspection trials, used for both research and training.', 'cpm-cobot.jpg', 'Collaborative robot inside the cobot training cell'),
    card('Smart manufacturing', 'Three-axis CNC milling, a seven-axis portable coordinate measuring machine, and 3D printing for rapid prototyping.', 'cpm-automation.jpg', 'Desktop CNC milling machine'),
    card('Process and safety automation', 'Rigs for flow, level and pressure control and for machine-safety design, used in courses for working engineers.', 'cpm-process.jpg', 'Process automation training kit'),
    card('Vision and inspection', 'Machine-vision stations for in-line inspection and traceability.', 'cpm-vision.jpg', 'Vision automation training kit'),
    card('iFactory model line', 'A complete Industry 4.0 assembly line from planning to quality check, part of the national C4i4 network.', 'ifactory-line.jpg', 'The iFactory line, from the production area to the quality check station', 'ifactory.html', 'About the iFactory')]))
body += sec(split(
    head('For industry', 'Four ways to use the Centre') + tick([
        '<b>Send us a problem.</b> Problem statements go to IIT Roorkee faculty as a Request for Proposals; the best concept notes become sponsored projects.',
        '<b>Become a member.</b> Members shape the research agenda and get priority access to facilities and students.',
        '<b>Train your team.</b> Courses in industrial automation and smart manufacturing, designed around your plant.',
        '<b>Try before you invest.</b> Run trials on our automation, vision and robot cells before buying equipment.']) +
    '<div class="btns"><a class="btn gold" href="contact.html">Discuss a problem statement</a><a class="btn alt" style="color:#fff;border-color:#fff" href="#book">Book a visit or training</a></div>',
    '<h3>Research in progress and completed</h3>' + tick([
        'Hydrogen reduction of mill scale: making green iron from steel-plant waste (with Hella India Lighting)',
        'A microcontroller-governed LED driver with a global shutdown feature for automobiles; patent application filed (with Hella India Lighting)',
        'An IoT-enabled smoke and carbon monoxide detector (with Notofire)']) +
    '<p class="small">Research is carried out by IIT Roorkee faculty under the Institute\'s sponsored-research rules. Intellectual property is managed under the IIT Roorkee IPR policy.</p>', top=True), 'navy')
body += sec(split(fig('cpm-visit.jpg', 'Visiting faculty at a lean automation training kit', 'Visiting faculty at the lean automation kit, August 2026.'),
                  head('For students and faculty', 'A laboratory that teaches') +
                  '<p>Students and staff of the electronics, electrical, mechanical and design departments of IIT Roorkee train at the Centre, along with scientists from DRDO and engineers from industry. Courses at the Institute use the iFactory for experiential learning in product design and design for assembly.</p>'
                  '<p>Universities and colleges are welcome to arrange a one-day visit for their faculty and students.</p><div class="btns"><a class="btn" href="#book">Book a visit or a training batch</a><a class="btn alt" href="opportunities.html#students">Opportunities for students</a></div>'))
body += booking('CPM')
body += cta('Bring your manufacturing problem to the Centre for Precision Manufacturing')
page('cpm.html', 'Centre for Precision Manufacturing', 'Centre for Precision Manufacturing (CPM) at IIT Roorkee, set up with the University of Akron: industrial automation, smart manufacturing, sponsored research and training for industry.', body,
     h1='Centre for Precision Manufacturing', lead='A shared facility where industry problems meet IIT Roorkee research: industrial automation, smart manufacturing and precision measurement.', eyebrow='Centres')

# ---------------------------------------------------------------- IFACTORY
# Monthly reports: one tab for each month, with figures, key achievements and a card for every session and visit.
from ifactory_data import MONTHS as IF_MONTHS
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
SECT = {'Academia': 'acad', 'Industry': '', 'Government': 'open', 'Defence': 'soon'}
STATS = [('trainings', 'Training sessions'), ('visitors', 'Visitors'), ('industries', 'Industry visits'),
         ('institutes', 'Educational institutes'), ('assessments', 'Maturity assessments')]


def _day(d):
    y, m, dd = d.split('-')
    return '%d %s %s' % (int(dd), MON[int(m) - 1], y)


def acard(x, training):
    n = x.get('participants')
    count = ('%d participant%s' if training else '%d visitor%s') % (n, '' if n == 1 else 's') if n else ''
    alt = '%s at the iFactory, %s' % (x['org'], _day(x['date']))
    if x['photos']:
        pic = img('ifactory/' + x['photos'][0], alt, 880, 550)
        if len(x['photos']) > 1:
            pic += '<div class="athumbs">%s</div>' % ''.join(
                '<button type="button"%s aria-label="Show photograph %d of %d: %s">%s</button>' % (
                    ' class="on"' if i == 0 else '', i + 1, len(x['photos']), e(x['org']), img('ifactory/' + f, '', 88, 55))
                for i, f in enumerate(x['photos']))
    else:
        pic = '<div class="anone" aria-hidden="true">%s</div>' % ''.join(w[0] for w in x['org'].replace(',', ' ').split()[:2]).upper()
    more = '<a class="more" href="%s" rel="noopener">All photographs</a>' % x['drive'] if x.get('drive') else ''
    return ('<article class="acard"><div class="aimg">%s</div><div class="in"><span class="tag %s">%s</span><h4>%s</h4>'
            '<p class="ameta">%s%s</p><p class="apeople">%s</p>%s</div></article>') % (
        pic, SECT.get(x['sector'], ''), x['sector'], e(x['org']), _day(x['date']), (' &middot; ' + count) if count else '',
        '; '.join(e(q) for q in x['people']), more)


def month_panel(m, first):
    h = '<div class="mpanel" role="tabpanel" id="mp-%s" aria-labelledby="mt-%s"><h3>%s</h3>' % (m['id'], m['id'], m['label'])
    h += '<dl class="mstats">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%d</dd></div>' % (lab, m['summary'][k]) for k, lab in STATS)
    h += '<div class="mach"><p class="eyebrow">Key achievements</p><ol>%s</ol></div>' % ''.join('<li>%s</li>' % e(a) for a in m['achievements'])
    if m['trainings']:
        h += '<h4 class="mh">Training sessions</h4><div class="agrid">%s</div>' % ''.join(acard(x, True) for x in m['trainings'])
    if m['visits']:
        h += '<h4 class="mh">Visits</h4><div class="agrid">%s</div>' % ''.join(acard(x, False) for x in m['visits'])
    return h + '</div>'


tabs = ''.join('<a role="tab" id="mt-%s" href="#mp-%s" aria-controls="mp-%s" aria-selected="%s">%s%s</a>' % (
    m['id'], m['id'], m['id'], 'true' if i == 0 else 'false', m['short'], ' <span>Latest</span>' if i == 0 else '') for i, m in enumerate(IF_MONTHS))
IF_ACT = sec(head('Monthly reports', 'What happened at the iFactory', 'Select a month to see every training session and visit, with names, dates and photographs.') +
            '<div class="months"><div class="mtabs" role="tablist" aria-label="Month">%s</div>%s</div>' % (
                tabs, ''.join(month_panel(m, i == 0) for i, m in enumerate(IF_MONTHS))), '', 'activities')

def collage():
    return slideshow([('ifactory/tata-cobot-line.jpg', 'Tata Steel team at the collaborative robot on the iFactory line'),
             ('ifactory/tata-dashboard.jpg', 'Live production dashboards explained to the Tata Steel team'),
             ('ifactory/tata-line-talk.jpg', 'Assembly station of the iFactory line with its parts bins'),
             ('ifactory/tata-line-view.jpg', 'The iFactory production line, from production area to quality check'),
             ('ifactory/tata-amr.jpg', 'Demonstration of the autonomous mobile robot at the iFactory'),
             ('ifactory/tata-group.jpg', 'Tata Steel team with the AARTI team at the iFactory'),
             ('ifactory-students.jpg', 'Students working on the assembly line of the iFactory'),
             ('ifactory/oct-beg-training-1.jpg', 'Army engineers training at the iFactory quality station')], 'Photographs of the iFactory')

body = sec(split(
    head('The iFactory', 'Learn Industry 4.0 on a factory that runs') +
    '<p>The iFactory at IIT Roorkee is one of ten Industry 4.0 experience centres in the iFactory Network of the Centre for Industry 4.0 (C4i4) Lab, Pune. The network is an initiative of the Ministry of Heavy Industries, Government of India, under SAMARTH Udyog Bharat 4.0, and its purpose is to speed up the adoption of Industry 4.0 by Indian manufacturers.</p>'
    '<p>Our centre was set up with the Samarth Udyog Technology Forum (C4i4) and grant support from the Ministry of Heavy Industries. It is a complete model line: orders are planned, parts are picked, a product is assembled, tested and shipped, and every step is connected and measured.</p>' +
    chips(['Kashmir', 'Ludhiana', '<b>Roorkee</b>', 'Delhi', 'Ahmedabad', 'Indore', 'Jamshedpur', 'Pune', 'Visakhapatnam', 'Tiruchirappalli']) +
    '<div class="btns"><a class="btn" href="#activities">See monthly activity reports</a></div>',
    collage()), 'white')
body += IF_ACT
body += sec(head('What you will see', 'Four stations, one connected line') + grid([
    flat('Production planning', 'Orders, schedules and material requirements flow digitally to the line.'),
    flat('Production management', 'Operators assemble with digital work instructions; every cycle is recorded.'),
    flat('Quality check', 'In-line testing with a collaborative robot and vision, with full traceability.'),
    flat('Logistics and supply chain', 'Material movement, kitting and dispatch tracked in real time.')], 4))
body += sec(head('Training', 'Programmes at the iFactory', 'Each programme combines a classroom session with hands-on work on the line.') + grid([
    card('Industry 4.0 hands-on training', 'A three-hour introduction for batches of 15 to 18. Understand what digital solutions change on a shop floor, and what they cost and return.', tag='3 hours'),
    card('Industrial training modules', 'Two-hour, four-hour and sixteen-hour modules on the nine pillars of Industry 4.0 for supervisors, engineers and managers.', tag='2 to 16 hours'),
    card('Trainer development programmes', 'For faculty of engineering colleges, polytechnics and ITIs who will teach smart manufacturing in their own institutions.', tag='Train the trainer'),
    card('Experiential learning for courses', 'University courses can use the line for design-for-assembly, lean and quality exercises.', tag='For colleges'),
    card('Technology demonstration visits', 'A guided half-day for leadership teams deciding where to start their digital journey.', tag='For industry'),
    card('Customised programmes', 'Multi-day programmes in industrial automation and smart manufacturing built around your plant and products.', tag='On request')]), 'white')
body += sec(split(fig('ifactory-army.jpg', 'A team from the Indian Army visiting the iFactory', 'A team from the Bengal Engineer Group, Roorkee, at the iFactory, October 2026.'),
                  head('Visitors in 2026', 'Who has come to see it') +
                  '<p>Since it opened, the iFactory has received teams from manufacturing companies, the armed forces, universities and schools, including:</p>' +
                  chips(['Tata Steel', 'Tata Motors', 'Hero MotoCorp', 'OMRON Automation', 'IIT Guwahati', 'MNIT Jaipur', 'Bengal Engineer Group, Roorkee', 'Army Skilling Centre of Excellence, Raiwala', 'Haridwar University', 'Central Silk Board', 'Atal Tinkering Lab teachers']) +
                  '<div class="btns"><a class="btn" href="#book">Book a visit or a training batch</a></div>'))
body += booking('iFactory')
body += sec(split('<h2>Find us</h2><p>iFactory, 6th Floor, New Chemistry Building<br>Indian Institute of Technology Roorkee<br>Roorkee, Uttarakhand 247667</p><p><a href="mailto:ifactory.iit_roorkee@c4i4.org">ifactory.iit_roorkee@c4i4.org</a><br><a href="https://www.ifactory.c4i4.org" rel="noopener">www.ifactory.c4i4.org</a></p>',
                  credit('The iFactory Network is an initiative of the Ministry of Heavy Industries, Government of India, led by C4i4 Lab, Pune. The iFactory at IIT Roorkee is hosted by the Institute and operated by AARTI Foundation.')), 'white tight')
page('ifactory.html', 'iFactory: Industry 4.0 experience centre', 'The iFactory at IIT Roorkee is one of ten Industry 4.0 experience centres in the C4i4 iFactory Network of the Ministry of Heavy Industries: hands-on smart manufacturing training and visits.', body,
     h1='iFactory: the Industry 4.0 experience centre', lead='One of ten centres in India\'s C4i4 iFactory Network. Come and see a connected factory working, then learn to build one.', eyebrow='Centres')
