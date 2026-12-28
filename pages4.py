from tpl import *
from pages1 import IITR_CREDIT


def case(tag, name, what, photo, alt, who=''):
    founder = '<p class="small">%s</p>' % e(who) if who else ''
    return ('<article class="card product"><div class="product-photo">%s</div>'
            '<div class="in"><span class="tag">%s</span><h3>%s</h3>%s<p>%s</p></div></article>') % (
                img(photo, alt, 500, 300), e(tag), e(name), founder, e(what))


# ---------------------------------------------------------------- STARTUPS
body = sec(head('The journey', 'From a working idea to a product a factory can make', 'Most start-ups can show that a technology works. Far fewer can show that it can be manufactured, at cost, at quality, at volume. That second step is our job.') + grid([
    flat('1. Assess', 'We map your technology readiness and manufacturing readiness, and agree what must be proved next.'),
    flat('2. Build and test', 'Prototype, measure and test in our facilities, with IIT Roorkee faculty and ICAT specialists as mentors.'),
    flat('3. Make it manufacturable', 'Design for manufacture and assembly, process selection, vendor development and costing.'),
    flat('4. Reach the market', 'Pilots with industry partners, guidance on testing and certification, and introductions to customers and funders.')], 4), 'white')

body += sec(head('Start-ups and technology', 'Four products in mobility and manufacturing') + grid([
    case('Inclusive mobility', 'Yali Mobility Pvt. Ltd.',
         'A docking system secures the wheelchair inside the electric vehicle so users can travel without transferring to another seat.',
         'yali-vehicle.png', 'Yali wheelchair-accessible electric vehicle', 'Founder and CEO: Mr Sakthivel Thayappahn'),
    case('Electric mobility', 'Creatara Mobility Pvt. Ltd.',
         'Creatara’s modular platform uses the same chassis and electronics across different electric two-wheeler designs.',
         'creatara-ev.png', 'Creatara electric two-wheeler'),
    case('Drone propulsion', 'IINDEPRO Dynamics',
         'IINDEPRO designs and manufactures brushless DC motors and propulsion systems for drones in India.',
         'iindepro-motor-components.png', 'Exploded view of a brushless motor showing its internal components'),
    case('Battery manufacturing', 'Maestrotech Systems',
         'The automatic sorter groups lithium-ion cells with similar electrical characteristics before they are welded into battery packs.',
         'maestrotech-sorter.jpg', 'Maestrotech automatic battery cell sorting machine')], 2) + credit(IITR_CREDIT), '', 'supported')

body += sec(split(
    head('Taken to industry', 'We put start-ups in front of the people who buy') +
    '<p>Support does not end at the laboratory door. AARTI nominates the start-ups it works with to national industry platforms, and brings industry to them through its cohorts and visits.</p>'
    '<p>In May 2026, start-ups supported by AARTI were nominated to the <b>CII Annual Business Summit</b>:</p>' +
    tick(['<b>Yali Mobility</b>: accessible mobility for Divyangjan', '<b>Bhoomicam</b>: precision geospatial technology for farming, founded by Dr Siddhartha Khare of IIT Roorkee',
          '<b>Stormlight Synergies</b>, founded by Mr Sriniwas Jha', '<b>Volga Infosys</b>, founded by Mr Shivam Kumar']),
    head('Also in development', 'Technologies India imports today') + tick([
        '<b>Wheel force transducer</b> for cars, SUVs, trucks, buses and tractors, by Sushma Industries with IIT Roorkee and ICAT: a six-component sensor that measures the real forces on a wheel during vehicle testing',
        '<b>Aluminium honeycomb crash barrier</b> for vehicle safety tests: every barrier used in Indian crash tests is imported today, and Bharat NCAP will raise the demand']) +
    '<p class="small">These are industry projects under the Industry Accelerator project of IIT Roorkee.</p>', top=True), 'white')

body += sec(split(
    head('What a start-up gets', 'Support you can use on Monday morning') + tick([
        'Access to the Centre for Precision Manufacturing, the iFactory and the EV Innovation Lab', 'Mentors from IIT Roorkee, ICAT and industry',
        'A seat in the Business Accelerator and Leadership Programme', 'Problem statements and pilot opportunities from our industry partners',
        'Nomination to national industry platforms such as CII summits', 'Guidance on intellectual property, working with the IIT Roorkee IPR Cell', 'Co-working and meeting space on campus']),
    head('How to apply', 'Three steps') + '<ol><li>Write to us with a two-page note: the problem, your technology, what you have proved, and what you need.</li><li>We review it with a faculty mentor and reply within three weeks.</li><li>Selected teams sign a simple engagement agreement and start work.</li></ol>'
    '<div class="btns"><a class="btn" href="contact.html">Send your note</a><a class="btn alt" href="opportunities.html#startups">All opportunities</a></div>', top=True))
page('startups.html', 'Start-ups and technology', 'Start-ups supported by AARTI Foundation at IIT Roorkee: Yali Mobility, Creatara Mobility, IINDEPRO Dynamics and Maestrotech Systems, with facilities, mentors, industry platforms and pilots.', body,
     h1='Start-ups and technology', lead='We take start-ups from technology readiness to manufacturing readiness, with the laboratories of IIT Roorkee and the industry experience of ICAT.', eyebrow='Start-ups')

# ---------------------------------------------------------------- EVENTS
E = lambda title, when, text, image, alt: card(title, text, image, alt, tag=when)
body = sec(head('Capacity building', 'Programmes that end with a skill', 'Every programme is hands-on, and every one is run on real equipment.') + grid([
    E('GGIC School Training – AI Kit', '15 and 16 December 2026', 'Students at Government Girls Inter College, Kilkileshwar, Tehri Garhwal, built sensor circuits and programmed them on laptops. They also explored how AI can help with schoolwork.<br><strong>Supported by IIT Roorkee</strong>', 'ggic-workshop.jpeg', 'Students and teachers outside GGIC Kilkileshwar during the AI kit workshop'),
    E('Business Accelerator and Leadership Programme, 4th cohort', '28 Sep to 1 Oct 2026', 'A residential cohort held with ICAT for owners and managers of manufacturing companies and for founders. Thirty-four participants from about twenty-five organisations registered.', 'bac-talk-wide.png', 'A speaker addressing participants of the fourth Business Accelerator cohort'),
    E('Business Accelerator and Leadership Programme, cohorts 1 to 3', '2025 and 2026', 'The first three cohorts reached more than 180 industries and start-ups, with seats added for students and young founders.', 'bac-room.jpg', 'Participants of a Business Accelerator cohort in session'),
    E('Capacity building for young women', '17 to 20 March 2026', 'Hands-on training in industrial automation and a capacity-building programme for more than 200 young women, held alongside the conference on waste management.', 'ev-women-certificates.jpg', 'Young women participants on stage with their certificates'),
    E('Industrial automation training', 'March 2026 onwards', 'Controllers, motion, vision and safety on industrial training kits, for students and staff of IIT Roorkee departments, DRDO scientists and engineers from industry.', 'ev-automation-training.jpg', 'Participants at a motion-control training kit'),
    E('Industry 4.0 training at the iFactory', '2026', 'Hands-on sessions on a working model line, from a three-hour introduction to multi-day programmes.', 'ifactory-students.jpg', 'Students on the assembly line of the iFactory'),
    E('EV and 3D-printing skills', 'March 2025 and February 2026', 'A two-day course on EV batteries with 116 participants, and training of young people from rural Uttarakhand in EV technology and 3D printing.', 'ev-3dprinting.jpg', 'A trainer explaining 3D printing to trainees'),
    E('Drone technology workshop', '7 to 11 April 2025', 'Five days at JBIT Dehradun for 41 students: regulations, components, assembly, calibration and flying.', 'rpto-drone.png', 'Quadcopter drone with illuminated arms'),
    E('Smart Village Centre training', '2026', 'Training of women\'s groups to run technologies and enterprises at the Smart Village Centres of Uttarakhand.', 'isvc-women.jpg', 'Women of a self-help group at a Smart Village Centre')]), 'white', 'capacity')
body += sec(head('Conferences', 'Bringing the field together') + grid([
    E('9th SAENIS TTTMS International Conference on Emerging Thermal Technologies', '3 to 5 December 2026', 'IIT Roorkee Director Prof. Kamal Kishore Pant addressed the opening session at Pradeep Kapse Auditorium. Participants presented 44 technical papers and discussed fuel economy standards and the phase-down of hydrofluorocarbon refrigerants.', 'tttms-2026.jpeg', 'Conference guests on stage during the opening session at IIT Roorkee'),
    E('International Conference on Transforming Waste Management: Circular Economy and Energy Sustainability', '19 and 20 March 2026', 'The second edition, at IIT Roorkee, with researchers, industry and government on waste, circular economy and energy. The next edition is planned for March 2027.', 'ev-twm-conference.jpg', 'A speaker at the podium during the conference on transforming waste management'),
    E('International Conference on Vision 2047: Prosperous and Great Bharat 2.0', '24 to 26 April 2026', 'Three days at IIT Roorkee. During the conference the Hon\'ble Governor of Himachal Pradesh inaugurated the Industrial Automation facilities of the Centre for Precision Manufacturing.', 'vision2047-felicitation.jpg', 'Felicitation on stage at the International Conference on Vision 2047')]), '', 'conferences')
body += sec(head('Workshops and outreach', 'Where policy, industry and communities meet') + grid([
    E('Women in STEM Stakeholder Convergence Workshop', '19 November 2026', 'Organised by IIT Roorkee and Veer Madho Singh Bhandari Uttarakhand Technical University at Dehradun, under the guidance of SETU Aayog, with more than 200 women students, faculty and entrepreneurs. AARTI supported the workshop.', 'ev-women-stem-workshop.jpg', 'Audience and stage at the Women in STEM workshop in Dehradun'),
    E('Launch of Integrated Smart Village Centres', 'February and March 2026', 'Community launches of the centres set up in Uttarakhand with SETU Aayog and Rallis India Limited.', 'isvc-audience.jpg', 'Community gathering at the launch of an Integrated Smart Village Centre'),
    E('Technology demonstration visits', '2026', 'Teams from industry, the armed forces, universities and schools at the iFactory and the Centre for Precision Manufacturing.', 'visit-group.jpg', 'A visiting industry team with the AARTI team')]) +
            '<p class="small" style="margin-top:18px">Also: Harit Khulgad Nari Shakti Utsav, Almora, January 2026, with NEHIR Himalayan Sansthan; "Roots of Resilience" plantation drive at the Harela festival, July 2025.</p>', 'white', 'workshops')
body += cta('Want to host a programme, a conference session or a workshop with AARTI?')
page('events.html', 'Capacity building, conferences and workshops', 'Capacity-building programmes, conferences and workshops of AARTI Foundation at IIT Roorkee, with photographs: Business Accelerator cohorts, automation and Industry 4.0 training, Women in STEM, Vision 2047 and more.', body,
     h1='Capacity building, conferences and workshops', lead='What we have run so far, with dates, numbers and photographs.', eyebrow='Events')
