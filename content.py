# -*- coding: utf-8 -*-
# Site-wide settings, UI strings and static pages (Arabic + English).
# Tools live in tools_data/NN_name.py (each defines TOOL = {...}); build.py loads them in filename order.

PUBLISHED = "2026-12-22"
CONTACT_EMAIL = "khattabmakram66@gmail.com"

SITE_NAME = {"ar": "حاسب", "en": "Hasib"}
TAGLINE = {"ar": "أدوات وحاسبات مجانية أونلاين", "en": "Free Online Calculators & Tools"}

UI = {
    "ar": {
        "home": "الرئيسية", "tools": "الأدوات", "blog": "المدونة", "about": "من نحن", "contact": "اتصل بنا",
        "privacy": "سياسة الخصوصية", "terms": "شروط الاستخدام", "switch": "English", "rights": "جميع الحقوق محفوظة",
        "h1": "أدوات وحاسبات مجانية أونلاين",
        "hero": "حاسبات دقيقة وسريعة تعمل مباشرة في متصفحك، بدون تسجيل وبدون تحميل أي برنامج.",
        "meta": "أدوات وحاسبات عربية مجانية: حاسبة الزكاة، أقساط المرابحة، مكافأة نهاية الخدمة، موعد الولادة، العد التنازلي لرمضان، تحويل التاريخ الهجري والوحدات، حاسبة العمر وغيرها.",
        "all_tools": "جميع الأدوات", "latest": "أدلة وشروحات", "why_t": "لماذا حاسب؟",
        "why": "نقدّم في حاسب أدوات يومية مفيدة بلغة عربية واضحة. جميع الحسابات تتم داخل متصفحك فلا تُرسَل بياناتك إلى أي خادم، وكل أداة مرفقة بدليل يشرح الطريقة والمعادلة المستخدمة مع أمثلة عملية، حتى تفهم النتيجة ولا تكتفي بها.",
        "how": "طريقة الاستخدام", "read_guide": "اقرأ الدليل الكامل", "related": "أدوات قد تهمك", "updated": "آخر تحديث", "try": "جرّب",
        "blog_h1": "مدونة حاسب: شروحات وأدلة عملية", "blog_desc": "أدلة مبسطة تشرح المعادلات والحسابات اليومية خطوة بخطوة مع أمثلة.",
        "nf": "عذراً، الصفحة التي تبحث عنها غير موجودة. / Sorry, page not found.",
    },
    "en": {
        "home": "Home", "tools": "Tools", "blog": "Blog", "about": "About", "contact": "Contact",
        "privacy": "Privacy Policy", "terms": "Terms of Use", "switch": "العربية", "rights": "All rights reserved",
        "h1": "Free Online Calculators & Tools",
        "hero": "Fast, accurate calculators that run right in your browser. No sign-up, no downloads.",
        "meta": "Free online tools: zakat calculator, Murabaha installment calculator, end-of-service calculator, pregnancy due date, Ramadan countdown, Hijri date and unit converters, age calculator and more.",
        "all_tools": "All Tools", "latest": "Guides & Tutorials", "why_t": "Why Hasib?",
        "why": "Hasib offers useful everyday tools that are simple and fast. Every calculation runs inside your browser, so your data is never sent to a server, and every tool comes with a guide explaining the method and formula with worked examples, so you understand the result instead of just reading it.",
        "how": "How to use", "read_guide": "Read the full guide", "related": "You may also like", "updated": "Last updated", "try": "Try the",
        "blog_h1": "Hasib Blog: Practical Guides", "blog_desc": "Simple step-by-step guides explaining everyday formulas and calculations with examples.",
        "nf": "Sorry, page not found.",
    },
}

PAGES = {
    "about": {
        "ar": ("من نحن", """<p>{site} موقع مجاني يقدّم أدوات وحاسبات يومية باللغتين العربية والإنجليزية في مجالات المال والصحة والتاريخ والتحويلات والكتابة، مثل حاسبة الزكاة وأقساط المرابحة ومكافأة نهاية الخدمة وموعد الولادة وتحويل التاريخ الهجري والوحدات.</p>
<h2>رسالتنا</h2><p>أن نوفر أدوات دقيقة وسهلة الاستخدام، تعمل بسرعة على الجوال والحاسوب دون تسجيل، مع شرح واضح للمعادلات المستخدمة حتى يثق المستخدم بالنتيجة ويفهمها.</p>
<h2>كيف نعمل؟</h2><p>جميع الحسابات تتم داخل متصفحك، ولا نحفظ البيانات التي تدخلها. نراجع الأدوات والمقالات باستمرار ونضيف أدوات جديدة بناءً على احتياجات الزوار، ونحرص في الأدوات المالية على الصيغ المتوافقة مع أحكام الشريعة الإسلامية.</p>
<p>لديك اقتراح أو لاحظت خطأ؟ تواصل معنا عبر {contact}.</p>"""),
        "en": ("About Us", """<p>{site} is a free website offering everyday tools and calculators in Arabic and English for money, health, dates, conversions and writing, such as a zakat calculator, Murabaha installment calculator, end-of-service calculator, pregnancy due date calculator, and Hijri date and unit converters.</p>
<h2>Our mission</h2><p>To provide accurate, easy-to-use tools that work fast on mobile and desktop without sign-up, with clear explanations of the formulas used so users can trust and understand the results.</p>
<h2>How we work</h2><p>All calculations run inside your browser and we do not store the data you enter. We review our tools and articles regularly, add new tools based on visitor needs, and favor Sharia-compliant methods in our financial tools.</p>
<p>Have a suggestion or found a mistake? Contact us via {contact}.</p>"""),
    },
    "contact": {
        "ar": ("اتصل بنا", """<p>يسعدنا سماع رأيك واقتراحاتك لأدوات جديدة، أو إبلاغنا بأي خطأ في الحسابات.</p>
<p><strong>البريد الإلكتروني:</strong> {contact}</p>
<p>نحاول الرد على جميع الرسائل خلال يومي عمل.</p>"""),
        "en": ("Contact Us", """<p>We'd love to hear your feedback, suggestions for new tools, or reports of any calculation errors.</p>
<p><strong>Email:</strong> {contact}</p>
<p>We aim to reply to all messages within two business days.</p>"""),
    },
    "privacy": {
        "ar": ("سياسة الخصوصية", """<p>آخر تحديث: {date}</p>
<p>توضح هذه السياسة كيف يتعامل موقع {site} مع معلومات الزوار.</p>
<h2>البيانات التي تدخلها في الأدوات</h2><p>تتم جميع الحسابات داخل متصفحك، ولا نرسل أو نحفظ القيم التي تدخلها (مثل تاريخ الميلاد أو الوزن أو المبالغ أو النصوص).</p>
<h2>ملفات تعريف الارتباط (Cookies)</h2><p>قد يستخدم الموقع ملفات تعريف الارتباط لتحسين التجربة وقياس الزيارات وعرض الإعلانات. يمكنك تعطيلها من إعدادات متصفحك.</p>
<h2>إعلانات Google</h2><ul><li>تستخدم الجهات الخارجية، بما في ذلك Google، ملفات تعريف الارتباط لعرض الإعلانات بناءً على زيارات المستخدم السابقة لهذا الموقع أو لمواقع أخرى.</li><li>يتيح استخدام Google لملفات تعريف ارتباط الإعلانات لها ولشركائها عرض إعلانات للمستخدمين بناءً على زياراتهم لهذا الموقع و/أو مواقع أخرى على الإنترنت.</li><li>يمكن للمستخدمين إيقاف الإعلانات المخصصة من خلال <a href="https://adssettings.google.com" rel="nofollow">إعدادات الإعلانات</a>، أو إيقاف ملفات تعريف الارتباط لدى الجهات الخارجية عبر زيارة <a href="https://www.aboutads.info" rel="nofollow">aboutads.info</a>.</li></ul>
<h2>التحليلات</h2><p>قد نستخدم أدوات تحليل مثل Google Analytics أو Cloudflare Web Analytics لفهم عدد الزيارات ومصادرها بشكل إجمالي ومجهول الهوية.</p>
<h2>الروابط الخارجية</h2><p>قد يحتوي الموقع على روابط لمواقع أخرى، ولسنا مسؤولين عن سياسات الخصوصية الخاصة بها.</p>
<h2>خصوصية الأطفال</h2><p>لا نجمع عن قصد أي معلومات شخصية من الأطفال دون 13 عاماً.</p>
<h2>التعديلات والتواصل</h2><p>قد نحدّث هذه السياسة من وقت لآخر. لأي استفسار تواصل معنا عبر {contact}.</p>"""),
        "en": ("Privacy Policy", """<p>Last updated: {date}</p>
<p>This policy explains how {site} handles visitor information.</p>
<h2>Data you enter in our tools</h2><p>All calculations run in your browser. We do not send or store the values you enter (such as birth dates, weight, amounts or text).</p>
<h2>Cookies</h2><p>The site may use cookies to improve your experience, measure traffic and show ads. You can disable cookies in your browser settings.</p>
<h2>Google advertising</h2><ul><li>Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits to this website or other websites.</li><li>Google's use of advertising cookies enables it and its partners to serve ads to users based on their visit to this site and/or other sites on the Internet.</li><li>Users may opt out of personalized advertising by visiting <a href="https://adssettings.google.com" rel="nofollow">Ads Settings</a>, or opt out of third-party vendors' cookies by visiting <a href="https://www.aboutads.info" rel="nofollow">aboutads.info</a>.</li></ul>
<h2>Analytics</h2><p>We may use analytics tools such as Google Analytics or Cloudflare Web Analytics to understand aggregate, anonymous traffic and its sources.</p>
<h2>External links</h2><p>Our site may link to other websites; we are not responsible for their privacy practices.</p>
<h2>Children's privacy</h2><p>We do not knowingly collect personal information from children under 13.</p>
<h2>Changes and contact</h2><p>We may update this policy from time to time. For any questions, contact us via {contact}.</p>"""),
    },
    "terms": {
        "ar": ("شروط الاستخدام", """<p>آخر تحديث: {date}</p>
<p>باستخدامك موقع {site} فإنك توافق على الشروط التالية:</p>
<ul><li>الأدوات والمقالات مقدمة لأغراض معلوماتية عامة، ونبذل جهدنا لضمان دقتها دون ضمان خلوها من الأخطاء.</li><li>لا تُعد النتائج استشارة طبية أو مالية أو قانونية أو فتوى شرعية، ويجب الرجوع إلى مختص قبل اتخاذ قرارات مهمة.</li><li>لا يجوز نسخ محتوى الموقع وإعادة نشره دون إذن مسبق، مع السماح بالاقتباس المحدود مع ذكر المصدر ورابطه.</li><li>يُمنع استخدام الموقع بأي طريقة تضر به أو بالمستخدمين الآخرين.</li><li>يحق لنا تعديل هذه الشروط في أي وقت، ويعني استمرارك في استخدام الموقع قبولك بالتعديلات.</li></ul>
<p>لأي استفسار: {contact}.</p>"""),
        "en": ("Terms of Use", """<p>Last updated: {date}</p>
<p>By using {site} you agree to the following terms:</p>
<ul><li>Tools and articles are provided for general information. We work to keep them accurate but do not guarantee they are error-free.</li><li>Results are not medical, financial, legal or religious advice; consult a qualified professional before making important decisions.</li><li>You may not copy and republish site content without permission; brief quotes with a link to the source are allowed.</li><li>You may not use the site in any way that harms it or other users.</li><li>We may change these terms at any time; continued use of the site means you accept the changes.</li></ul>
<p>Questions: {contact}.</p>"""),
    },
}
