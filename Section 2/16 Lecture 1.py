"""Lecture 2.1 IoT: What and Why (Recap). Course 2, Module 2."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rks_deck import *
from pptx.util import Inches

C1_URL = 'https://www.udemy.com/course/internet-of-things-from-fundamentals-to-advanced/?referralCode=DDD1423F0DD0C29AB545'

N1 = ("Think about the last hour of your day. Your phone counted your steps. Maybe your watch checked your heart rate. "
 "Somewhere, a meter recorded how much power your home was using. None of these devices asked for your attention. They simply sensed, and shared.\n\n"
 "Welcome to Module 2. In Module 1, we set the stage. You saw what AIoT means, how connected systems evolved into intelligent ones, "
 "and how AIoT compares with traditional IoT and pure AI. You met its key components, explored use cases across industries, and set up your lab environment.\n\n"
 "Now we step back to the foundation that all of this rests on: the Internet of Things. "
 "In this lecture, you will learn what IoT is, why it is growing so fast, how data turns into decisions, and where AI fits in.\n\n"
 "This module is a short recap, so we can move quickly into the AI work. Let's begin.")

N2 = ("So, what exactly is IoT?\n\n"
 "At its core, IoT is a network of physical devices. Each device has sensors and software built in. "
 "That lets it observe the real world, collect data, and exchange that data with other systems.\n\n"
 "Think of it as giving everyday objects a digital sense of awareness.\n\n"
 "And IoT is all around us. At home, a smart thermostat learns when you are in, and adjusts the temperature. "
 "On your wrist, a wearable tracks your heart rate and your sleep. On the road, connected vehicles share their location and their health. "
 "In factories, sensors watch machines and production lines. In cities, connected systems help manage traffic, lighting, and water. "
 "And in healthcare, devices monitor patients continuously, even at home.\n\n"
 "Different places, same pattern. Something in the physical world is captured as data, and that data becomes available in the digital world.\n\n"
 "That bridge, from physical to digital, is what every AIoT system is built on.")

N3 = ("Why is IoT growing so fast? Let's look at the numbers first.\n\n"
 "According to IoT Analytics, there were about 18.5 billion connected IoT devices at the end of 2024. "
 "Their estimate for the end of 2025 is about 21.1 billion. And they forecast around 39 billion by 2030, and more than 50 billion by 2035.\n\n"
 "So what is driving this growth? Four forces work together.\n\n"
 "First, sensors have become small and cheap. You can now build sensing into almost anything.\n\n"
 "Second, connectivity has improved. Wi-Fi, cellular networks including 5G, and low-power networks keep devices connected, even in remote places.\n\n"
 "Third, cloud and edge computing give us the power to store and process this data at any scale.\n\n"
 "And fourth, organisations want to make decisions based on data, not guesswork.\n\n"
 "That fourth force is where AI comes in. Billions of devices produce far more data than people can ever read. "
 "To turn that data into decisions, we need systems that learn.")

N4 = ("So how does something happening in the physical world become a decision? Every IoT system follows the same loop.\n\n"
 "It starts with sensing. Sensors and devices observe the real world: temperature, vibration, location, or a heartbeat.\n\n"
 "Next, the data is communicated. Networks carry it from the device to the systems that need it.\n\n"
 "Then the data is analysed. Platforms at the edge or in the cloud process it and look for meaning.\n\n"
 "The results are visualised in applications and dashboards, so people can see what is happening.\n\n"
 "And finally, the system acts. An actuator opens a valve, a machine slows down, or an alert is sent.\n\n"
 "Now, here is where AI fits. Traditionally, people wrote fixed rules for the analyse step. With AI, the system learns those patterns from the data itself. "
 "And that intelligence can run in three places: on the device, at the edge on a nearby gateway, or in the cloud. You will work with all three in this course.\n\n"
 "Sense, communicate, analyse, visualise, act. That loop is the heart of every AIoT system.")

N5 = ("Before we move on, a quick note.\n\n"
 "This module is a recap. I have kept it short on purpose, so we can get to the AI work quickly.\n\n"
 "If you want to go deeper into IoT itself, my course, IoT for Industry 4.0, covers it in full. "
 "It goes into IoT networking and the protocol landscape, cloud IoT on AWS with reference architectures, "
 "Industry 4.0 topics such as digital twins, and enterprise IoT security with zero trust.\n\n"
 "You do not need it to complete this course. Everything you need is right here. "
 "But if a topic in this module sparks your interest, that is the place to explore it further.\n\n"
 "You can scan the QR code on screen, or use the link in the resources for this lecture.\n\n"
 "Now, let's bring this lecture together.")

N6 = ("Let's recap. IoT connects physical devices to the digital world, through sensors, software, and networks. "
 "It is growing fast, toward an estimated 39 billion devices by 2030, driven by cheap sensors, better connectivity, cloud and edge computing, "
 "and the push for data-driven decisions. Every IoT system follows the same loop: sense, communicate, analyse, visualise, and act. "
 "And AI makes that loop smarter, on the device, at the edge, or in the cloud.\n\n"
 "In the next lecture, we will open up that loop and look at the core building blocks of an IoT system. See you there.")

ALL = [N1, N2, N3, N4, N5, N6]
total = sum(len(n.split()) for n in ALL)
d = Deck(module=2, lecture='2.1', minutes=round(total / 120))

d.title_slide(
    title_runs=[('IoT: What and ', {}), ('Why', {'color': ORANGE}), (' (Recap)', {})],
    objective='In this lecture, you will learn what IoT is, why it is growing so fast, and where AI fits in.',
    hero=([('cpu', 'Things', 'Devices that sense'), ('wifi', 'Internet', 'Data that flows'),
           ('globe', 'IoT', 'Physical meets digital')], ['+', '=']),
    agenda=[('bulb', 'What IoT is'), ('chart', 'Why it is growing'),
            ('route', 'From data to decisions'), ('brain', 'Where AI fits')],
    notes=N1)

d.grid_slide(LIGHT, 'IoT Recap · Definition', 'What Is IoT',
    'A network of physical devices with sensors and software that collect and exchange data',
    [('home', 'Smart homes', 'Thermostats, lights, and locks that respond.'),
     ('watch', 'Wearables', 'Track heart rate, activity, and sleep.'),
     ('car', 'Connected vehicles', 'Share location, health, and driving data.'),
     ('factory', 'Smart factories', 'Monitor machines and production lines.'),
     ('city', 'Smart cities', 'Manage traffic, lighting, and water.'),
     ('health', 'Connected healthcare', 'Monitor patients continuously, even at home.')],
    ('IoT turns the physical world ', 'into data.', 'globe'), N2)

d.rows_panel_slide(LIGHT, 'IoT Recap · Growth', 'Why IoT Is Growing',
    'Four forces drive adoption. Device figures: IoT Analytics, October 2025.',
    [('coin', 'Cheap, tiny sensors', 'Sensing can be built into almost anything.'),
     ('wifi', 'Better connectivity', 'Wi-Fi, cellular including 5G, and low-power networks.'),
     ('cloud', 'Cloud and edge computing', 'Store and process data at any scale.'),
     ('chart', 'Data-driven decisions', 'Organisations want to act on facts, not guesswork.')],
    'Connected IoT devices',
    [('image21.png', 'End of 2024: 18.5 billion'), ('image21.png', 'End of 2025: 21.1 billion (est.)'),
     ('image28.png', '2030: 39 billion (forecast)'), ('image28.png', '2035: 50+ billion (forecast)')],
    ('More devices, more data: ', 'too much for people alone.', 'target'), N3)

d.flow_slide(LIGHT, 'IoT Recap · The Loop', 'From Data to Decisions', 'Every IoT system follows the same loop',
    [('sensor', 'Sense', 'Sensors and devices'), ('network', 'Communicate', 'Networks'),
     ('server', 'Analyse', 'Edge and cloud platforms'), ('dashboard', 'Visualise', 'Apps and dashboards'),
     ('gear', 'Act', 'Actuators and machines')],
    ('AI makes the loop smarter: ', 'it learns from the data.', 'brain'), N4,
    sub_band=('Where AI runs', 'Intelligence at every layer',
              [('chip', 'On the device'), ('server', 'At the edge'), ('cloud', 'In the cloud')]))

# Companion-course slide: rows + navy panel, with the QR code and a clickable link in the panel.
s = d.rows_panel_slide(LIGHT, 'Go Deeper · Companion Course', 'Want the Full IoT Depth?',
    'This module is a recap. My course, IoT for Industry 4.0, covers IoT in detail.',
    [('network', 'Networking and protocols', 'The full IoT protocol landscape, in depth.'),
     ('cloud', 'Cloud IoT on AWS', 'Reference architectures, dashboards, and scaling.'),
     ('factory', 'Industry 4.0 in practice', 'Digital twins and connected operations.'),
     ('shield', 'Enterprise IoT security', 'Zero trust for devices and networks.')],
    'Scan to open the course', [],
    ('This course stays focused on AI. ', 'Go deeper on IoT any time.', 'link'), N5)
q = 2.2; qx = 7.8 + (4.93 - q) / 2
d.box(s, qx - 0.1, 3.0, q + 0.2, q + 0.2, fill='FFFFFF', shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06)
qp = d.pic(s, 'crop:qr_course1', qx, 3.1, q); qp.click_action.hyperlink.address = C1_URL
tb = d.text(s, 7.95, 5.42, 4.63, 0.5, [[('IoT for Industry 4.0 on Udemy  ', {'bold': True}), ('→', {'color': ORANGE, 'bold': True})]],
            size=15, color='FFFFFF', align=C, anchor=MID)
tb.text_frame.paragraphs[0].runs[0].hyperlink.address = C1_URL
tb.text_frame.paragraphs[0].runs[0].font.color.rgb = R('FFFFFF')

d.wrap_slide(['IoT links physical devices to the digital world',
              'Cheap sensors, networks, and cloud drive growth',
              'About 21 billion devices in 2025, 39 billion by 2030',
              'Every IoT system runs a sense-to-act loop',
              'AI runs on the device, at the edge, or in the cloud'],
             '2.2', 'IoT Building Blocks: Core Components', 'Sense  →  Communicate  →  Analyse  →  Visualise  →  Act', N6,
             next_icon='cpu', label='WRAP-UP · KEY TAKEAWAYS', title='Key Takeaways',
             sub='What to remember about IoT before we add intelligence')

out = sys.argv[1] if len(sys.argv) > 1 else 'lecture_2_1.pptx'
print('saved', d.save(out), total, 'words', [len(n.split()) for n in ALL])
