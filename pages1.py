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
def conference_highlights():
    # Captions describe the session. Roles are those held during the conference.
    slides = [
        ('1918', 'Shri Kavinder Gupta', 'Governor of Himachal Pradesh',
         'Inauguration of the industrial automation facilities at the Centre for Precision Manufacturing.', 'Guests cutting the ribbon at the new facility'),
        ('3528', 'Shri J. P. Nadda', 'Union Minister of Health and Family Welfare',
         'Virtual address to the Vision 2047 conference at IIT Roorkee.', 'Conference screen showing the virtual address from the Ministry of Health and Family Welfare'),
        ('3337', 'Dr. Jitendra Singh', 'Union Minister of State (Independent Charge) for Science and Technology',
         'Virtual address to researchers, industry leaders and students.', 'Virtual speaker projected on the auditorium screen'),
        ('0656', 'Dr. Dhan Singh Rawat', 'Minister of Higher Education, Uttarakhand',
         'Address on the closing day of the Vision 2047 conference.', 'Dr. Dhan Singh Rawat smiling at the lectern during his address'),
        ('0694', 'Prof. K. K. Pant', 'Director, IIT Roorkee',
         'Guest felicitation at the inaugural session of Vision 2047.', 'Prof. Pant at the centre of a plaque presentation on stage'),
    ]
    panel = [
        ('0750', 'Industry and academia', 'Panel discussion',
         'Industry leaders and educators discuss how to prepare students for work.', 'Three panellists seated on the conference stage'),
        ('0730', 'Hands-on learning', 'Industry and education',
         'The session explores how practical training can complement classroom learning.', 'A panellist speaking at the flower-lined lectern'),
        ('0772', 'Honouring the speakers', 'Guest felicitation',
         'Conference organisers present a commemorative plaque at IIT Roorkee.', 'A guest receiving a plaque on stage'),
    ]
    slides.extend(panel)
    closing_day = {'0656'} | {slide[0] for slide in panel}
    tttms = [
        ('01', 'Emerging thermal technologies', '9th SAENIS TTTMS Conference',
         'Engineers and researchers met for three days at IIT Roorkee.', 'Conference guests on stage at the opening ceremony'),
        ('02', 'Welcoming the guests', 'Inaugural ceremony',
         'Organisers welcomed speakers from industry, academia and national organisations.', 'A guest receiving a commemorative plaque'),
        ('03', 'Prof. K. K. Pant', 'Director, IIT Roorkee',
         'The inaugural address explored the conference theme of emerging thermal technologies.', 'Speaker at the lectern during the opening session'),
        ('04', 'Industry and academia', 'Inaugural session',
         'The opening session brought together representatives from industry and academia.', 'Conference speakers seated on the dais'),
        ('05', 'Technology on display', 'Engineering demonstration',
         'Delegates examined the equipment and discussed its operation with exhibitors.', 'Visitors examining an engineering exhibit'),
        ('06', 'Conversations on campus', 'Delegate interaction',
         'Conference participants exchanged ideas between technical sessions.', 'Delegates in conversation outdoors at IIT Roorkee'),
        ('08', 'The TTTMS community', 'Conference gathering',
         'Researchers, engineers and students gathered at the MIED auditorium.', 'Conference participants posing for a group photograph'),
        ('07', 'Closing ceremony', 'Award presentation',
         'The three-day conference concluded with presentations and closing remarks.', 'A plaque presented on stage at the closing ceremony'),
    ]
    frames = []
    highlights = [('TTTMS 2026', 'tttms2026', slide) for slide in tttms]
    highlights.extend(('Vision 2047', 'vision2047', slide) for slide in slides)
    for i, (event, folder, (photo, title, role, caption, alt)) in enumerate(highlights):
        if folder == 'tttms2026':
            date = '<time datetime="2026-12-03">3</time>–<time datetime="2026-12-05">5 December 2026</time>'
        else:
            day = '26' if photo in closing_day else '24'
            date = f'<time datetime="2026-04-{day}">{day} April 2026</time>'
        frames.append(f"""
        <div class="vision-slide" role="group" aria-label="{i+1} of {len(highlights)}"{' hidden' if i else ''}>
          {img(folder+'/'+photo+'.webp', alt, 1800, 1200, lazy=i>0)}
          <div class="vision-copy">
            <div class="vision-label">{event} <span>IIT Roorkee</span></div>
            <h2>{e(title)}</h2>
            <strong>{e(role)}</strong>
            <p>{e(caption)}</p>
            {date}
          </div>
        </div>""")
    return f"""
    <section class="vision" aria-label="IIT Roorkee conference highlights" aria-roledescription="carousel">
      <div class="vision-frames">{''.join(frames)}</div>
      <div class="vision-nav" hidden>
        <button aria-label="Previous slide">←</button>
        <span>01</span><progress value="1" max="{len(highlights)}"></progress>{len(highlights):02}
        <button aria-label="Next slide">→</button>
        <button aria-label="Pause slideshow">Ⅱ</button>
      </div>
    </section>"""


body = conference_highlights() + '''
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
<div><b>1</b><span>RuTAGe Smart Village Centre (RSVC) in Khunt, Almora</span></div>
</div></div>
</section>
''' % img('hero-tata.jpg', 'Tata Steel team watching a demonstration of the collaborative robot on the iFactory line', 1137, 853, lazy=False)

body += sec(split(
    head('Who we are', 'A not-for-profit company built to connect IIT Roorkee\'s research with Indian industry') +
    '<p>AARTI (Automotive and Allied Research and Technology Innovations) Foundation is a company registered under Section 8 of the Companies Act, 2013. It was established at IIT Roorkee in collaboration with the International Centre for Automotive Technology (ICAT), under the aegis of the Ministry of Heavy Industries, Government of India, and is governed by its own Board of Directors.</p>'
    '<p>Our work is to move good ideas across the gap between a laboratory result and a product that a factory can make: from technology readiness to manufacturing readiness.</p>'
    '<div class="btns"><a class="btn alt" href="about.html">About AARTI</a></div>',
    tick(['<b>Accelerate start-ups</b> with mentoring, facilities and industry access',
          '<b>Solve industry problems</b> through sponsored research per IIT Roorkee rules with experts across national and 2 International platforms',
          '<b>Run shared facilities</b> for precision manufacturing, Industry 4.0, electric vehicles and drones',
          '<b>Train people</b>: working engineers, entrepreneurs and youth',
          '<b>Take technology to villages</b> through women-led Smart Village Centres and self-help groups (SHGs)',
          '<b>Bring partners together</b> through cohorts, conferences and international collaboration'])), 'white')

body += sec(head('Start here', 'Three doors into AARTI', 'Tell us who you are and we will show you what is open to you today.') + grid([
    '<a class="door" href="opportunities.html#students"><span class="n">01</span><h3>Young and budding engineers</h3><ul><li>Hands-on Industry 4.0 and automation training</li><li>Projects on real industry problems</li><li>Internships, drone and EV courses</li></ul><b class="go">Opportunities for Young Engineers&nbsp;&rarr;</b></a>',
    '<a class="door" href="opportunities.html#startups"><span class="n">02</span><h3>Start-ups and innovators</h3><ul><li>Prototype and test in our facilities</li><li>Business Accelerator cohorts</li><li>Mentors from IIT Roorkee, ICAT and industry</li></ul><b class="go">Opportunities for start-ups&nbsp;&rarr;</b></a>',
    '<a class="door" href="opportunities.html#industry"><span class="n">03</span><h3>Industry and CSR partners</h3><ul><li>Connecting industry with academia through R&amp;D and problem statements</li><li>Workforce training in smart manufacturing</li><li>CSR programmes with measurable outcomes</li></ul><b class="go">Opportunities for industry&nbsp;&rarr;</b></a>']))

body += sec(head('Centres and facilities', 'Places where things actually get built', 'Three working facilities, open to industry, start-ups and students.') + grid([
    card('Centre for Precision Manufacturing', 'Industrial research with industry, set up at IIT Roorkee in collaboration with the University of Akron, USA. Industrial automation, smart manufacturing and metrology under one roof.', 'cpm-cell.jpg', 'Robotic cell with automatic tool changer at the Centre for Precision Manufacturing', 'cpm.html', 'Visit CPM'),
    card('iFactory: Industry 4.0 experience centre', 'A working model factory in the C4i4 iFactory Network, an initiative of the Ministry of Heavy Industries. See, try and learn digital manufacturing on a live assembly line.', 'ifactory-students.jpg', 'Students working on the assembly line of the iFactory', 'ifactory.html', 'Visit the iFactory'),
    card('Drone Remote Pilot Training Organisation', 'Authorised by the Directorate General of Civil Aviation (DGCA) to train and certify remote pilots, with its base at the IIT Roorkee Greater Noida Extension Centre.', 'rpto-drone.png', 'Quadcopter drone with illuminated arms', 'rpto.html', 'About the RPTO')]), 'white')

body += sec(split(
    '<p class="eyebrow">Recognition</p><h2>Recognised by Indian industry, two years in a row</h2>' +
    award('2026', 'Grand Jury Winner, Section 8 Accelerator category', 'CII Industry Academia Partnership Awards 2026, received on 27 November 2026.') +
    award('2025', 'Special Recognition, Young Organisation category', 'CII Awards for Excellence in Women in STEM 2025, New Delhi.') +
    award('2024', 'First prize for the RuTAGe Smart Village Centre model', 'Social Stock Exchange event of the National Stock Exchange, Varanasi.') +
    '<div class="btns"><a class="btn gold" href="awards.html">All awards and news</a></div>',
    '<blockquote>When industry and academia work as true partners, ideas become technologies, technologies become enterprises, and enterprises create national value.<footer>Prof. K. K. Pant, Director, IIT Roorkee and Chairperson, AARTI Foundation</footer></blockquote>'), 'navy')

body += sec(head('Programmes', 'Skills, enterprise and inclusion', 'Explore <a href="events.html">photos from our programmes, conferences and workshops</a>.') + grid([
    card('Business Accelerator and Leadership Programme', 'Residential cohorts for MSME owners, plant heads and founders. Four cohorts completed, the fourth with ICAT.', 'bac-room.jpg', 'Participants in a Business Accelerator cohort session', 'programmes.html#bac', 'About the cohorts'),
    card('Women in STEM', 'Hands-on training for young women in automation and manufacturing, and women-led rural enterprises. Recognised by CII in 2025.', 'isvc-women.jpg', 'Women members of a Smart Village Centre in Uttarakhand', 'programmes.html#women', 'Our work with women'),
    card('Smart Village Centres', 'Appropriate technology and enterprise for hill villages of Uttarakhand, with SETU Aayog and CSR partners.', 'isvc-audience.jpg', 'Community gathering at the launch of an Integrated Smart Village Centre', 'rural.html', 'Rural innovation')]))

body += sec(split(
    '<p class="eyebrow">For CSR teams</p><h2>Put your CSR where skills and enterprises are built</h2>'
    '<p>AARTI Foundation is registered to undertake CSR (Form CSR-1 No. CSR00079260). Programmes are delivered in the laboratories of IIT Roorkee, and every grant has its own project code, utilisation certificate and completion report.</p>'
    '<div class="btns"><a class="btn gold" href="csr.html">CSR programmes you can fund</a><a class="btn alt" style="color:#fff;border-color:#fff" href="csr.html#proposal">Request a proposal</a></div>',
    tick(['Women in STEM skilling on industrial equipment', 'Drone pilot certification for rural youth and women\'s groups', 'Integrated Smart Village Centres in hill districts', 'EV and green skills for ITI and polytechnic students', 'Research for public good with IIT Roorkee faculty', 'Hands-on training at CPM in PLC programming, HMI design, cobots, machine vision, sensors, industrial networking and process control (flow, level and pressure)', 'Production planning and digital assembly at iFactory', 'Quality checks using cobots and machine vision at iFactory'])), 'navy')
body += sec(head('Our ecosystem', 'The institutions we work with') + chips(['IIT Roorkee', 'ICAT', 'C4i4 Lab, Pune', 'iHub DivyaSampark', 'OMRON Automation', 'Hella India Lighting', 'Notofire', 'Rallis India', 'ICICI Foundation', 'SETU Aayog, Uttarakhand', 'CEC, IITR', 'NEHIR Himalayan Sansthan']) +
            '<p class="small" style="margin-top:16px">Names are listed with reference to signed agreements or completed programmes. <a href="partner.html">How to partner with AARTI</a></p>', 'white tight')
body += cta('Have a manufacturing problem, a prototype or a training need?')
page('index.html', 'AARTI Foundation | Industry Accelerator, IIT Roorkee', 'AARTI Foundation is the industry accelerator at IIT Roorkee: start-up acceleration, precision manufacturing, Industry 4.0 iFactory, DGCA drone pilot training and skilling.', body)

# ---------------------------------------------------------------- ABOUT
def M(name, role, note, photo=None):
    ini = ''.join(w[0] for w in name.replace('Prof. ', '').replace('Mr ', '').split()[:2])
    pic = img(photo, name, 480, 480) if photo else '<div class="ph" aria-hidden="true">%s</div>' % ini
    return '<div class="member">%s<div class="in"><b>%s</b><i>%s</i><span>%s</span></div></div>' % (pic, name, role, note)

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

body += sec(head('Governance', 'Board of Directors', 'The Board provides strategic guidance, policy oversight and fiduciary accountability.') + '<div class="team">' +
            M('Prof. Kamal Kishore Pant', 'Chairperson', 'Director, IIT Roorkee', 'kamal-kishore-pant-white.png') +
            M('Prof. Akshay Dvivedi', 'Managing Director', 'Professor and Head, Mechanical and Industrial Engineering, IIT Roorkee', 'akshay-dvivedi-white.png') +
            M('Mr Ankit Trivedi', 'Director and Chief Executive Officer', 'International Centre for Automotive Technology (ICAT)', 'ankit-trivedi-white.png') +
            M('Mr Saurabh Dalela', 'Director', 'Director, ICAT', 'saurabh-dalela-white.png') +
            M('Mr Madhusudan Joshi', 'Director', 'ICAT', 'madhusudan-joshi-white.png') +
            M('Mr Gopal Kumar Rastogi', 'Director', 'Finance Officer, IIT Roorkee', 'gopal-kumar-rastogi.png') +
            M('Prof. Praveen Kumar', 'Director', 'Deputy Director, IIT Roorkee', 'praveen-kumar-white.png') +
            M('Prof. Vivek Kumar Malik', 'Director', 'Dean, Sponsored Research and Industrial Consultancy, IIT Roorkee', 'vivek-kumar-malik-white.png') +
            '</div>', 'white', 'board')



body += sec(head('Our team', 'The people who run AARTI', 'A small team, backed by the faculty, researchers and students of IIT Roorkee.') + '<div class="team">' +
            M('Prof. Akshay Dvivedi', 'Managing Director', 'Strategy, Partnerships and Research Direction', 'akshay-dvivedi-white.png') +
            M('Ankit Trivedi', 'Chief Executive Officer', 'Operations, Finance and Compliance', 'ankit-trivedi-white.png') +
            M('Shinjinee Mishra', 'Chief Operating Officer', 'Programmes, Partnerships, Cohorts, Women Empowerment and Rural Innovation', 'team-shinjinee-mishra.png') +
            M('Vishal Tiwari', 'Accountable Manager, RPTO', 'Remote Pilot Training at Greater Noida', 'team-vishal-tiwari.jpg') +
            M('Navjot Singh', 'Programmes and Outreach', 'Events, Visits and Reporting', 'team-navjot-singh.jpg') +
            M('Aniket Motiwal', 'Web and Digital', 'Website and Digital Communication', 'team-aniket-motiwal.png') +
            M('Yeshika Sharma', 'Accounts and Compliance', 'Accounts, Payments and Statutory Returns', 'team-yeshika-sharma.jpg') + '</div>', '', 'team')

body += cta('Read our statutory information and policies', 'Disclosures', 'disclosures.html')
page('about.html', 'About', 'About AARTI Foundation: mandate, vision and mission, relationship with IIT Roorkee, ICAT and the Ministry of Heavy Industries, Board of Directors and leadership.', body,
     h1='An accelerator with an institute behind it and industry beside it', lead='AARTI Foundation is a Section 8 not-for-profit company established at IIT Roorkee, in collaboration with ICAT, under the aegis of the Ministry of Heavy Industries, Government of India.', eyebrow='About AARTI')

# ---------------------------------------------------------------- CPM
body = sec(split(
    head('The Centre', 'Industrial research, done with industry') +
    '<p>The Centre for Precision Manufacturing (CPM) at IIT Roorkee was established in collaboration with the University of Akron, USA, to carry out industrial research. Industry partners bring problem statements; IIT Roorkee faculty and researchers answer them; AARTI Foundation manages the partnership and the facility.</p>'
    '<p>iHub DivyaSampark (the Technology Innovation Hub at IIT Roorkee) and Glovcon are founding members of the Centre. OMRON Automation joined as an industrial automation partner in September 2026.</p>'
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
        '<b>Send us a Problem.</b> We share problem statements with national and international experts through a Request for Proposals. The best concept notes become sponsored projects.',
        '<b>Become a member.</b> Members shape the research agenda and get priority access to facilities and students.',
        '<b>Train your team.</b> Courses in industrial automation and smart manufacturing, designed around your plant.',
        '<b>Try before you invest.</b> Run trials on our automation, vision and robot cells before buying equipment.']) +
    '<div class="btns"><a class="btn gold" href="contact.html">Discuss a problem statement</a><a class="btn alt" style="color:#fff;border-color:#fff" href="ifactory.html?facility=CPM#book">Book a visit or training</a></div>',
    '<h3>Research in progress and completed</h3>' + tick([
        'Hydrogen reduction of mill scale: making green iron from steel-plant waste (with Hella India Lighting)',
        'A microcontroller-governed LED driver with a global shutdown feature for automobiles; patent application filed (with Hella India Lighting)',
        'An IoT-enabled smoke and carbon monoxide detector (with Notofire)']) +
    '<h3 id="experts" style="margin-top:28px;scroll-margin-top:100px">Experts and collaborators</h3>'
    '<p>Prof. Akshay Dvivedi, AARTI’s Managing Director, and Prof. Kamal Kishore Pant, Director of IIT Roorkee, work together on AARTI’s Centre of Excellence and Industry Accelerator projects.</p>'
    '<p>IIT Roorkee collaborates with the University of Akron, USA, on the Centre for Precision Manufacturing. The Ministry of Heavy Industries, the International Centre for Automotive Technology (ICAT) and Sushma Industries support AARTI’s Centre of Excellence.</p>', top=True), 'navy')
body += sec(split(fig('cpm-visit.jpg', 'Visiting faculty at a lean automation training kit', 'Lean automation scaling, August 2026.'),
                  head('For students and faculty', 'A laboratory that teaches') +
                  '<p>Students and staff of the electronics, electrical, mechanical and design departments of IIT Roorkee train at the Centre, along with scientists from DRDO and engineers from industry. Courses at the Institute use the iFactory for experiential learning in product design and design for assembly.</p>'
                  '<p>Universities and colleges are welcome to arrange visits for their faculty and students.</p><div class="btns"><a class="btn" href="ifactory.html?facility=CPM#book">Book a visit or a training batch</a><a class="btn alt" href="opportunities.html#students">Opportunities for students</a></div>'))
body += cta('Bring your manufacturing problem to the Centre for Precision Manufacturing')
page('cpm.html', 'Centre for Precision Manufacturing', 'Centre for Precision Manufacturing (CPM) at IIT Roorkee, set up with the University of Akron: industrial automation, smart manufacturing, sponsored research and training for industry.', body,
     h1='Centre for Precision Manufacturing', lead='A shared facility where industry problems meet IIT Roorkee research: industrial automation, smart manufacturing and precision measurement.', eyebrow='Centres')

# ---------------------------------------------------------------- IFACTORY
# Monthly reports: one tab for each month, with figures, key achievements and a card for every session and visit.
from ifactory_data import MONTHS as IF_MONTHS
MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
SECT = {'Academia': 'acad', 'Industry': '', 'Government': 'open', 'Defence': 'soon'}
STATS = [('trainings', 'Training sessions'), ('visitors', 'Total attendance'), ('industries', 'Industry visits'),
         ('institutes', 'Educational institutes'), ('assessments', 'Maturity assessments')]


def _day(d):
    y, m, dd = d.split('-')
    return '%d %s %s' % (int(dd), MON[int(m) - 1], y)


def acard(x, training):
    n = x.get('participants')
    count = ('%d participant%s' if training else '%d visitor%s') % (n, '' if n == 1 else 's') if n else ''
    alt = '%s at the iFactory, %s' % (x['org'], _day(x['date']))
    if x.get('representative'):
        alt = 'IIT Roorkee students at the iFactory training line (representative photo)'
    if x['photos']:
        pic = img('ifactory/' + x['photos'][0], alt, 880, 550)
        if len(x['photos']) > 1:
            pic += '<div class="athumbs">%s</div>' % ''.join(
                '<button type="button"%s aria-label="Show photograph %d of %d: %s">%s</button>' % (
                    ' class="on"' if i == 0 else '', i + 1, len(x['photos']), e(x['org']), img('ifactory/' + f, '', 88, 55))
                for i, f in enumerate(x['photos']))
    elif x.get('logo'):
        pic = '<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:white">' + img('ifactory/' + x['logo'], x['org'] + ' logo', 200, 200).replace('<img ', '<img style="max-height:100%;object-fit:contain" ') + '</div>'
    else:
        pic = '<div class="anone" aria-hidden="true">%s</div>' % ''.join(w[0] for w in x['org'].replace(',', ' ').split()[:2]).upper()
    more = '<a class="more" href="%s" rel="noopener">All photographs</a>' % x['drive'] if x.get('drive') else ''
    if x.get('representative'):
        pic += '<span style="position:absolute;bottom:10px;left:10px;background:var(--navy);color:white;padding:4px 9px;border-radius:5px;font-size:.78rem">Representative photo</span>'
        more = more.replace('All photographs', 'Student training gallery')
    return ('<article class="acard"><div class="aimg">%s</div><div class="in"><span class="tag %s">%s</span><h4>%s</h4>'
            '<p class="ameta">%s%s</p><p class="apeople">%s</p>%s</div></article>') % (
        pic, SECT.get(x['sector'], ''), x['sector'], e(x['org']), _day(x['date']), (' &middot; ' + count) if count else '',
        '; '.join(e(q) for q in x['people']), more)


def month_tab(m, selected):
    trained, visitors, _, _ = attendance(m)
    return (f'<a role="tab" id="mt-{m["id"]}" href="#mp-{m["id"]}" aria-controls="mp-{m["id"]}" '
            f'aria-selected="{str(selected).lower()}"><strong>{e(m["label"])}</strong>'
            f'<small>{trained} trained</small><small>{visitors} visitors</small></a>')


def month_panel(m):
    trained, visitors, sessions, visits = attendance(m)
    h = f'<div class="mpanel" role="tabpanel" tabindex="0" id="mp-{m["id"]}" aria-labelledby="mt-{m["id"]}">'
    h += f'<h3>{e(m["label"])}</h3>'
    for key, title, n, label in [('trainings', 'Training sessions', trained, 'participants'),
                                 ('visits', 'Visits', visitors, 'visitors')]:
        records = sorted(m[key], key=lambda x: x['date'])
        h += f'<div class="report-group"><h4>{title} <span>{len(records)}</span><small>{n} {label}</small></h4>'
        if records:
            h += f'<div class="agrid posts-{min(len(records), 3)}">'
            h += ''.join(acard(x, key == 'trainings') for x in records) + '</div>'
        else:
            h += f'<p>No {title.lower()} recorded this month.</p>'
        h += '</div>'
    h += '<dl class="mstats">%s</dl>' % ''.join('<div><dt>%s</dt><dd>%d</dd></div>' % (lab, m['summary'][k]) for k, lab in STATS)
    return h + '</div>'


def attendance(m):
    trained = sum(x['participants'] for x in m['trainings'])
    visitors = sum(x['participants'] for x in m['visits'])
    if trained + visitors != m['summary']['visitors'] or len(m['trainings']) != m['summary']['trainings']:
        raise ValueError('Check attendance totals for ' + m['label'])
    return trained, visitors, len(m['trainings']), len(m['visits'])


counts = [attendance(m) for m in IF_MONTHS]
totals = [sum(values) for values in zip(*counts)]
metrics = ['Participants trained', 'Visitors', 'Training sessions', 'Visits', 'Total attendance']
attendance_html = '<dl class="mstats attendance">' + ''.join(
    '<div><dt>%s</dt><dd>%d</dd></div>' % (name, value)
    for name, value in zip(metrics, totals + [sum(totals[:2])])) + '</dl>'
period = sorted(IF_MONTHS, key=lambda m: m['id'])
attendance_html += '<p class="small">Attendance across recorded sessions and visits, %s to %s. Repeat attendance is counted each time.</p>' % (period[0]['label'], period[-1]['label'])


def achievement_group(label, entries, month=None):
    points = ''.join('<li>%s</li>' % e(item.rstrip('.') + '.') for item in entries)
    summary = ''
    if month:
        trained, visitors, _, visits = attendance(month)
        summary = '<p class="attendance-line">%d trained · %d visitors · %d %s</p>' % (trained, visitors, visits, 'visit' if visits == 1 else 'visits')
    return '<article><h3>%s</h3>%s<ul>%s</ul></article>' % (e(label), summary, points)


highlights = head('iFactory at IIT Roorkee', 'Key achievements') + attendance_html
highlights += '<div class="if-highlights">'
highlights += achievement_group('April 2026', [
    'On 24 April, Shri Kavinder Gupta, Governor of Himachal Pradesh, inaugurated the industrial automation facilities at IIT Roorkee’s Centre for Precision Manufacturing.'
])
highlights += ''.join(achievement_group(m['label'], m['achievements'], m) for m in sorted(IF_MONTHS, key=lambda month: month['id']) if m['achievements'])
highlights += '</div>'

tabs = ''.join(month_tab(m, i == 0) for i, m in enumerate(period))
reports = head('Monthly reports', 'What happened at the iFactory',
               'Choose a month to explore training sessions, visits and photographs.')
IF_ACT = sec(highlights + '<div id="monthly-reports">' + reports +
             '<div class="months"><div class="report-tabs" role="tablist" aria-label="Month">' +
             tabs + '</div>' + ''.join(month_panel(m) for m in period) + '</div></div>', '', 'activities')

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
    '<div class="btns"><a class="btn" href="#monthly-reports">See monthly activity reports</a></div>',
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
                  '<p class="eyebrow">Visitors in 2026</p>' +
                  '<p>Since it opened, the iFactory has received teams from manufacturing companies, the armed forces, universities and schools, including:</p>' +
                  chips(['Tata Steel', 'Tata Motors', 'Hero MotoCorp', 'OMRON Automation', 'IIT Guwahati', 'MNIT Jaipur', 'Bengal Engineer Group, Roorkee', 'Army Skilling Centre of Excellence, Raiwala', 'Haridwar University', 'Central Silk Board', 'Atal Tinkering Lab teachers']) +
                  '<p style="margin:20px 0 0;text-align:left"><strong>Note:</strong> Please wait for email confirmation before making travel arrangements.</p><div class="btns"><a class="btn" href="#book">Book a visit or a training batch</a></div>'))
body += booking('iFactory')
body += sec(split('<h2>Find us</h2><p>iFactory, 6th Floor, New Chemistry Building<br>Indian Institute of Technology Roorkee<br>Roorkee, Uttarakhand 247667</p><p><a href="mailto:ifactory.iit_roorkee@c4i4.org">ifactory.iit_roorkee@c4i4.org</a><br><a href="https://www.ifactory.c4i4.org" rel="noopener">www.ifactory.c4i4.org</a></p>',
                  credit('The iFactory Network is an initiative of the Ministry of Heavy Industries, Government of India, led by C4i4 Lab, Pune. The iFactory at IIT Roorkee is hosted by the Institute and operated by AARTI Foundation.')), 'white tight')
page('ifactory.html', 'iFactory: Industry 4.0 experience centre', 'The iFactory at IIT Roorkee is one of ten Industry 4.0 experience centres in the C4i4 iFactory Network of the Ministry of Heavy Industries: hands-on smart manufacturing training and visits.', body,
     h1='iFactory: the Industry 4.0 experience centre', lead='One of ten centres in India\'s C4i4 iFactory Network. Come and see a connected factory working, then learn to build one.', eyebrow='Centres')
