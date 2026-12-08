import os, html, posixpath

IMGDIR = os.path.join('assets','images')
imgs = sorted([f for f in os.listdir(IMGDIR) if f.endswith('.webp')])
def img(i):
    return '/' + IMGDIR.replace('\\','/') + '/' + imgs[i % len(imgs)]

BRAND = 'Nexa Core'
PARENT = 'Nexa Rise Ventures Co.'
PHONE = '+966 XX XXX XXXX'
WA = '966XXXXXXXXX'
EMAIL = 'info@nexacore.example'
LOCATION = 'Jeddah, Saudi Arabia'
WA_LINK = 'https://wa.me/' + WA
STYLE = '/assets/style.css'
JS = '/assets/app.js'
PROFILE_PDF = '/assets/profile/Nexa_Core_Company_Profile.pdf'

def esc(s):
    return html.escape(str(s), quote=True)

SERVICES = [
    dict(slug='waterproofing-membrane', en='Waterproofing Membrane', ar='طبقات العزل المائي',
         app_en='Roofs, podiums, basements and foundations', app_ar='الأسطح والأرفف والقبوات والأسسات',
         scope_en='Applied waterproofing membrane systems protecting concrete and structural elements from water ingress.',
         scope_ar='أنظمة طبقات العزل المائي المطبّقة التي تحمي الخرسانة والعناصر الإنشائية من تسرب المياه.'),
    dict(slug='spray-foam-insulation', en='Spray Foam Insulation', ar='العزل بالرغوة المرشوشة',
         app_en='Thermal insulation and suitable roof/building applications', app_ar='العزل الحراري وتطبيقات الأسطح والمباني المناسبة',
         scope_en='Spray-applied foam insulation for thermal performance and suitable roof and building applications.',
         scope_ar='عزل برغوة مرشوشة لتحسين الأداء الحراري ولتطبيقات الأسطح والمباني المناسبة.'),
    dict(slug='polyurea-coating', en='Polyurea Coating', ar='طلاء البولي يوريا',
         app_en='Protective lining and coating for suitable tanks, floors and structures', app_ar='بطانة وطلاء واقٍ للخزانات والأرضيات والهياكل المناسبة',
         scope_en='Fast-setting protective polyurea coatings for linings and protection where system compatibility is confirmed.',
         scope_ar='طلاءات بولي يوريا واقية سريعة التصلب للبطانات والحماية عند تأكيد توافق النظام.'),
    dict(slug='epoxy-flooring', en='Epoxy Flooring', ar='الأرضيات الإيبوكسي',
         app_en='Industrial, commercial and parking floors', app_ar='الأرضيات الصناعية والتجارية ومواقف السيارات',
         scope_en='Hard-wearing epoxy floor systems for industrial, commercial and parking areas.',
         scope_ar='أنظمة أرضيات إيبوكسي متينة للمناطق الصناعية والتجارية ومواقف السيارات.'),
    dict(slug='foam-concrete', en='Foam Concrete', ar='الخرسانة الرغوية',
         app_en='Lightweight filling and insulation applications', app_ar='الردم الخفيف وتطبيقات العزل',
         scope_en='Lightweight cellular concrete for filling and insulation where suitable.',
         scope_ar='خرسانة خلوية خفيفة الوزن للردم والعزل عند المناسبة.'),
    dict(slug='tank-lining-coating', en='Tank Lining & Coating', ar='بطانة وطلاء الخزانات',
         app_en='Water, fire and chemical tanks subject to system compatibility', app_ar='خزانات المياه والإطفاء والمواد الكيميائية وفق توافق النظام',
         scope_en='Internal linings and protective coatings for water, fire and chemical tanks, subject to system compatibility.',
         scope_ar='بطانات داخلية وطلاءات واقية لخزانات المياه والإطفاء والمواد الكيميائية وفق توافق النظام.'),
    dict(slug='asphalt-works', en='Asphalt Works', ar='أعمال الأسفلت',
         app_en='Roads, parking areas and external paving', app_ar='الطرق ومواقف السيارات والرصف الخارجي',
         scope_en='Asphalt surfacing and paving for roads, parking areas and external paving.',
         scope_ar='أسفلت ورصف للطرق ومواقف السيارات والرصف الخارجي.'),
    dict(slug='concrete-repair-strengthening', en='Concrete Repair & Strengthening', ar='إصلاح وتقوية الخرسانة',
         app_en='Concrete rehabilitation, grouting and approved strengthening systems', app_ar='ترميم الخرسانة والحقن وأنظمة التقوية المعتمدة',
         scope_en='Concrete rehabilitation, grouting and approved strengthening systems for structural repair.',
         scope_ar='ترميم الخرسانة والحقن وأنظمة التقوية المعتمدة للإصلاح الإنشائي.'),
    dict(slug='structural-civil-works', en='Structural & Civil Works', ar='الأعمال الإنشائية والمدنية',
         app_en='Foundations, footings, columns, beams, slabs and reinforced concrete', app_ar='الأسسات والقواعد والأعمدة والجسور والبلاطات والخرسانة المسلحة',
         scope_en='Foundations, footings, columns, beams, slabs and reinforced concrete civil and structural works.',
         scope_ar='أعمال أسسات وقواعد وأعمدة وجسور وبلاطات وخرسانة مسلحة مدنية وإنشائية.'),
    dict(slug='steel-structure-works', en='Steel Structure Works', ar='أعمال الهياكل المعدنية',
         app_en='Fabrication and erection, where offered', app_ar='التصنيع والتركيب حيث يُعرض',
         scope_en='Steel structure fabrication and erection where offered.',
         scope_ar='تصنيع وتركيب الهياكل المعدنية حيث يُعرض.'),
    dict(slug='formwork-shuttering', en='Formwork & Shuttering', ar='الشدات والقوالب',
         app_en='Formwork, shuttering and concrete support works', app_ar='القوالب والشدات وأعمال دعم الخرسانة',
         scope_en='Formwork, shuttering and concrete support works for cast-in-place concrete.',
         scope_ar='قوالب وشدات وأعمال دعم الخرسانة للخرسانة المصبوبة في الموقع.'),
    dict(slug='steel-fixing-reinforcement', en='Steel Fixing & Reinforcement', ar='تثبيت الحديد والتسليح',
         app_en='Rebar fixing and reinforcement installation', app_ar='تثبيت قضبان التسليح وتركيب التسليح',
         scope_en='Rebar fixing and reinforcement installation to project requirements.',
         scope_ar='تثبيت قضبان التسليح وتركيب التسليح وفق متطلبات المشروع.'),
    dict(slug='block-work-parapet-walls', en='Block Work & Parapet Walls', ar='أعمال البلوك والجدران الطارئة',
         app_en='Masonry, parapets and enclosure walls', app_ar='البناء المعماري والجدران الطارئة وجدران الإحاطة',
         scope_en='Masonry block work, parapets and enclosure walls.',
         scope_ar='أعمال بلوك معمارية وجدران طارئة وجدران إحاطة.'),
    dict(slug='tiles-finishes', en='Tiles & Finishes', ar='البلاط والتشطيبات',
         app_en='Floor and wall tiles, finishes and cladding', app_ar='بلاط الأرضيات والجدران والتشطيبات والكلادينج',
         scope_en='Floor and wall tiles, finishes and cladding.',
         scope_ar='بلاط أرضيات وجدران وتشطيبات وكلادينج.'),
    dict(slug='gypsum-works', en='Gypsum Works', ar='أعمال الجبس',
         app_en='Partitions, ceilings and interior finishing', app_ar='القواطع والأسقف والتشطيبات الداخلية',
         scope_en='Gypsum partitions, ceilings and interior finishing.',
         scope_ar='قواطع وأسقف وتشطيبات داخلية بالجبس.'),
    dict(slug='building-construction', en='Building Construction', ar='تشييد المباني',
         app_en='Commercial and residential construction works', app_ar='أعمال التشييد التجارية والسكنية',
         scope_en='Commercial and residential building construction works.',
         scope_ar='أعمال تشييد مباني تجارية وسكنية.'),
    dict(slug='trading-material-supply', en='Trading & Material Supply', ar='التجارة وتوريد المواد',
         app_en='Waterproofing, coating, insulation and construction materials', app_ar='مواد العزل المائي والطلاء والتأثيث والتشييد',
         scope_en='Supply of waterproofing, coating, insulation and construction materials, where authorized.',
         scope_ar='توريد مواد العزل المائي والطلاء والعزل والتشييد حيث تكون معتمدة.'),
]

T = {
 'en': dict(
    lang='en', dir='ltr', other_label='العربية',
    site_name='Nexa Core', tagline='Construction | Waterproofing | Protective Coatings | Civil & Structural Works',
    home='Home', about='About Us', services='Services', projects='Projects', products='Products & Materials',
    quality='Quality & Safety', profile='Company Profile', contact='Contact', rfq='Request a Quote', wa='WhatsApp Us', menu='Menu',
    hero_title='Built on quality. Backed by trust.', hero_lead='Nexa Core delivers waterproofing, protective coatings, insulation and civil & structural works for commercial, industrial, infrastructure and residential projects across Jeddah and Saudi Arabia.',
    intro_title='Who we are', intro_body='Nexa Core is the specialist construction division of Nexa Rise Ventures Co., delivering waterproofing, protective coatings, insulation and civil & structural works in Jeddah and across the Kingdom of Saudi Arabia.',
    services_title='Our services', services_lead='A clear service for every scope. Each service has its own page with applications, process, systems and a quick inquiry.',
    why_title='Why Nexa Core', why_items=['Quality','Safety','Technical capability','Responsive service','Reliable execution'],
    industries_title='Industries served', industries=['Commercial buildings','Industrial facilities','Warehouses','Infrastructure','Residential projects'],
    projects_title='Featured projects', projects_lead='Project evidence shown honestly. Real photos are added once approved by the company.',
    view_all='View all', inquire='Request inquiry', read_more='Read more', applications='Typical applications', scope='Scope', process='Work process',
    systems='Available systems & materials', note_tech='Technical suitability must be confirmed for each project. Not every material or system is suitable for every use.',
    banner_title="Let's build something that lasts.", banner_cta='Send us your project scope', download_profile='Download company profile',
    foot_company='Company', foot_services='Services', foot_contact='Contact', privacy='Privacy policy', terms='Terms',
    rights='All rights reserved.', made='A division of', jeddah='Jeddah, Saudi Arabia',
    placeholder_note='Contact details are placeholders to be confirmed before publishing.',
    field_name='Name', field_company='Company', field_phone='Phone', field_email='Email', field_city='City', field_service='Service required',
    field_area='Approximate area / quantity', field_desc='Project description', field_file='Attach drawings, BOQ or site photos (optional)',
    field_kind='Inquiry type', kind_rfq='Request a Quote / RFQ', kind_sub='Subcontracting / Tender',
    submit='Send inquiry', form_ok='Your inquiry is ready. Please send the opened email, or contact us on WhatsApp.', form_err='Please complete the required fields.',
    file_hint='Common formats (PDF, JPG, PNG, DWG, XLSX). Max 10 MB per file.', map_note='Map placeholder — Jeddah location to be confirmed.',
    about_values=['Quality','Safety','Technical capability','Responsive service','Reliable execution','Honest communication'],
    coverage='Service coverage', coverage_body='Jeddah and across Saudi Arabia.', skip='Skip to content',
 ),
 'ar': dict(
    lang='ar', dir='rtl', other_label='English',
    site_name='نكسا كور', tagline='تشييد | عزل مائي | طلاءات واقية | أعمال مدنية وإنشائية',
    home='الرئيسية', about='من نحن', services='الخدمات', projects='المشاريع', products='المنتجات والمواد',
    quality='الجودة والسلامة', profile='الملف التعريفي', contact='اتصل بنا', rfq='اطلب عرض سعر', wa='تواصل واتساب', menu='القائمة',
    hero_title='بُني على الجودة. ومدعوم بالثقة.', hero_lead='نكسا كور تقدّم أعمال العزل المائي والطلاءات الواقية والعزل والأعمال المدنية والإنشائية للمشاريع التجارية والصناعية والبنية التحتية والسكنية في جدة وأنحاء السعودية.',
    intro_title='من نحن', intro_body='نكسا كور هي شركة التشييد المتخصصة التابعة لشركة نكسا رايز فينتشرز، وتقدّم العزل المائي والطلاءات الواقية والعزل والأعمال المدنية والإنشائية في جدة وفي كامل المملكة العربية السعودية.',
    services_title='خدماتنا', services_lead='خدمة واضحة لكل نطاق عمل. لكل خدمة صفحتها الخاصة مع التطبيقات والمسار والأنظمة وطلب عرض سعر سريع.',
    why_title='لماذا نكسا كور', why_items=['الجودة','السلامة','القدرة الفنية','خدمة سريعة','تنفيذ موثوق'],
    industries_title='القطاعات المخدومة', industries=['المباني التجارية','المرافق الصناعية','المستودعات','البنية التحتية','المشاريع السكنية'],
    projects_title='مشاريع مختارة', projects_lead='أدلة المشاريع بشكل شفاف. تُضاف الصور الحقيقية بعد موافقة الشركة.',
    view_all='عرض الكل', inquire='اطلب عرض سعر', read_more='اقرأ المزيد', applications='التطبيقات النموذجية', scope='النطاق', process='مسار العمل',
    systems='الأنظمة والمواد المتاحة', note_tech='يجب تأكيد الملاءمة الفنية لكل مشروع. ليست كل مادة أو نظام مناسبًا لكل استخدام.',
    banner_title='لنبنِ شيئًا يدوم.', banner_cta='أرسل لنا نطاق مشروعك', download_profile='تحميل الملف التعريفي',
    foot_company='الشركة', foot_services='الخدمات', foot_contact='اتصل بنا', privacy='سياسة الخصوصية', terms='الشروط',
    rights='جميع الحقوق محفوظة.', made='شركة تابعة لـ', jeddah='جدة، السعودية',
    placeholder_note='تفاصيل الاتصال هي عناصر نائبة للتأكيد قبل النشر.',
    field_name='الاسم', field_company='الشركة', field_phone='الهاتف', field_email='البريد الإلكتروني', field_city='المدينة', field_service='الخدمة المطلوبة',
    field_area='المساحة / الكمية التقريبية', field_desc='وصف المشروع', field_file='أرفق المخططات أو جدول الكميات أو صور الموقع (اختياري)',
    field_kind='نوع الطلب', kind_rfq='طلب عرض سعر / RFQ', kind_sub='الترسيب / المناقصة',
    submit='أرسل الطلب', form_ok='طلبك جاهز. يرجى إرسال البريد المفتوح، أو التواصل معنا عبر واتساب.', form_err='يرجى تعبئة الحقول المطلوبة.',
    file_hint='صيغ شائعة (PDF، JPG، PNG، DWG، XLSX). بحد أقصى 10 ميغابايت لكل ملف.', map_note='عنصر نائب للخريطة — موقع جدة للتأكيد.',
    about_values=['الجودة','السلامة','القدرة الفنية','خدمة سريعة','تنفيذ موثوق','تواصل شفاف'],
    coverage='نطاق الخدمة', coverage_body='جدة وفي كامل المملكة العربية السعودية.', skip='تخطَّ إلى المحتوى',
 ),
}

PROCESS = {
 'en': ['Survey & assessment','System selection & approval','Preparation','Installation','Inspection & testing','Handover'],
 'ar': ['المسح والتقييم','اختيار النظام والاعتماد','التحضير','التنفيذ','التفتيش والاختبار','التسليم'],
}
PROCESS_NOTE = {'en':'Exact process depends on the system, substrate and project requirements.','ar':'يعتمد المسار الدقيق على النظام والأساس ومتطلبات المشروع.'}

def svc_name(s, lang): return s['en'] if lang=='en' else s['ar']
def svc_app(s, lang): return s['app_en'] if lang=='en' else s['app_ar']
def svc_scope(s, lang): return s['scope_en'] if lang=='en' else s['scope_ar']

def base(lang): return '/' + ('ar/' if lang=='ar' else '')
def link(lang, path): return base(lang) + path

def switch_href(lang, en_path):
    if lang=='en':
        return '/ar/' + en_path
    return '/' + en_path

def nav_html(lang, en_path):
    t = T[lang]
    sw = switch_href(lang, en_path)
    items = ''.join([
        '<li><a href="'+link(lang,'index.html')+'">'+esc(t['home'])+'</a></li>',
        '<li><a href="'+link(lang,'about.html')+'">'+esc(t['about'])+'</a></li>',
        '<li class="has-dropdown-item"><details class="has-dropdown"><summary class="dropdown-toggle">'+esc(t['services'])+' <span class="caret" aria-hidden="true">&#9662;</span></summary>'
        '<ul class="dropdown">' + ''.join('<li><a href="'+link(lang,'services/'+s['slug']+'.html')+'">'+esc(svc_name(s,lang))+'</a></li>' for s in SERVICES)
        + '<li class="dropdown-all"><a href="'+link(lang,'services/index.html')+'">'+esc(t['view_all'])+'</a></li></ul></details></li>',
        '<li><a href="'+link(lang,'projects.html')+'">'+esc(t['projects'])+'</a></li>',
        '<li><a href="'+link(lang,'products.html')+'">'+esc(t['products'])+'</a></li>',
        '<li><a href="'+link(lang,'quality.html')+'">'+esc(t['quality'])+'</a></li>',
        '<li><a href="'+link(lang,'company-profile.html')+'">'+esc(t['profile'])+'</a></li>',
        '<li><a href="'+link(lang,'contact.html')+'">'+esc(t['contact'])+'</a></li>',
    ])
    if lang=='en':
        langhtml='<a class="active" aria-current="true" href="#">EN</a><a href="'+esc(sw)+'">'+esc(t['other_label'])+'</a>'
    else:
        langhtml='<a href="'+esc(sw)+'">'+esc(t['other_label'])+'</a><a class="active" aria-current="true" href="#">AR</a>'
    return ('<header class="site"><div class="nav">'
        '<a class="brand" href="'+link(lang,'index.html')+'"><img class="logo" src="/assets/images/logo.png" alt="'+esc(t['site_name'])+'"></a>'
        '<nav class="menu" aria-label="'+esc(t['menu'])+'"><ul>'+items+'</ul></nav>'
        '<div class="nav-actions"><span class="lang">'+langhtml+'</span>'
        '<a class="btn btn-primary btn-sm req" href="'+link(lang,'contact.html')+'#rfq">'+esc(t['rfq'])+'</a>'
        '<button class="hamburger" aria-label="'+esc(t['menu'])+'" aria-expanded="false">&#9776;</button></div></div></header>')

def footer_html(lang):
    t = T[lang]
    svc_links = ''.join('<li><a href="'+link(lang,'services/'+s['slug']+'.html')+'">'+esc(svc_name(s,lang))+'</a></li>' for s in SERVICES[:8])
    return ('<footer class="site"><div class="container"><div class="footer-grid">'
        '<div><img class="logo logo-footer" src="/assets/images/logo.png" alt="'+esc(t['site_name'])+'"><p>'+esc(t['tagline'])+'</p><p>'+esc(t['made'])+' '+esc(PARENT)+'<br>'+esc(t['jeddah'])+'</p>'
        '<p><a class="btn btn-light btn-sm" href="'+PROFILE_PDF+'" download>'+esc(t['download_profile'])+'</a></p></div>'
        '<div><h4>'+esc(t['foot_company'])+'</h4><ul>'
        '<li><a href="'+link(lang,'about.html')+'">'+esc(t['about'])+'</a></li>'
        '<li><a href="'+link(lang,'projects.html')+'">'+esc(t['projects'])+'</a></li>'
        '<li><a href="'+link(lang,'products.html')+'">'+esc(t['products'])+'</a></li>'
        '<li><a href="'+link(lang,'quality.html')+'">'+esc(t['quality'])+'</a></li>'
        '<li><a href="'+link(lang,'company-profile.html')+'">'+esc(t['profile'])+'</a></li>'
        '<li><a href="'+link(lang,'contact.html')+'">'+esc(t['contact'])+'</a></li></ul></div>'
        '<div><h4>'+esc(t['foot_services'])+'</h4><ul>'+svc_links+'<li><a href="'+link(lang,'services/index.html')+'">'+esc(t['view_all'])+'</a></li></ul></div>'
        '<div><h4>'+esc(t['foot_contact'])+'</h4><ul>'
        '<li>'+esc(PHONE)+'</li><li><a href="mailto:'+esc(EMAIL)+'">'+esc(EMAIL)+'</a></li><li>'+esc(LOCATION)+'</li>'
        '<li><a href="'+WA_LINK+'" target="_blank" rel="noopener">'+esc(t['wa'])+'</a></li>'
        '<li><a href="'+link(lang,'contact.html')+'#rfq">'+esc(t['rfq'])+'</a></li></ul><p class="hint">'+esc(t['placeholder_note'])+'</p></div>'
        '</div><div class="footer-bottom"><span>&copy; '+esc(t['site_name'])+'. '+esc(t['rights'])+'</span>'
        '<span><a href="'+link(lang,'privacy.html')+'">'+esc(t['privacy'])+'</a> &middot; <a href="'+link(lang,'terms.html')+'">'+esc(t['terms'])+'</a></span></div>'
        '</div></footer><a class="wa-fab" href="'+WA_LINK+'" target="_blank" rel="noopener" aria-label="'+esc(t['wa'])+'">&#128172;</a>')

def render(lang, en_path, title, desc, body):
    t = T[lang]
    return ('<!DOCTYPE html><html lang="'+t['lang']+'" dir="'+t['dir']+'"><head>'
        '<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>'+esc(title)+'</title><meta name="description" content="'+esc(desc)+'">'
        '<meta name="robots" content="index,follow"><link rel="icon" type="image/png" href="/assets/images/logo.png"><link rel="apple-touch-icon" href="/assets/images/logo.png"><link rel="stylesheet" href="'+STYLE+'?v=4"></head><body>'
        '<a class="skip" href="#main">'+esc(t['skip'])+'</a>' + nav_html(lang, en_path)
        + '<main id="main">' + body + '</main>' + footer_html(lang)
        + '<script src="'+JS+'?v=4"></script></body></html>')

GENERATED=[]
def write(lang, en_path, content):
    p = os.path.join('ar', en_path) if lang=='ar' else en_path
    os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
    with open(p,'w',encoding='utf-8') as f: f.write(content)
    GENERATED.append(p.replace('\\','/'))

def full_title(lang, title): return title + ' | ' + T[lang]['site_name']
def breadcrumb(items): return '<nav class="breadcrumb" aria-label="Breadcrumb">' + ' &rsaquo; '.join(esc(x) for x in items) + '</nav>'

def cta_row(lang, rfq_target):
    t=T[lang]
    return ('<div class="cta"><a class="btn btn-primary" href="'+rfq_target+'">'+esc(t['rfq'])+'</a>'
            '<a class="btn btn-wa" href="'+WA_LINK+'" target="_blank" rel="noopener">'+esc(t['wa'])+'</a></div>')

def rfq_form(lang):
    t=T[lang]; req='<span class="required" aria-hidden="true">*</span>'
    opts=''.join('<option value="'+esc(svc_name(s,lang))+'">'+esc(svc_name(s,lang))+'</option>' for s in SERVICES)
    return ('<form class="rfq" id="rfq" novalidate method="post" enctype="multipart/form-data" action="mailto:'+esc(EMAIL)+'" data-mailto="'+esc(EMAIL)+'" data-subject="Nexa Core inquiry" data-err-msg="'+esc(t['form_err'])+'">'
        '<div class="alert alert-ok hidden" role="status">'+esc(t['form_ok'])+'</div>'
        '<div class="alert alert-err hidden" role="alert">'+esc(t['form_err'])+'</div><div class="form-grid">'
        '<div class="field"><label for="kind">'+esc(t['field_kind'])+' '+req+'</label><select id="kind" name="kind" required>'
        '<option value="'+esc(t['kind_rfq'])+'">'+esc(t['kind_rfq'])+'</option><option value="'+esc(t['kind_sub'])+'">'+esc(t['kind_sub'])+'</option></select><p class="err hint" role="alert"></p></div>'
        '<div class="field"><label for="name">'+esc(t['field_name'])+' '+req+'</label><input id="name" name="name" type="text" required><p class="err hint" role="alert"></p></div>'
        '<div class="field"><label for="company">'+esc(t['field_company'])+'</label><input id="company" name="company" type="text"><p class="err hint" role="alert"></p></div>'
        '<div class="field"><label for="phone">'+esc(t['field_phone'])+' '+req+'</label><input id="phone" name="phone" type="tel" required><p class="err hint" role="alert"></p></div>'
        '<div class="field"><label for="email">'+esc(t['field_email'])+' '+req+'</label><input id="email" name="email" type="email" required><p class="err hint" role="alert"></p></div>'
        '<div class="field"><label for="city">'+esc(t['field_city'])+'</label><input id="city" name="city" type="text" value="Jeddah"><p class="err hint" role="alert"></p></div>'
        '<div class="field"><label for="service">'+esc(t['field_service'])+' '+req+'</label><select id="service" name="service" required><option value="">—</option>'+opts+'</select><p class="err hint" role="alert"></p></div>'
        '<div class="field"><label for="area">'+esc(t['field_area'])+'</label><input id="area" name="area" type="text"><p class="err hint" role="alert"></p></div>'
        '<div class="field full"><label for="desc">'+esc(t['field_desc'])+' '+req+'</label><textarea id="desc" name="desc" required></textarea><p class="err hint" role="alert"></p></div>'
        '<div class="field full"><label for="file">'+esc(t['field_file'])+'</label><input id="file" name="file" type="file" accept=".pdf,.jpg,.jpeg,.png,.dwg,.dxf,.xlsx,.xls,.doc,.docx" multiple><p class="hint">'+esc(t['file_hint'])+'</p><p class="err hint" role="alert"></p></div>'
        '<div class="field full"><button class="btn btn-primary" type="submit">'+esc(t['submit'])+'</button></div></div></form>')

def home_body(lang):
    t=T[lang]; rfq=link(lang,'contact.html')+'#rfq'
    service_cards=''.join('<article class="card"><div class="thumb"><img loading="lazy" src="'+img(i)+'" alt="'+esc(svc_name(s,lang))+'"></div>'
        '<div class="body"><h3>'+esc(svc_name(s,lang))+'</h3><p>'+esc(svc_app(s,lang))+'</p><a class="more" href="'+link(lang,'services/'+s['slug']+'.html')+'">'+esc(t['read_more'])+' &rarr;</a></div></article>' for i,s in enumerate(SERVICES))
    why=''.join('<div class="feature"><span class="ic">&#10003;</span><div><h3>'+esc(w)+'</h3></div></div>' for w in t['why_items'])
    ind=''.join('<span class="badge">'+esc(x)+'</span>' for x in t['industries'])
    feat=''.join('<article class="card"><div class="thumb"><img loading="lazy" src="'+img(i+4)+'" alt="'+esc('Construction project' if lang=='en' else 'مشروع تشييد')+'"></div>'
        '<div class="body"><h3>'+esc('Project photo' if lang=='en' else 'صورة مشروع')+'</h3><p>'+esc('Real project photos are added once approved. See projects page.' if lang=='en' else 'تُضاف صور المشاريع الحقيقية بعد الموافقة. انظر صفحة المشاريع.')+'</p></div></article>' for i in range(3))
    return ('<section class="hero"><div class="wrap"><div><span class="tag">'+esc(t['site_name'])+'</span><h1>'+esc(t['hero_title'])+'</h1>'
        '<p class="lead">'+esc(t['hero_lead'])+'</p>'+cta_row(lang,rfq)+'</div>'
        '<div class="photo photo-3d"><div class="photo-3d-inner">'
        '<video class="hero-video" autoplay muted loop playsinline preload="metadata" '
        'poster="/assets/video/modern-villa-poster.webp" aria-label="'+esc('Modern Villa - From Lot to Luxury animation' if lang=='en' else 'منزل عصري - من الأرض إلى الفخامة، رسوم متحركة')+'">'
        '<source src="/assets/video/modern-villa.mp4" type="video/mp4"></video>'
        '<span class="photo-cap">'+esc('Illustrative animation' if lang=='en' else 'رسوم متحركة توضيحية')+'</span></div></div></div></section>'
        '<section><div class="container"><div class="section-head"><h2>'+esc(t['intro_title'])+'</h2><p class="lead">'+esc(t['intro_body'])+'</p></div></div></section>'
        '<section class="section-pale"><div class="container"><div class="section-head center"><span class="tag">'+esc(t['services_title'])+'</span><h2>'+esc(t['services_title'])+'</h2><p>'+esc(t['services_lead'])+'</p></div>'
        '<div class="grid grid-3">'+service_cards+'</div><p class="center" style="margin-top:28px"><a class="btn btn-ghost" href="'+link(lang,'services/index.html')+'">'+esc(t['view_all'])+'</a></p></div></section>'
        '<section><div class="container"><div class="section-head center"><h2>'+esc(t['projects_title'])+'</h2><p>'+esc(t['projects_lead'])+'</p></div><div class="grid grid-3">'+feat+'</div>'
        '<p class="center" style="margin-top:28px"><a class="btn btn-ghost" href="'+link(lang,'projects.html')+'">'+esc(t['view_all'])+'</a></p></div></section>'
        '<section class="section-pale"><div class="container"><div class="section-head center"><h2>'+esc(t['why_title'])+'</h2></div><div class="grid grid-3">'+why+'</div></div></section>'
        '<section><div class="container"><div class="section-head center"><h2>'+esc(t['industries_title'])+'</h2></div><p class="center">'+ind+'</p></div></section>'
        '<section class="banner"><div class="container center"><h2>'+esc(t['banner_title'])+'</h2><p><a class="btn btn-light" href="'+rfq+'">'+esc(t['banner_cta'])+'</a></p></div></section>')

def about_body(lang):
    t=T[lang]; vals=''.join('<span class="badge">'+esc(v)+'</span>' for v in t['about_values'])
    return ('<div class="page-head"><div class="container">'+breadcrumb([t['home'],t['about']])+'<h1>'+esc(t['about'])+'</h1></div></div>'
        '<section><div class="container grid grid-2" style="align-items:center"><div><h2>'+esc(t['intro_title'])+'</h2><p class="lead">'+esc(t['intro_body'])+'</p>'
        '<p>'+esc('Nexa Core is the specialist construction division of Nexa Rise Ventures Co.' if lang=='en' else 'نكسا كور شركة التشييد المتخصصة التابعة لشركة نكسا رايز فينتشرز.')+'</p></div>'
        '<div><img loading="lazy" style="border-radius:12px" src="'+img(5)+'" alt="'+esc(t['about'])+'"></div></div></section>'
        '<section class="section-pale"><div class="container"><h2>'+esc('Company values' if lang=='en' else 'قيم الشركة')+'</h2><p>'+vals+'</p>'
        '<div class="grid grid-2" style="margin-top:24px"><div><h3>'+esc(t['coverage'])+'</h3><p>'+esc(t['coverage_body'])+'</p></div>'
        '<div><h3>'+esc('Team' if lang=='en' else 'الفريق')+'</h3><p>'+esc('Qualified site and technical teams. Details to be confirmed.' if lang=='en' else 'فرق موقع وفنية مؤهلة. التفاصيل للتأكيد.')+'</p></div></div></div></section>'
        '<section><div class="container"><h2>'+esc(t['services_title'])+'</h2><p><a class="btn btn-ghost" href="'+link(lang,'services/index.html')+'">'+esc(t['view_all'])+'</a></p></div></section>')

def services_index_body(lang):
    t=T[lang]
    cards=''.join('<article class="card"><div class="thumb"><img loading="lazy" src="'+img(i)+'" alt="'+esc(svc_name(s,lang))+'"></div>'
        '<div class="body"><h3>'+esc(svc_name(s,lang))+'</h3><p>'+esc(svc_app(s,lang))+'</p><a class="more" href="'+s['slug']+'.html">'+esc(t['read_more'])+' &rarr;</a></div></article>' for i,s in enumerate(SERVICES))
    return ('<div class="page-head"><div class="container">'+breadcrumb([t['home'],t['services']])+'<h1>'+esc(t['services_title'])+'</h1><p class="lead">'+esc(t['services_lead'])+'</p></div></div>'
        '<section><div class="container"><div class="grid grid-3">'+cards+'</div></div></section>'
        '<section class="banner"><div class="container center"><h2>'+esc(t['banner_title'])+'</h2><p><a class="btn btn-light" href="'+link(lang,'contact.html')+'#rfq">'+esc(t['banner_cta'])+'</a></p></div></section>')

def service_body(lang, s, i):
    t=T[lang]; name=svc_name(s,lang); app=svc_app(s,lang); scope=svc_scope(s,lang)
    steps=''.join('<li>'+esc(p)+'</li>' for p in PROCESS[lang])
    gallery=''.join('<figure><img loading="lazy" src="'+img(i+k+1)+'" alt="'+esc(name)+'"><figcaption>'+esc(name)+'</figcaption></figure>' for k in range(3))
    return ('<div class="page-head"><div class="container">'+breadcrumb([t['home'],t['services'],name])+'<h1>'+esc(name)+'</h1><p class="lead">'+esc(app)+'</p></div></div>'
        '<section><div class="container grid grid-2" style="align-items:start"><div><h2>'+esc(scope)+'</h2>'
        '<h3>'+esc(t['applications'])+'</h3><p>'+esc(app)+'</p>'
        '<h3>'+esc(t['systems'])+'</h3><p>'+esc('Systems and materials are selected per project; technical data sheets (TDS) and safety data sheets (SDS) are provided where authorized.' if lang=='en' else 'تُختار الأنظمة والمواد لكل مشروع؛ وتُقدّم أوراق البيانات الفنية (TDS) وأوراق السلامة (SDS) حيث تكون معتمدة.')+'</p>'
        '<div class="note">'+esc(t['note_tech'])+'</div></div><div><img loading="lazy" style="border-radius:12px" src="'+img(i)+'" alt="'+esc(name)+'"></div></div></section>'
        '<section class="section-pale"><div class="container"><h2>'+esc(t['process'])+'</h2><ol class="steps">'+steps+'</ol><p class="hint">'+esc(PROCESS_NOTE[lang])+'</p></div></section>'
        '<section><div class="container"><h2>'+esc('Project photos' if lang=='en' else 'صور المشروع')+'</h2><div class="gallery">'+gallery+'</div>'
        '<p class="hint">'+esc('Illustrative imagery; not a completed Nexa Core project.' if lang=='en' else 'صور توضيحية؛ وليست مشروعًا مكتملًا لنكسا كور.')+'</p></div></section>'
        '<section class="banner"><div class="container center"><h2>'+esc(t['banner_title'])+'</h2><p><a class="btn btn-light" href="'+link(lang,'contact.html')+'#rfq">'+esc(t['inquire'])+'</a></p></div></section>')

def projects_body(lang):
    t=T[lang]
    items=''.join('<figure><img loading="lazy" src="'+img(i)+'" alt="'+esc('Construction project photo' if lang=='en' else 'صورة مشروع تشييد')+'">'
        '<figcaption>'+esc('Photo to be captioned with project name, city, category and scope once approved.' if lang=='en' else 'تُضاف تعليقات باسم المشروع والمدينة والفئة والنطاق بعد الموافقة.')+'</figcaption></figure>' for i in range(9))
    note=('Project gallery fields: project name (if publishable), city/location, client name only with permission, project category, scope of work, completion/status, real site photos, optional short description. Photos shown are illustrative and are not labelled as completed Nexa Core projects.' if lang=='en'
          else 'حقول معرض المشاريع: اسم المشروع (إن كان قابلاً للنشر)، المدينة/الموقع، اسم العميل بإذن، فئة المشروع، نطاق العمل، الإنجاز/الحالة، صور الموقع الحقيقية، وصف مختصر اختياري. الصور المعروضة توضيحية وغير مصنّفة كمشاريع مكتملة لنكسا كور.')
    return ('<div class="page-head"><div class="container">'+breadcrumb([t['home'],t['projects']])+'<h1>'+esc(t['projects_title'])+'</h1><p class="lead">'+esc(t['projects_lead'])+'</p></div></div>'
        '<section><div class="container"><div class="note">'+esc(note)+'</div><div class="gallery" style="margin-top:22px">'+items+'</div></div></section>')

def products_body(lang):
    t=T[lang]
    cats=(['Waterproofing membranes','Protective coatings','Epoxy flooring systems','Polyurea systems','Spray foam insulation','Foam concrete','Concrete repair & strengthening','Tank lining systems','Construction & masonry materials','Finishing materials'] if lang=='en'
          else ['طبقات العزل المائي','الطلاءات الواقية','أنظمة الأرضيات الإيبوكسي','أنظمة البولي يوريا','العزل بالرغوة المرشوشة','الخرسانة الرغوية','إصلاح وتقوية الخرسانة','أنظمة بطانة الخزانات','مواد التشييد والبناء المعماري','مواد التشطيب'])
    grid=''.join('<div class="card"><div class="body"><h3>'+esc(c)+'</h3><p>'+esc('Technical data sheets (TDS) and safety data sheets (SDS) available where authorized.' if lang=='en' else 'أوراق البيانات الفنية (TDS) وأوراق السلامة (SDS) متاحة حيث تكون معتمدة.')+'</p></div></div>' for c in cats)
    lead=('Product categories, technical data sheets (TDS), safety data sheets (SDS) and manufacturer information where authorized.' if lang=='en' else 'فئات المنتجات وأوراق البيانات الفنية (TDS) وأوراق السلامة (SDS) ومعلومات المصنعين حيث تكون معتمدة.')
    return ('<div class="page-head"><div class="container">'+breadcrumb([t['home'],t['products']])+'<h1>'+esc(t['products'])+'</h1><p class="lead">'+esc(lead)+'</p></div></div>'
        '<section><div class="container"><div class="grid grid-3">'+grid+'</div><div class="note" style="margin-top:22px">'+esc(t['note_tech'])+'</div></div></section>')

def quality_body(lang):
    t=T[lang]
    blocks=[('Quality procedures','Quality procedures, inspection process and documented checks at defined hold points.','إجراءات الجودة','إجراءات جودة ومسار تفتيش وفحوصات موثقة عند نقاط التوقف المحددة.'),
            ('Site safety','Risk assessments, method statements and site safety approach.','سلامة الموقع','تقييمات المخاطر وبيانات الأساليب ونهج سلامة الموقع.'),
            ('Inspection & testing','Inspection process and testing to confirm system performance.','التفتيش والاختبار','مسار التفتيش والاختبار لتأكيد أداء النظام.'),
            ('Certificates & approvals','Genuine certificates and approvals displayed only when verified.','الشهادات والاعتمادات','الشهادات والاعتمادات الأصلية تُعرض فقط عند التحقق.')]
    grid=''.join('<div class="card"><div class="body"><h3>'+esc(b[0 if lang=='en' else 2])+'</h3><p>'+esc(b[1 if lang=='en' else 3])+'</p></div></div>' for b in blocks)
    note=('No fabricated certifications, ratings, guarantees or approvals are published. Credentials are shown only once verified by the company.' if lang=='en' else 'لا يتم نشر شهادات أو تقييمات أو ضمانات أو اعتمادات ملفقة. لا تُعرض بيانات الاعتماد إلا بعد التحقق منها من الشركة.')
    return ('<div class="page-head"><div class="container">'+breadcrumb([t['home'],t['quality']])+'<h1>'+esc(t['quality'])+'</h1></div></div>'
        '<section><div class="container"><div class="grid grid-2">'+grid+'</div><div class="note" style="margin-top:22px">'+esc(note)+'</div></div></section>')

def profile_body(lang):
    t=T[lang]; en=lang=='en'
    return ('<div class="page-head"><div class="container">'+breadcrumb([t['home'],t['profile']])+'<h1>'+esc(t['profile'])+'</h1></div></div>'
        '<section><div class="container grid grid-2" style="align-items:start"><div><h2>'+esc(t['site_name'])+'</h2>'
        '<p class="lead">'+esc('A division of '+PARENT if en else 'شركة تابعة لـ '+PARENT)+'</p><p>'+esc(t['intro_body'])+'</p>'
        '<h3>'+esc('Company registration / contact' if en else 'السجل التجاري / الاتصال')+'</h3>'
        '<ul><li>'+esc('Company name: Nexa Core' if en else 'اسم الشركة: نكسا كور')+'</li><li>'+esc('Parent: '+PARENT if en else 'الشركة الأم: '+PARENT)+'</li>'
        '<li>'+esc(t['jeddah'])+'</li><li>'+esc(PHONE)+'</li><li>'+esc(EMAIL)+'</li></ul><p class="hint">'+esc(t['placeholder_note'])+'</p></div>'
        '<div><p><a class="btn btn-primary" href="'+PROFILE_PDF+'" download>'+esc(t['download_profile'])+'</a></p>'
        '<p class="hint">'+esc('Downloadable company profile PDF.' if en else 'ملف تعريفي قابل للتحميل بصيغة PDF.')+'</p></div></div></section>')

def contact_body(lang):
    t=T[lang]; en=lang=='en'
    return ('<div class="page-head"><div class="container">'+breadcrumb([t['home'],t['contact']])+'<h1>'+esc(t['contact'])+'</h1></div></div>'
        '<section><div class="container grid grid-2" style="align-items:start"><div><h2>'+esc('Get in touch' if en else 'تواصل معنا')+'</h2>'
        '<ul><li><strong>'+esc('WhatsApp' if en else 'واتساب')+':</strong> <a href="'+WA_LINK+'" target="_blank" rel="noopener">'+esc(PHONE)+'</a></li>'
        '<li><strong>'+esc('Phone' if en else 'الهاتف')+':</strong> '+esc(PHONE)+'</li>'
        '<li><strong>'+esc('Email' if en else 'البريد الإلكتروني')+':</strong> <a href="mailto:'+esc(EMAIL)+'">'+esc(EMAIL)+'</a></li>'
        '<li><strong>'+esc('Location' if en else 'الموقع')+':</strong> '+esc(LOCATION)+'</li></ul><p class="hint">'+esc(t['placeholder_note'])+'</p>'
        '<h3>'+esc('Jeddah location' if en else 'موقع جدة')+'</h3><div class="note" style="min-height:120px;display:flex;align-items:center;justify-content:center">'+esc(t['map_note'])+'</div>'
        '<p style="margin-top:14px"><a class="btn btn-ghost" href="'+PROFILE_PDF+'" download>'+esc(t['download_profile'])+'</a></p></div>'
        '<div id="rfq"><h2>'+esc(t['kind_rfq'])+'</h2>'+rfq_form(lang)+'</div></div></section>')

def simple_page(title, body_html):
    return '<div class="page-head"><div class="container"><h1>'+esc(title)+'</h1></div></div><section><div class="container" style="max-width:820px">'+body_html+'</div></section>'

def privacy_body(lang):
    en=lang=='en'; title='Privacy policy' if en else 'سياسة الخصوصية'
    body=('<p>This website collects information you submit in inquiry forms to respond to your request. We do not publish fabricated details. Analytics and advertising should be configured with appropriate consent. Details to be confirmed before publishing.</p>' if en
          else '<p>يجمع هذا الموقع المعلومات التي ترسلها في نماذج الطلب للرد عليك. نحن لا ننشر تفاصيل ملفقة. يجب ضبط التحليلات والإعلانات بموافقة مناسبة. التفاصيل للتأكيد قبل النشر.</p>')
    return simple_page(title, body)

def terms_body(lang):
    en=lang=='en'; title='Terms' if en else 'الشروط'
    body=('<p>Use of this website is subject to applicable law. Technical suitability must be confirmed per project. No content constitutes a binding offer. Details to be confirmed before publishing.</p>' if en
          else '<p>استخدام هذا الموقع يخضع للقوانين المعمول بها. يجب تأكيد الملاءمة الفنية لكل مشروع. لا يُعد أي محتوى عرضًا ملزمًا. التفاصيل للتأكيد قبل النشر.</p>')
    return simple_page(title, body)

def build():
    for lang in ('en','ar'):
        t=T[lang]
        write(lang,'index.html',render(lang,'index.html',t['site_name']+' | '+t['tagline'],t['intro_body'],home_body(lang)))
        write(lang,'about.html',render(lang,'about.html',full_title(lang,t['about']),t['intro_body'],about_body(lang)))
        write(lang,'services/index.html',render(lang,'services/index.html',full_title(lang,t['services']),t['services_lead'],services_index_body(lang)))
        for i,s in enumerate(SERVICES):
            write(lang,'services/'+s['slug']+'.html',render(lang,'services/'+s['slug']+'.html',full_title(lang,svc_name(s,lang)),svc_scope(s,lang),service_body(lang,s,i)))
        write(lang,'projects.html',render(lang,'projects.html',full_title(lang,t['projects']),t['projects_lead'],projects_body(lang)))
        write(lang,'products.html',render(lang,'products.html',full_title(lang,t['products']),t['products'],products_body(lang)))
        write(lang,'quality.html',render(lang,'quality.html',full_title(lang,t['quality']),t['quality'],quality_body(lang)))
        write(lang,'company-profile.html',render(lang,'company-profile.html',full_title(lang,t['profile']),t['profile'],profile_body(lang)))
        write(lang,'contact.html',render(lang,'contact.html',full_title(lang,t['contact']),t['contact'],contact_body(lang)))
        write(lang,'privacy.html',render(lang,'privacy.html',full_title(lang,'Privacy policy' if lang=='en' else 'سياسة الخصوصية'),'',privacy_body(lang)))
        write(lang,'terms.html',render(lang,'terms.html',full_title(lang,'Terms' if lang=='en' else 'الشروط'),'',terms_body(lang)))
    sitemap()
    relativize()

def relativize():
    import re
    attr=re.compile(r'(href|src|poster)="([^"]+)"')
    for p in GENERATED:
        with open(p,encoding='utf-8') as f: c=f.read()
        cur=posixpath.dirname(p)
        def repl(m):
            attr_name=m.group(1); val=m.group(2)
            if not val.startswith('/'): return m.group(0)
            rest=val[1:]
            suffix=''
            for sep in ('#','?'):
                if sep in rest:
                    idx=rest.index(sep); suffix=rest[idx:]; rest=rest[:idx]; break
            target=rest
            if target=='': return m.group(0)
            rel=posixpath.relpath(target, cur if cur else '.')
            rel=rel.replace('\\','/')
            return attr_name+'="'+rel+suffix+'"'
        c=attr.sub(repl,c)
        with open(p,'w',encoding='utf-8') as f: f.write(c)

def sitemap():
    site='https://www.nexacore.example'
    pages=['index.html','about.html','services/index.html','projects.html','products.html','quality.html','company-profile.html','contact.html','privacy.html','terms.html']
    pages+=['services/'+s['slug']+'.html' for s in SERVICES]
    urls=[]
    for p in pages:
        urls.append(site+'/'+p); urls.append(site+'/ar/'+p)
    body='\n'.join('  <url><loc>'+esc(u)+'</loc></url>' for u in urls)
    with open('sitemap.xml','w',encoding='utf-8') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+body+'\n</urlset>\n')

if __name__=='__main__':
    build(); print('generated')
