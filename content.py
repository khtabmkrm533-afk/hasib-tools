# -*- coding: utf-8 -*-
# All site content (Arabic + English).
# New tools can be added as separate files in tools/ (each defining TOOL = {...}).
import os
import importlib.util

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
        "meta": "مجموعة أدوات وحاسبات عربية مجانية: حاسبة العمر، مؤشر كتلة الجسم، النسبة المئوية، تحويل التاريخ الهجري، حاسبة التمويل وأقساط المرابحة وعداد الكلمات.",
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
        "meta": "Free online tools: age calculator, BMI calculator, percentage calculator, Hijri date converter, Murabaha financing installment calculator and word counter.",
        "all_tools": "All Tools", "latest": "Guides & Tutorials", "why_t": "Why Hasib?",
        "why": "Hasib offers useful everyday tools that are simple and fast. Every calculation runs inside your browser, so your data is never sent to a server, and every tool comes with a guide explaining the method and formula with worked examples, so you understand the result instead of just reading it.",
        "how": "How to use", "read_guide": "Read the full guide", "related": "You may also like", "updated": "Last updated", "try": "Try the",
        "blog_h1": "Hasib Blog: Practical Guides", "blog_desc": "Simple step-by-step guides explaining everyday formulas and calculations with examples.",
        "nf": "Sorry, page not found.",
    },
}

HIJRI_MONTHS = {
    "ar": ["محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة", "رجب", "شعبان", "رمضان", "شوال", "ذو القعدة", "ذو الحجة"],
    "en": ["Muharram", "Safar", "Rabi al-Awwal", "Rabi al-Thani", "Jumada al-Awwal", "Jumada al-Thani", "Rajab", "Sha'ban", "Ramadan", "Shawwal", "Dhu al-Qadah", "Dhu al-Hijjah"],
}


def _months(l):
    return "".join('<option value="%d">%d - %s</option>' % (i + 1, i + 1, m) for i, m in enumerate(HIJRI_MONTHS[l]))


TOOLS = [
    # ------------------------------------------------------------------ AGE
    {
        "slug": "age-calculator", "icon": "🎂",
        "ar": {
            "name": "حاسبة العمر",
            "short": "احسب عمرك بالسنوات والأشهر والأيام بدقة.",
            "desc": "احسب عمرك بدقة بالسنوات والأشهر والأيام، واعرف عدد الأيام التي عشتها وكم بقي على عيد ميلادك القادم.",
            "form": '<form class="f"><label>تاريخ الميلاد<input type="date" id="dob" required></label><label>حساب العمر في تاريخ (اختياري)<input type="date" id="on"></label><button data-run="age">احسب العمر</button><div id="out" class="out" hidden></div></form>',
            "how": ["أدخل تاريخ ميلادك في الحقل الأول.", "اترك الحقل الثاني فارغاً لحساب عمرك اليوم، أو اختر أي تاريخ آخر.", "اضغط «احسب العمر» لتظهر النتيجة فوراً مع إجمالي الأشهر والأسابيع والأيام."],
            "guide_title": "كيف تحسب عمرك بالسنوات والأشهر والأيام؟ دليل شامل",
            "guide_desc": "شرح طريقة حساب العمر يدوياً وبالحاسبة مع مثال عملي واستخدامات حساب العمر الدقيق.",
            "guide": """<p>يبدو حساب العمر أمراً بسيطاً، لكن عندما تحتاج إلى العمر الدقيق بالسنوات والأشهر والأيام — مثلاً لتقديم أوراق رسمية أو التسجيل في مدرسة أو التقديم على وظيفة لها حد عمري — تصبح الدقة مهمة. في هذا الدليل نشرح كيف يُحسب العمر وكيف تستخدم حاسبة العمر للحصول على النتيجة في ثوانٍ.</p>
<h2>طريقة حساب العمر يدوياً</h2>
<ol><li>اطرح سنة الميلاد من السنة الحالية.</li><li>إذا لم يأتِ يوم ميلادك بعد هذا العام فاطرح سنة واحدة.</li><li>لحساب الأشهر: اطرح شهر الميلاد من الشهر الحالي، وأضف 12 إذا كانت النتيجة سالبة.</li><li>لحساب الأيام: اطرح يوم الميلاد من اليوم الحالي، وإذا كانت النتيجة سالبة فاستلف شهراً وأضف عدد أيام الشهر السابق.</li></ol>
<h2>مثال عملي</h2>
<p>شخص مولود في 20 أغسطس 1995 ويريد معرفة عمره في 10 مارس 2026. الفرق بين السنتين 31، لكن عيد ميلاده في أغسطس لم يأتِ بعد، فيصبح عمره 30 سنة. من 20 أغسطس إلى 20 فبراير تمر 6 أشهر، ومن 20 فبراير إلى 10 مارس تمر 18 يوماً (لأن فبراير 2026 يتكون من 28 يوماً). النتيجة: <strong>30 سنة و 6 أشهر و 18 يوماً</strong>.</p>
<h2>استخدامات حاسبة العمر</h2>
<ul><li>التأكد من شروط العمر في الوظائف والمنح الدراسية والمسابقات.</li><li>معرفة عمر الطفل بالأشهر لمتابعة التطعيمات ومراحل النمو.</li><li>حساب الفرق بين تاريخين لأي مناسبة أو مدة خدمة.</li><li>معرفة عدد الأيام المتبقية على عيد ميلادك القادم.</li></ul>
<h2>أسئلة شائعة</h2>
<h3>هل تحتسب الأداة السنوات الكبيسة؟</h3><p>نعم، تعتمد الحاسبة على التقويم الفعلي، لذلك تُحتسب السنوات الكبيسة واختلاف أطوال الأشهر تلقائياً.</p>
<h3>هل يمكن حساب العمر في تاريخ مستقبلي؟</h3><p>نعم، أدخل التاريخ الذي تريده في الحقل الاختياري وستعرف كم سيكون عمرك في ذلك اليوم.</p>
<h3>هل يتم حفظ تاريخ ميلادي؟</h3><p>لا. الحساب يتم داخل متصفحك فقط ولا يُرسَل أي شيء إلى خوادمنا.</p>""",
        },
        "en": {
            "name": "Age Calculator",
            "short": "Calculate your exact age in years, months and days.",
            "desc": "Calculate your exact age in years, months and days, see how many days you have lived and how long until your next birthday.",
            "form": '<form class="f"><label>Date of birth<input type="date" id="dob" required></label><label>Age at date (optional)<input type="date" id="on"></label><button data-run="age">Calculate age</button><div id="out" class="out" hidden></div></form>',
            "how": ["Enter your date of birth in the first field.", "Leave the second field empty to get your age today, or pick any other date.", "Press Calculate age to see the result with total months, weeks and days."],
            "guide_title": "How to Calculate Your Exact Age in Years, Months and Days",
            "guide_desc": "Learn how to calculate age by hand and with a calculator, with a worked example and common uses.",
            "guide": """<p>Working out your age sounds trivial, but when you need it precisely in years, months and days — for official paperwork, school enrollment or a job with an age limit — accuracy matters. This guide explains how age is calculated and how to get the answer in seconds with the age calculator.</p>
<h2>How to calculate age by hand</h2>
<ol><li>Subtract the birth year from the current year.</li><li>If your birthday has not happened yet this year, subtract one year.</li><li>Months: subtract the birth month from the current month and add 12 if the result is negative.</li><li>Days: subtract the birth day from the current day; if negative, borrow one month and add the number of days in the previous month.</li></ol>
<h2>Worked example</h2>
<p>Someone born on August 20, 1995 wants their age on March 10, 2026. The year difference is 31, but the August birthday has not arrived yet, so the age is 30 years. From August 20 to February 20 is 6 months, and from February 20 to March 10 is 18 days (February 2026 has 28 days). Result: <strong>30 years, 6 months and 18 days</strong>.</p>
<h2>Common uses</h2>
<ul><li>Checking age requirements for jobs, scholarships and competitions.</li><li>Tracking a baby's age in months for vaccinations and milestones.</li><li>Finding the time between two dates for any event or length of service.</li><li>Counting down the days to your next birthday.</li></ul>
<h2>FAQ</h2>
<h3>Does it handle leap years?</h3><p>Yes. The calculator uses the real calendar, so leap years and different month lengths are handled automatically.</p>
<h3>Can I calculate my age on a future date?</h3><p>Yes. Enter the date in the optional field to see how old you will be on that day.</p>
<h3>Is my birth date stored?</h3><p>No. The calculation happens only in your browser and nothing is sent to our servers.</p>""",
        },
    },
    # ------------------------------------------------------------------ BMI
    {
        "slug": "bmi-calculator", "icon": "⚖️",
        "ar": {
            "name": "حاسبة مؤشر كتلة الجسم BMI",
            "short": "اعرف إن كان وزنك مناسباً لطولك.",
            "desc": "احسب مؤشر كتلة الجسم (BMI) لمعرفة تصنيف وزنك ونطاق الوزن الصحي المناسب لطولك.",
            "form": '<form class="f"><label>الوزن (كغ)<input type="number" id="w" step="any" min="1" inputmode="decimal" placeholder="70"></label><label>الطول (سم)<input type="number" id="h" step="any" min="30" inputmode="decimal" placeholder="175"></label><button data-run="bmi">احسب</button><div id="out" class="out" hidden></div></form>',
            "how": ["أدخل وزنك بالكيلوغرام.", "أدخل طولك بالسنتيمتر.", "اضغط «احسب» لمعرفة مؤشر كتلة جسمك وتصنيفه ونطاق الوزن الصحي."],
            "guide_title": "مؤشر كتلة الجسم BMI: المعادلة والجدول وكيف تفهم نتيجتك",
            "guide_desc": "ما هو مؤشر كتلة الجسم، وكيف يُحسب، وما معنى كل تصنيف، ومتى لا يكون دقيقاً.",
            "guide": """<p>مؤشر كتلة الجسم (Body Mass Index) هو رقم بسيط يربط بين الوزن والطول، وتعتمده منظمة الصحة العالمية كمؤشر أولي لمعرفة ما إذا كان وزن الشخص البالغ ضمن النطاق الصحي.</p>
<h2>معادلة مؤشر كتلة الجسم</h2>
<p><strong>BMI = الوزن (كغ) ÷ (الطول بالمتر)²</strong></p>
<p>مثال: شخص وزنه 70 كغ وطوله 175 سم (1.75 م). مربع الطول = 3.0625، إذن BMI = 70 ÷ 3.0625 = <strong>22.9</strong>، وهو ضمن الوزن الطبيعي.</p>
<h2>جدول تصنيفات BMI للبالغين</h2>
<table><tr><th>المؤشر</th><th>التصنيف</th></tr><tr><td>أقل من 18.5</td><td>نقص في الوزن</td></tr><tr><td>18.5 – 24.9</td><td>وزن طبيعي</td></tr><tr><td>25 – 29.9</td><td>زيادة في الوزن</td></tr><tr><td>30 فأكثر</td><td>سمنة</td></tr></table>
<h2>متى لا يكون المؤشر دقيقاً؟</h2>
<ul><li><strong>الرياضيون وأصحاب العضلات:</strong> العضلات أثقل من الدهون، فقد يظهر المؤشر مرتفعاً رغم انخفاض نسبة الدهون.</li><li><strong>الأطفال والمراهقون:</strong> يُقيَّم المؤشر لهم بمنحنيات نمو خاصة حسب العمر والجنس.</li><li><strong>الحوامل وكبار السن:</strong> تتغير تركيبة الجسم فلا يكفي المؤشر وحده.</li></ul>
<h2>ماذا أفعل بعد معرفة النتيجة؟</h2>
<p>المؤشر أداة فحص أولية وليس تشخيصاً. إذا كانت نتيجتك خارج النطاق الطبيعي فاستشر طبيباً أو أخصائي تغذية لتقييم أدق يشمل محيط الخصر ونسبة الدهون والتحاليل.</p>
<p><em>تنبيه: المعلومات في هذه الصفحة للتثقيف العام ولا تغني عن استشارة الطبيب.</em></p>""",
        },
        "en": {
            "name": "BMI Calculator",
            "short": "Check whether your weight is healthy for your height.",
            "desc": "Calculate your Body Mass Index (BMI) to see your weight category and the healthy weight range for your height.",
            "form": '<form class="f"><label>Weight (kg)<input type="number" id="w" step="any" min="1" inputmode="decimal" placeholder="70"></label><label>Height (cm)<input type="number" id="h" step="any" min="30" inputmode="decimal" placeholder="175"></label><button data-run="bmi">Calculate</button><div id="out" class="out" hidden></div></form>',
            "how": ["Enter your weight in kilograms.", "Enter your height in centimeters.", "Press Calculate to see your BMI, category and healthy weight range."],
            "guide_title": "BMI Explained: Formula, Chart and What Your Result Means",
            "guide_desc": "What Body Mass Index is, how it is calculated, what each category means and when it is not accurate.",
            "guide": """<p>Body Mass Index (BMI) is a simple number that relates weight to height. The World Health Organization uses it as a first screening tool to see whether an adult's weight falls in a healthy range.</p>
<h2>The BMI formula</h2>
<p><strong>BMI = weight (kg) ÷ height (m)²</strong></p>
<p>Example: a person weighing 70 kg who is 175 cm (1.75 m) tall. Height squared = 3.0625, so BMI = 70 ÷ 3.0625 = <strong>22.9</strong>, which is in the normal range.</p>
<h2>BMI chart for adults</h2>
<table><tr><th>BMI</th><th>Category</th></tr><tr><td>Below 18.5</td><td>Underweight</td></tr><tr><td>18.5 – 24.9</td><td>Normal weight</td></tr><tr><td>25 – 29.9</td><td>Overweight</td></tr><tr><td>30 and above</td><td>Obesity</td></tr></table>
<h2>When BMI is not accurate</h2>
<ul><li><strong>Athletes and muscular people:</strong> muscle is denser than fat, so BMI can look high even with low body fat.</li><li><strong>Children and teens:</strong> they are assessed with age- and sex-specific growth charts.</li><li><strong>Pregnant women and older adults:</strong> body composition changes, so BMI alone is not enough.</li></ul>
<h2>What to do with your result</h2>
<p>BMI is a screening tool, not a diagnosis. If your result is outside the normal range, talk to a doctor or dietitian for a fuller assessment including waist size, body fat and lab tests.</p>
<p><em>Disclaimer: this page is for general information and is not a substitute for medical advice.</em></p>""",
        },
    },
    # ------------------------------------------------------------------ PERCENT
    {
        "slug": "percentage-calculator", "icon": "➗",
        "ar": {
            "name": "حاسبة النسبة المئوية",
            "short": "احسب النسب والخصومات ونسبة الزيادة والنقص.",
            "desc": "حاسبة نسبة مئوية شاملة: احسب نسبة من رقم، ونسبة رقم إلى آخر، ونسبة الزيادة أو النقص بين قيمتين.",
            "form": '<form class="f"><h3>كم يساوي X% من Y؟</h3><div class="row3"><label>النسبة %<input type="number" id="p1a" step="any" placeholder="25"></label><label>من الرقم<input type="number" id="p1b" step="any" placeholder="200"></label><button data-run="p1">احسب</button></div><div id="out1" class="out" hidden></div></form>'
                    '<form class="f"><h3>X يمثل كم بالمئة من Y؟</h3><div class="row3"><label>القيمة<input type="number" id="p2a" step="any" placeholder="45"></label><label>من الإجمالي<input type="number" id="p2b" step="any" placeholder="60"></label><button data-run="p2">احسب</button></div><div id="out2" class="out" hidden></div></form>'
                    '<form class="f"><h3>نسبة التغيّر (زيادة أو نقص)</h3><div class="row3"><label>القيمة القديمة<input type="number" id="p3a" step="any" placeholder="5000"></label><label>القيمة الجديدة<input type="number" id="p3b" step="any" placeholder="5500"></label><button data-run="p3">احسب</button></div><div id="out3" class="out" hidden></div></form>',
            "how": ["اختر نوع الحساب المناسب من الأقسام الثلاثة.", "أدخل القيمتين المطلوبتين.", "اضغط «احسب» أسفل القسم نفسه لتظهر النتيجة."],
            "guide_title": "كيف تحسب النسبة المئوية؟ 3 معادلات تحتاجها يومياً",
            "guide_desc": "شرح مبسط لحساب النسبة المئوية والخصم ونسبة النجاح ونسبة الزيادة مع أمثلة.",
            "guide": """<p>النسبة المئوية تعني «جزءاً من مئة»، ونستخدمها يومياً في الخصومات والدرجات والرواتب والضرائب. إليك المعادلات الثلاث الأكثر استخداماً.</p>
<h2>1. كم يساوي X% من رقم؟</h2>
<p><strong>النتيجة = (النسبة ÷ 100) × الرقم</strong></p>
<p>مثال الخصم: قميص سعره 200 وعليه خصم 25%. قيمة الخصم = 0.25 × 200 = 50، فيصبح السعر بعد الخصم <strong>150</strong>.</p>
<h2>2. الرقم X يمثل كم بالمئة من Y؟</h2>
<p><strong>النسبة = (X ÷ Y) × 100</strong></p>
<p>مثال الدرجات: طالب حصل على 45 من 60. النسبة = (45 ÷ 60) × 100 = <strong>75%</strong>.</p>
<h2>3. نسبة الزيادة أو النقص</h2>
<p><strong>نسبة التغير = ((الجديد − القديم) ÷ القديم) × 100</strong></p>
<p>مثال الراتب: ارتفع الراتب من 5000 إلى 5500. التغير = (500 ÷ 5000) × 100 = <strong>زيادة 10%</strong>. وإذا كانت النتيجة سالبة فهي نسبة انخفاض.</p>
<h2>أخطاء شائعة</h2>
<ul><li><strong>الخصم المزدوج لا يُجمع:</strong> خصم 20% ثم 10% لا يساوي 30%، بل 28% لأن الخصم الثاني يُحسب من السعر الجديد.</li><li><strong>الزيادة ثم النقص بالنسبة نفسها لا تُرجعك للبداية:</strong> 100 + 10% = 110، ثم 110 − 10% = 99.</li></ul>""",
        },
        "en": {
            "name": "Percentage Calculator",
            "short": "Work out percentages, discounts and percent change.",
            "desc": "All-in-one percentage calculator: find a percent of a number, what percent one number is of another, and the percentage increase or decrease.",
            "form": '<form class="f"><h3>What is X% of Y?</h3><div class="row3"><label>Percent %<input type="number" id="p1a" step="any" placeholder="25"></label><label>Of number<input type="number" id="p1b" step="any" placeholder="200"></label><button data-run="p1">Calculate</button></div><div id="out1" class="out" hidden></div></form>'
                    '<form class="f"><h3>X is what percent of Y?</h3><div class="row3"><label>Value<input type="number" id="p2a" step="any" placeholder="45"></label><label>Of total<input type="number" id="p2b" step="any" placeholder="60"></label><button data-run="p2">Calculate</button></div><div id="out2" class="out" hidden></div></form>'
                    '<form class="f"><h3>Percentage change (increase or decrease)</h3><div class="row3"><label>Old value<input type="number" id="p3a" step="any" placeholder="5000"></label><label>New value<input type="number" id="p3b" step="any" placeholder="5500"></label><button data-run="p3">Calculate</button></div><div id="out3" class="out" hidden></div></form>',
            "how": ["Pick the calculation you need from the three sections.", "Enter the two values.", "Press Calculate under that section to see the answer."],
            "guide_title": "How to Calculate Percentages: 3 Formulas You Use Every Day",
            "guide_desc": "A simple guide to percentages, discounts, grade percentages and percent change with examples.",
            "guide": """<p>Percent means "per hundred". We use percentages every day for discounts, grades, salaries and taxes. Here are the three formulas you need most.</p>
<h2>1. What is X% of a number?</h2>
<p><strong>Result = (percent ÷ 100) × number</strong></p>
<p>Discount example: a shirt costs 200 with a 25% discount. Discount = 0.25 × 200 = 50, so the sale price is <strong>150</strong>.</p>
<h2>2. X is what percent of Y?</h2>
<p><strong>Percent = (X ÷ Y) × 100</strong></p>
<p>Grade example: a student scored 45 out of 60. Percent = (45 ÷ 60) × 100 = <strong>75%</strong>.</p>
<h2>3. Percentage increase or decrease</h2>
<p><strong>Change = ((new − old) ÷ old) × 100</strong></p>
<p>Salary example: pay rose from 5,000 to 5,500. Change = (500 ÷ 5,000) × 100 = <strong>10% increase</strong>. A negative result means a decrease.</p>
<h2>Common mistakes</h2>
<ul><li><strong>Stacked discounts don't add up:</strong> 20% off then 10% off is not 30% but 28%, because the second discount applies to the reduced price.</li><li><strong>Up then down by the same percent doesn't return to the start:</strong> 100 + 10% = 110, then 110 − 10% = 99.</li></ul>""",
        },
    },
    # ------------------------------------------------------------------ HIJRI
    {
        "slug": "hijri-date-converter", "icon": "🌙",
        "ar": {
            "name": "تحويل التاريخ من ميلادي إلى هجري والعكس",
            "short": "حوّل التاريخ بين الهجري والميلادي بتقويم أم القرى.",
            "desc": "محول التاريخ الهجري والميلادي: حوّل أي تاريخ من الميلادي إلى الهجري أو العكس بدقة حسب تقويم أم القرى.",
            "form": '<form class="f"><h3>من ميلادي إلى هجري</h3><label>التاريخ الميلادي<input type="date" id="gdate"></label><button data-run="g2h">حوّل إلى هجري</button><div id="out1" class="out" hidden></div></form>'
                    '<form class="f"><h3>من هجري إلى ميلادي</h3><div class="row3"><label>اليوم<input type="number" id="hd" min="1" max="30" placeholder="1"></label><label>الشهر<select id="hm">' + _months("ar") + '</select></label><label>السنة<input type="number" id="hy" min="1300" max="1600" placeholder="1448"></label></div><button data-run="h2g">حوّل إلى ميلادي</button><div id="out2" class="out" hidden></div></form>',
            "how": ["للتحويل إلى الهجري: اختر التاريخ الميلادي ثم اضغط «حوّل إلى هجري».", "للتحويل إلى الميلادي: أدخل اليوم والشهر والسنة الهجرية.", "اضغط «حوّل إلى ميلادي» لتظهر النتيجة مع اسم اليوم."],
            "guide_title": "الفرق بين التقويم الهجري والميلادي وكيف تحوّل بينهما",
            "guide_desc": "شرح التقويم الهجري وتقويم أم القرى، ومعادلة تقريبية للتحويل بين السنوات الهجرية والميلادية.",
            "guide": """<p>يعتمد التقويم الهجري على دورة القمر، بينما يعتمد التقويم الميلادي على دورة الشمس، ولهذا لا يتطابق التقويمان وتتغير مواعيد رمضان والأعياد كل عام ميلادي.</p>
<h2>الفرق بين التقويمين</h2>
<ul><li><strong>السنة الهجرية:</strong> 12 شهراً قمرياً، كل شهر 29 أو 30 يوماً، ومجموعها 354 أو 355 يوماً.</li><li><strong>السنة الميلادية:</strong> 365 يوماً، أو 366 في السنة الكبيسة.</li><li>الفرق نحو <strong>11 يوماً سنوياً</strong>، لذلك يأتي رمضان مبكراً بنحو 11 يوماً كل عام.</li></ul>
<h2>ما هو تقويم أم القرى؟</h2>
<p>هو التقويم الهجري الرسمي المعتمد في المملكة العربية السعودية، ويقوم على حسابات فلكية مسبقة. وتستخدمه أداتنا لأنه الأكثر انتشاراً في المعاملات الرسمية. قد يختلف التاريخ بيوم واحد عن دول تعتمد على رؤية الهلال، وهذا أمر طبيعي.</p>
<h2>معادلة تقريبية لتحويل السنوات</h2>
<p><strong>السنة الهجرية ≈ (السنة الميلادية − 622) × 33 ÷ 32</strong></p>
<p>مثال: (2026 − 622) × 33 ÷ 32 ≈ 1447.9، وبالفعل يمتد عام 2026 على السنتين 1447 و 1448 هـ.</p>
<p><strong>السنة الميلادية ≈ (السنة الهجرية × 32 ÷ 33) + 622</strong></p>
<p>هذه المعادلات تعطي السنة فقط، أما لمعرفة اليوم والشهر بدقة فاستخدم أداة التحويل.</p>
<h2>الأشهر الهجرية بالترتيب</h2>
<p>محرم، صفر، ربيع الأول، ربيع الآخر، جمادى الأولى، جمادى الآخرة، رجب، شعبان، رمضان، شوال، ذو القعدة، ذو الحجة.</p>""",
        },
        "en": {
            "name": "Hijri Date Converter (Gregorian ⇄ Hijri)",
            "short": "Convert dates between Hijri and Gregorian (Umm al-Qura).",
            "desc": "Convert any date from Gregorian to Hijri or from Hijri to Gregorian accurately using the Umm al-Qura calendar.",
            "form": '<form class="f"><h3>Gregorian to Hijri</h3><label>Gregorian date<input type="date" id="gdate"></label><button data-run="g2h">Convert to Hijri</button><div id="out1" class="out" hidden></div></form>'
                    '<form class="f"><h3>Hijri to Gregorian</h3><div class="row3"><label>Day<input type="number" id="hd" min="1" max="30" placeholder="1"></label><label>Month<select id="hm">' + _months("en") + '</select></label><label>Year<input type="number" id="hy" min="1300" max="1600" placeholder="1448"></label></div><button data-run="h2g">Convert to Gregorian</button><div id="out2" class="out" hidden></div></form>',
            "how": ["To get the Hijri date: pick a Gregorian date and press Convert to Hijri.", "To get the Gregorian date: enter the Hijri day, month and year.", "Press Convert to Gregorian to see the date and weekday."],
            "guide_title": "Hijri vs Gregorian Calendar: Differences and How to Convert",
            "guide_desc": "Understand the Islamic Hijri calendar and Umm al-Qura, plus a quick formula to convert years between Hijri and Gregorian.",
            "guide": """<p>The Hijri (Islamic) calendar follows the moon, while the Gregorian calendar follows the sun. That is why the two never line up and why Ramadan and Eid move every Gregorian year.</p>
<h2>Key differences</h2>
<ul><li><strong>Hijri year:</strong> 12 lunar months of 29 or 30 days, totaling 354 or 355 days.</li><li><strong>Gregorian year:</strong> 365 days, or 366 in a leap year.</li><li>The gap is about <strong>11 days per year</strong>, so Ramadan starts roughly 11 days earlier each year.</li></ul>
<h2>What is the Umm al-Qura calendar?</h2>
<p>It is the official Hijri calendar of Saudi Arabia, based on pre-computed astronomical rules. Our converter uses it because it is the most widely used for official purposes. Dates may differ by one day from countries that rely on moon sighting, which is normal.</p>
<h2>Quick formula to convert years</h2>
<p><strong>Hijri year ≈ (Gregorian year − 622) × 33 ÷ 32</strong></p>
<p>Example: (2026 − 622) × 33 ÷ 32 ≈ 1447.9, and indeed 2026 spans the Hijri years 1447 and 1448 AH.</p>
<p><strong>Gregorian year ≈ (Hijri year × 32 ÷ 33) + 622</strong></p>
<p>These formulas only give the year. For the exact day and month, use the converter above.</p>
<h2>Hijri months in order</h2>
<p>Muharram, Safar, Rabi al-Awwal, Rabi al-Thani, Jumada al-Awwal, Jumada al-Thani, Rajab, Sha'ban, Ramadan, Shawwal, Dhu al-Qadah, Dhu al-Hijjah.</p>""",
        },
    },
    # ------------------------------------------------------------------ FINANCING (MURABAHA)
    {
        "slug": "financing-calculator", "icon": "🏦",
        "ar": {
            "name": "حاسبة التمويل والقسط الشهري",
            "short": "احسب أقساط الشراء بالتقسيط والمرابحة ومبلغ الربح.",
            "desc": "احسب القسط الشهري لتمويل المرابحة والشراء بالتقسيط لسيارة أو عقار أو جهاز، واعرف مبلغ الربح وسعر البيع المؤجل والمعدل السنوي المكافئ.",
            "form": '<form class="f"><label>سعر السلعة (السيارة أو العقار أو الجهاز)<input type="number" id="la" step="any" min="1" inputmode="decimal" placeholder="100000"></label><label>الدفعة الأولى (اختياري)<input type="number" id="ld" step="any" min="0" inputmode="decimal" placeholder="20000"></label><label>نسبة الربح السنوية %<input type="number" id="lr" step="any" min="0" inputmode="decimal" placeholder="4"></label><label>مدة التمويل (سنوات)<input type="number" id="ly" step="any" min="0.1" inputmode="decimal" placeholder="5"></label><button data-run="murabaha">احسب القسط</button><div id="out" class="out" hidden></div></form>',
            "how": ["أدخل سعر السلعة التي تريد شراءها والدفعة الأولى إن وجدت.", "أدخل نسبة الربح السنوية التي تعرضها جهة التمويل ومدة السداد بالسنوات.", "اضغط «احسب القسط» لمعرفة القسط الشهري وإجمالي الربح وسعر البيع المؤجل والمعدل السنوي المكافئ."],
            "guide_title": "كيف تحسب أقساط المرابحة والشراء بالتقسيط؟ المعادلة مع مثال عملي",
            "guide_desc": "شرح طريقة حساب قسط المرابحة الشهري ومبلغ الربح وسعر البيع المؤجل، والضوابط العامة للمرابحة، والفرق بين نسبة الربح المعلنة والمعدل السنوي الفعلي.",
            "guide": """<p>المرابحة من أشهر صيغ التمويل الإسلامي، وتُستخدم في شراء السيارات والعقارات والأجهزة بالتقسيط. في هذا الدليل نشرح فكرتها وطريقة حساب القسط الشهري خطوة بخطوة، حتى تعرف بدقة كم ستدفع قبل التوقيع.</p>
<h2>ما هي المرابحة؟</h2>
<p>المرابحة (المرابحة للآمر بالشراء) هي أن تشتري جهةُ التمويل السلعةَ التي تريدها وتتملّكها أولاً، ثم تبيعها لك بسعر يساوي تكلفتها مضافاً إليه ربح معلوم متفق عليه، وتسدّد الثمن على أقساط. الفرق الجوهري عن القرض الربوي أن العقد عقد بيع لسلعة حقيقية وليس إقراضاً للنقود بفائدة، وأن الثمن يُحدَّد مرة واحدة عند العقد ولا يزيد بعد ذلك.</p>
<h2>طريقة حساب قسط المرابحة</h2>
<ol><li><strong>المبلغ المموَّل</strong> = سعر السلعة − الدفعة الأولى</li><li><strong>مبلغ الربح</strong> = المبلغ المموَّل × نسبة الربح السنوية × عدد السنوات</li><li><strong>سعر البيع المؤجل</strong> = المبلغ المموَّل + مبلغ الربح</li><li><strong>القسط الشهري</strong> = سعر البيع المؤجل ÷ عدد الأشهر</li></ol>
<h2>مثال عملي</h2>
<p>تريد شراء سيارة سعرها 100,000 بدفعة أولى 20,000، ونسبة ربح 4% سنوياً لمدة 5 سنوات:</p>
<ul><li>المبلغ المموَّل = 100,000 − 20,000 = <strong>80,000</strong></li><li>الربح = 80,000 × 4% × 5 = <strong>16,000</strong></li><li>سعر البيع المؤجل = 80,000 + 16,000 = <strong>96,000</strong></li><li>القسط الشهري = 96,000 ÷ 60 شهراً = <strong>1,600</strong></li><li>إجمالي ما تدفعه مع الدفعة الأولى = <strong>116,000</strong></li></ul>
<h2>لماذا نسبة 4% ليست 4% فعلياً؟</h2>
<p>نسبة الربح في المرابحة تُحسب عادةً على <strong>كامل المبلغ المموَّل طوال المدة</strong> (نسبة ثابتة)، مع أنك تسدّد جزءاً منه كل شهر. لذلك تكون التكلفة الفعلية أعلى من النسبة المعلنة: في المثال السابق يعادل الربحُ معدلاً سنوياً مكافئاً (APR) قدره نحو <strong>7.4%</strong>. تعرض الحاسبة هذا المعدل تلقائياً حتى تقارن بين العروض بإنصاف، وهو المعدل الذي تلزم كثير من الجهات الرقابية جهاتِ التمويل بالإفصاح عنه.</p>
<h2>ضوابط عامة للمرابحة ينبغي الانتباه لها</h2>
<ul><li>أن تتملّك جهة التمويل السلعة وتقبضها فعلياً قبل بيعها لك.</li><li>أن يكون الثمن ومبلغ الربح معلومَين ومحدَّدَين عند توقيع العقد.</li><li>ألّا يُزاد الثمن بسبب التأخر في السداد؛ وكثير من المصارف الإسلامية تصرف غرامات التأخير في وجوه الخير بدل أن تكون ربحاً لها.</li><li>أن تكون السلعة مباحة وموصوفة وصفاً نافياً للجهالة.</li><li>عند السداد المبكر تمنح بعض الجهات خصماً من الربح المتبقي، فاسأل عن ذلك قبل التوقيع.</li></ul>
<h2>نصائح لتقليل تكلفة التمويل</h2>
<ul><li>اختر أقصر مدة تستطيع تحمّل قسطها؛ فالربح يزيد مع كل سنة إضافية.</li><li>زد الدفعة الأولى إن أمكن لأن الربح يُحسب على المبلغ المموَّل فقط.</li><li>قارن العروض بالمعدل السنوي المكافئ (APR) لا بالنسبة المعلنة فقط.</li><li>اسأل عن الرسوم الإدارية والتأمين (التكافلي) لأنها لا تظهر عادةً في نسبة الربح.</li></ul>
<p><em>تنبيه: النتائج تقديرية وللاسترشاد فقط، ولا تُعد فتوى شرعية أو استشارة مالية. القسط النهائي تحدده شروط العقد، وللتحقق من الجانب الشرعي راجع الهيئة الشرعية لجهة التمويل أو أهل العلم.</em></p>""",
        },
        "en": {
            "name": "Financing & Installment Calculator (Murabaha)",
            "short": "Work out Murabaha and installment-purchase payments and profit.",
            "desc": "Calculate the monthly installment for Murabaha (Islamic) financing or buying in installments for a car, home or device, with total profit, deferred sale price and equivalent APR.",
            "form": '<form class="f"><label>Item price (car, property or device)<input type="number" id="la" step="any" min="1" inputmode="decimal" placeholder="100000"></label><label>Down payment (optional)<input type="number" id="ld" step="any" min="0" inputmode="decimal" placeholder="20000"></label><label>Annual profit rate %<input type="number" id="lr" step="any" min="0" inputmode="decimal" placeholder="4"></label><label>Financing term (years)<input type="number" id="ly" step="any" min="0.1" inputmode="decimal" placeholder="5"></label><button data-run="murabaha">Calculate installment</button><div id="out" class="out" hidden></div></form>',
            "how": ["Enter the price of the item you want to buy and any down payment.", "Enter the annual profit rate offered by the financier and the term in years.", "Press Calculate installment to see the monthly installment, total profit, deferred sale price and equivalent APR."],
            "guide_title": "How to Calculate Murabaha and Installment-Purchase Payments: Formula and Example",
            "guide_desc": "How Murabaha monthly installments, profit and deferred sale price are calculated, the general rules of Murabaha, and why the quoted profit rate differs from the APR.",
            "guide": """<p>Murabaha is one of the most common forms of Islamic financing, used to buy cars, homes and devices in installments. This guide explains how it works and how the monthly installment is calculated step by step, so you know exactly what you will pay before signing.</p>
<h2>What is Murabaha?</h2>
<p>In Murabaha (cost-plus sale), the financier first buys and takes ownership of the item you want, then sells it to you at its cost plus a known, agreed profit, which you pay in installments. The key difference from an interest-based loan is that the contract is a sale of a real asset rather than lending money for interest, and the price is fixed once at signing and does not increase afterwards.</p>
<h2>How the Murabaha installment is calculated</h2>
<ol><li><strong>Amount financed</strong> = item price − down payment</li><li><strong>Profit</strong> = amount financed × annual profit rate × number of years</li><li><strong>Deferred sale price</strong> = amount financed + profit</li><li><strong>Monthly installment</strong> = deferred sale price ÷ number of months</li></ol>
<h2>Worked example</h2>
<p>You want a car priced at 100,000 with a 20,000 down payment, at a 4% annual profit rate over 5 years:</p>
<ul><li>Amount financed = 100,000 − 20,000 = <strong>80,000</strong></li><li>Profit = 80,000 × 4% × 5 = <strong>16,000</strong></li><li>Deferred sale price = 80,000 + 16,000 = <strong>96,000</strong></li><li>Monthly installment = 96,000 ÷ 60 = <strong>1,600</strong></li><li>Total you pay including the down payment = <strong>116,000</strong></li></ul>
<h2>Why 4% is not really 4%</h2>
<p>The Murabaha profit rate is usually charged on the <strong>full financed amount for the whole term</strong> (a flat rate), even though you repay part of it every month. So the real cost is higher than the quoted rate: in the example above, the profit is equivalent to an annual percentage rate (APR) of about <strong>7.4%</strong>. The calculator shows this equivalent rate automatically so you can compare offers fairly; many regulators require financiers to disclose it.</p>
<h2>General Murabaha rules to look out for</h2>
<ul><li>The financier must own and actually take possession of the item before selling it to you.</li><li>The price and profit must be known and fixed when the contract is signed.</li><li>The price must not increase because of late payment; many Islamic banks donate late-payment charges to charity instead of keeping them as profit.</li><li>The item must be permissible and clearly described.</li><li>For early settlement, some financiers grant a rebate on the remaining profit — ask before signing.</li></ul>
<h2>Tips to lower your financing cost</h2>
<ul><li>Choose the shortest term you can afford; profit grows with every extra year.</li><li>Increase the down payment if you can, because profit is charged only on the financed amount.</li><li>Compare offers by APR, not just the quoted profit rate.</li><li>Ask about admin fees and (takaful) insurance, which are usually not included in the profit rate.</li></ul>
<p><em>Note: results are estimates for guidance only and are not a religious ruling (fatwa) or financial advice. The final installment depends on the contract terms; for Sharia questions, consult the financier's Sharia board or a qualified scholar.</em></p>""",
        },
    },
    # ------------------------------------------------------------------ WORDS
    {
        "slug": "word-counter", "icon": "📝",
        "ar": {
            "name": "عداد الكلمات والأحرف",
            "short": "احسب عدد الكلمات والأحرف والجمل في أي نص.",
            "desc": "عداد كلمات مجاني يحسب عدد الكلمات والأحرف والجمل والفقرات ووقت القراءة فوراً أثناء الكتابة.",
            "form": '<form class="f"><label>اكتب أو الصق النص هنا<textarea id="txt" placeholder="ابدأ الكتابة..."></textarea></label><div id="out" class="out"></div></form>',
            "how": ["اكتب النص أو الصقه في المربع.", "تتحدث النتائج تلقائياً مع كل حرف تكتبه.", "راجع عدد الكلمات والأحرف والجمل ووقت القراءة التقريبي."],
            "guide_title": "لماذا تحتاج إلى عدّ الكلمات؟ حدود المقالات والمنصات ونصائح للكتابة",
            "guide_desc": "دليل عملي لعدد الكلمات المناسب للمقالات والأبحاث وحدود الأحرف في منصات التواصل ومحركات البحث.",
            "guide": """<p>سواء كنت طالباً يكتب بحثاً بحد أدنى من الكلمات، أو كاتب محتوى يستهدف محركات البحث، أو تنشر على منصات التواصل ذات الحدود الصارمة، فمعرفة عدد الكلمات والأحرف توفر عليك الوقت والجهد.</p>
<h2>حدود الأحرف في أشهر المنصات</h2>
<table><tr><th>المنصة</th><th>الحد التقريبي</th></tr><tr><td>X (تويتر) — الحساب المجاني</td><td>280 حرفاً</td></tr><tr><td>عنوان الصفحة في نتائج Google</td><td>نحو 60 حرفاً</td></tr><tr><td>وصف الصفحة (Meta Description)</td><td>نحو 155 حرفاً</td></tr><tr><td>عنوان فيديو YouTube</td><td>100 حرف</td></tr><tr><td>النبذة في Instagram</td><td>150 حرفاً</td></tr></table>
<h2>كم كلمة يحتاج المقال؟</h2>
<ul><li><strong>خبر أو تحديث قصير:</strong> 300 – 600 كلمة.</li><li><strong>مقال مدونة اعتيادي:</strong> 800 – 1,500 كلمة.</li><li><strong>دليل شامل:</strong> 2,000 كلمة فأكثر.</li></ul>
<p>الأهم من الطول هو أن يجيب المحتوى عن سؤال القارئ بوضوح؛ فمحركات البحث تكافئ الفائدة لا عدد الكلمات.</p>
<h2>كيف يُحسب وقت القراءة؟</h2>
<p>يقرأ الشخص العادي بين 200 و 250 كلمة في الدقيقة. نقسم عدد الكلمات على 200 لنعطيك تقديراً مريحاً، فمقال من 1,000 كلمة يُقرأ في نحو 5 دقائق.</p>
<h2>نصائح للكتابة الواضحة</h2>
<ul><li>اجعل الجملة الواحدة أقل من 25 كلمة قدر الإمكان.</li><li>قسّم النص إلى فقرات قصيرة من 3 إلى 4 جمل.</li><li>استخدم عناوين فرعية وقوائم لتسهيل القراءة من الجوال.</li></ul>""",
        },
        "en": {
            "name": "Word & Character Counter",
            "short": "Count words, characters and sentences in any text.",
            "desc": "Free word counter that instantly counts words, characters, sentences, paragraphs and reading time as you type.",
            "form": '<form class="f"><label>Type or paste your text<textarea id="txt" placeholder="Start typing..."></textarea></label><div id="out" class="out"></div></form>',
            "how": ["Type or paste your text into the box.", "Results update automatically as you type.", "Check words, characters, sentences and estimated reading time."],
            "guide_title": "Why Word Count Matters: Article Lengths, Platform Limits and Writing Tips",
            "guide_desc": "A practical guide to ideal article lengths, social media and SEO character limits, and reading time.",
            "guide": """<p>Whether you are a student with a minimum word count, a content writer targeting search engines, or posting on social platforms with strict limits, knowing your word and character count saves time and effort.</p>
<h2>Character limits on popular platforms</h2>
<table><tr><th>Platform</th><th>Approx. limit</th></tr><tr><td>X (Twitter) free account</td><td>280 characters</td></tr><tr><td>Google search result title</td><td>about 60 characters</td></tr><tr><td>Meta description</td><td>about 155 characters</td></tr><tr><td>YouTube video title</td><td>100 characters</td></tr><tr><td>Instagram bio</td><td>150 characters</td></tr></table>
<h2>How long should an article be?</h2>
<ul><li><strong>News or short update:</strong> 300 – 600 words.</li><li><strong>Standard blog post:</strong> 800 – 1,500 words.</li><li><strong>In-depth guide:</strong> 2,000+ words.</li></ul>
<p>More important than length is answering the reader's question clearly; search engines reward usefulness, not word count.</p>
<h2>How reading time is estimated</h2>
<p>The average adult reads 200–250 words per minute. We divide the word count by 200 for a comfortable estimate, so a 1,000-word article takes about 5 minutes.</p>
<h2>Tips for clear writing</h2>
<ul><li>Keep sentences under about 25 words.</li><li>Use short paragraphs of 3–4 sentences.</li><li>Use subheadings and lists so the text is easy to scan on mobile.</li></ul>""",
        },
    },
]


# Extra tools: any tools/*.py file defining TOOL = {...} is appended automatically.
_tools_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools")
if os.path.isdir(_tools_dir):
    for _f in sorted(os.listdir(_tools_dir)):
        if _f.endswith(".py") and not _f.startswith("_"):
            _spec = importlib.util.spec_from_file_location("tool_" + _f[:-3], os.path.join(_tools_dir, _f))
            _mod = importlib.util.module_from_spec(_spec)
            _spec.loader.exec_module(_mod)
            TOOLS.append(_mod.TOOL)


# --------------------------------------------------------------- STATIC PAGES
PAGES = {
    "about": {
        "ar": ("من نحن", """<p>{site} موقع مجاني يقدّم أدوات وحاسبات يومية باللغتين العربية والإنجليزية، مثل حاسبة العمر ومؤشر كتلة الجسم والنسبة المئوية وتحويل التاريخ الهجري وحاسبة التمويل وأقساط المرابحة وعداد الكلمات.</p>
<h2>رسالتنا</h2><p>أن نوفر أدوات دقيقة وسهلة الاستخدام، تعمل بسرعة على الجوال والحاسوب دون تسجيل، مع شرح واضح للمعادلات المستخدمة حتى يثق المستخدم بالنتيجة ويفهمها.</p>
<h2>كيف نعمل؟</h2><p>جميع الحسابات تتم داخل متصفحك، ولا نحفظ البيانات التي تدخلها. نراجع الأدوات والمقالات باستمرار ونضيف أدوات جديدة بناءً على احتياجات الزوار، ونحرص في الأدوات المالية على الصيغ المتوافقة مع أحكام الشريعة الإسلامية.</p>
<p>لديك اقتراح أو لاحظت خطأ؟ تواصل معنا عبر {contact}.</p>"""),
        "en": ("About Us", """<p>{site} is a free website offering everyday tools and calculators in Arabic and English, including an age calculator, BMI calculator, percentage calculator, Hijri date converter, Murabaha financing and installment calculator, and word counter.</p>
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
<h2>البيانات التي تدخلها في الأدوات</h2><p>تتم جميع الحسابات داخل متصفحك، ولا نرسل أو نحفظ القيم التي تدخلها (مثل تاريخ الميلاد أو الوزن أو النصوص).</p>
<h2>ملفات تعريف الارتباط (Cookies)</h2><p>قد يستخدم الموقع ملفات تعريف الارتباط لتحسين التجربة وقياس الزيارات وعرض الإعلانات. يمكنك تعطيلها من إعدادات متصفحك.</p>
<h2>إعلانات Google</h2><ul><li>تستخدم الجهات الخارجية، بما في ذلك Google، ملفات تعريف الارتباط لعرض الإعلانات بناءً على زيارات المستخدم السابقة لهذا الموقع أو لمواقع أخرى.</li><li>يتيح استخدام Google لملفات تعريف ارتباط الإعلانات لها ولشركائها عرض إعلانات للمستخدمين بناءً على زياراتهم لهذا الموقع و/أو مواقع أخرى على الإنترنت.</li><li>يمكن للمستخدمين إيقاف الإعلانات المخصصة من خلال <a href="https://adssettings.google.com" rel="nofollow">إعدادات الإعلانات</a>، أو إيقاف ملفات تعريف الارتباط لدى الجهات الخارجية عبر زيارة <a href="https://www.aboutads.info" rel="nofollow">aboutads.info</a>.</li></ul>
<h2>التحليلات</h2><p>قد نستخدم أدوات تحليل مثل Google Analytics أو Cloudflare Web Analytics لفهم عدد الزيارات ومصادرها بشكل إجمالي ومجهول الهوية.</p>
<h2>الروابط الخارجية</h2><p>قد يحتوي الموقع على روابط لمواقع أخرى، ولسنا مسؤولين عن سياسات الخصوصية الخاصة بها.</p>
<h2>خصوصية الأطفال</h2><p>لا نجمع عن قصد أي معلومات شخصية من الأطفال دون 13 عاماً.</p>
<h2>التعديلات والتواصل</h2><p>قد نحدّث هذه السياسة من وقت لآخر. لأي استفسار تواصل معنا عبر {contact}.</p>"""),
        "en": ("Privacy Policy", """<p>Last updated: {date}</p>
<p>This policy explains how {site} handles visitor information.</p>
<h2>Data you enter in our tools</h2><p>All calculations run in your browser. We do not send or store the values you enter (such as birth dates, weight or text).</p>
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
