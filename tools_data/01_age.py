# -*- coding: utf-8 -*-
TOOL = {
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
}
