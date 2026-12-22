# -*- coding: utf-8 -*-
TOOL = {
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
}
