# -*- coding: utf-8 -*-
TOOL = {
    "slug": "pregnancy-calculator", "icon": "🤰",
    "ar": {
        "name": "حاسبة الحمل وموعد الولادة",
        "short": "اعرفي موعد الولادة المتوقع وعمر الحمل بالأسابيع.",
        "desc": "حاسبة الحمل: احسبي موعد الولادة المتوقع وعمر الحمل بالأسابيع والأيام والثلث الحالي من تاريخ آخر دورة شهرية.",
        "form": '<form class="f"><label>أول يوم في آخر دورة شهرية<input type="date" id="pl"></label><label>متوسط طول الدورة بالأيام (عادةً 28)<input type="number" id="pc" min="20" max="45" step="1" inputmode="numeric" placeholder="28"></label><button data-run="preg">احسبي موعد الولادة</button><div id="out" class="out" hidden></div></form>',
        "how": ["أدخلي تاريخ أول يوم من آخر دورة شهرية.", "أدخلي متوسط طول دورتك بالأيام، أو اتركيه فارغاً لاعتماد 28 يوماً.", "اضغطي «احسبي موعد الولادة» لمعرفة الموعد المتوقع وعمر الحمل الحالي."],
        "guide_title": "كيف تحسبين موعد الولادة وعمر الحمل؟ قاعدة ناغيل مع مثال",
        "guide_desc": "شرح طريقة حساب موعد الولادة بقاعدة ناغيل، وكيف يُحسب عمر الحمل بالأسابيع، ومراحل الحمل الثلاث، ومدى دقة الموعد المتوقع.",
        "guide": """<p>معرفة موعد الولادة المتوقع وعمر الحمل تساعدك على متابعة الفحوصات والاستعداد لاستقبال مولودك. يشرح هذا الدليل الطريقة التي يستخدمها الأطباء والتي تعتمد عليها الحاسبة.</p>
<h2>قاعدة ناغيل لحساب موعد الولادة</h2>
<p>يُحسب الحمل طبياً من <strong>أول يوم في آخر دورة شهرية</strong>، ومدته المعتادة <strong>280 يوماً (40 أسبوعاً)</strong>. وبطريقة مختصرة: أضيفي سنة إلى تاريخ آخر دورة، ثم اطرحي 3 أشهر، ثم أضيفي 7 أيام.</p>
<p>إذا كانت دورتك أطول أو أقصر من 28 يوماً، تُضاف الأيام الزائدة أو تُطرح الناقصة من الموعد، لأن التبويض يحدث عادةً قبل الدورة التالية بنحو 14 يوماً. والحاسبة تراعي ذلك تلقائياً.</p>
<h2>مثال عملي</h2>
<p>إذا كان أول يوم في آخر دورة هو 1 يناير 2026 والدورة منتظمة كل 28 يوماً، فموعد الولادة المتوقع = 1 يناير + 280 يوماً = <strong>8 أكتوبر 2026</strong>، والإخصاب غالباً قرابة 15 يناير.</p>
<h2>مراحل الحمل الثلاث</h2>
<table><tr><th>المرحلة</th><th>الأسابيع</th><th>أبرز ما يحدث</th></tr><tr><td>الثلث الأول</td><td>1 – 13</td><td>تكوّن الأعضاء الرئيسية، وقد يظهر الغثيان والتعب</td></tr><tr><td>الثلث الثاني</td><td>14 – 27</td><td>الشعور بحركة الجنين وإمكانية معرفة الجنس بالسونار</td></tr><tr><td>الثلث الثالث</td><td>28 – 40</td><td>نمو سريع في الوزن والاستعداد للولادة</td></tr></table>
<h2>ما مدى دقة الموعد المتوقع؟</h2>
<p>الموعد تقديري، ونسبة قليلة فقط من النساء يلدن في اليوم نفسه، ومعظم الولادات تحدث بين الأسبوعين 37 و 42. وقد يعدّل الطبيب الموعد بعد السونار الأول، خاصة إذا كانت الدورة غير منتظمة أو التاريخ غير مؤكد.</p>
<p><em>تنبيه: هذه الحاسبة للتثقيف العام ولا تغني عن متابعة الطبيبة المختصة.</em></p>""",
    },
    "en": {
        "name": "Pregnancy Due Date Calculator",
        "short": "Find your estimated due date and how many weeks pregnant you are.",
        "desc": "Pregnancy calculator: estimate your due date, how many weeks and days pregnant you are and your current trimester from the first day of your last period.",
        "form": '<form class="f"><label>First day of your last period<input type="date" id="pl"></label><label>Average cycle length in days (usually 28)<input type="number" id="pc" min="20" max="45" step="1" inputmode="numeric" placeholder="28"></label><button data-run="preg">Calculate due date</button><div id="out" class="out" hidden></div></form>',
        "how": ["Enter the first day of your last menstrual period.", "Enter your average cycle length in days, or leave it empty to use 28.", "Press Calculate due date to see your estimated due date and current pregnancy week."],
        "guide_title": "How to Calculate Your Due Date and Pregnancy Week: Naegele's Rule Explained",
        "guide_desc": "How the due date is calculated with Naegele's rule, how pregnancy weeks are counted, the three trimesters, and how accurate the estimated due date is.",
        "guide": """<p>Knowing your estimated due date and how far along you are helps you keep track of checkups and prepare for your baby. This guide explains the method doctors use, which the calculator is based on.</p>
<h2>Naegele's rule</h2>
<p>Pregnancy is counted medically from the <strong>first day of the last menstrual period</strong>, and a typical pregnancy lasts <strong>280 days (40 weeks)</strong>. A quick shortcut: add one year to the date of your last period, subtract three months, then add seven days.</p>
<p>If your cycle is longer or shorter than 28 days, the extra days are added to (or the missing days subtracted from) the due date, because ovulation usually happens about 14 days before the next period. The calculator adjusts for this automatically.</p>
<h2>Worked example</h2>
<p>If the first day of your last period was January 1, 2026 with a regular 28-day cycle, the estimated due date is January 1 + 280 days = <strong>October 8, 2026</strong>, and conception most likely happened around January 15.</p>
<h2>The three trimesters</h2>
<table><tr><th>Trimester</th><th>Weeks</th><th>Highlights</th></tr><tr><td>First</td><td>1 – 13</td><td>Main organs form; nausea and tiredness are common</td></tr><tr><td>Second</td><td>14 – 27</td><td>You start feeling movements; the sex can often be seen on ultrasound</td></tr><tr><td>Third</td><td>28 – 40</td><td>Rapid weight gain and preparation for birth</td></tr></table>
<h2>How accurate is the due date?</h2>
<p>The due date is an estimate: only a small share of babies are born on the exact day, and most births happen between weeks 37 and 42. Your doctor may adjust the date after the first ultrasound, especially if your cycle is irregular or you are unsure of the date.</p>
<p><em>Note: this calculator is for general information and does not replace care from your doctor or midwife.</em></p>""",
    },
}
