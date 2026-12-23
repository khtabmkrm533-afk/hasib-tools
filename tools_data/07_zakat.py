# -*- coding: utf-8 -*-
TOOL = {
    "slug": "zakat-calculator", "icon": "🕌",
    "ar": {
        "name": "حاسبة الزكاة",
        "short": "احسب زكاة المال والذهب والفضة وعروض التجارة.",
        "desc": "حاسبة الزكاة: احسب زكاة النقود والذهب والفضة وعروض التجارة، واعرف هل بلغ مالك النصاب ومقدار الزكاة الواجبة (2.5%).",
        "form": '<form class="f"><label>النقود (في اليد والحسابات البنكية)<input type="number" id="zc" step="any" min="0" inputmode="decimal" placeholder="50000"></label>'
                '<div class="row3"><label>وزن الذهب (غرام)<input type="number" id="zg" step="any" min="0" inputmode="decimal" placeholder="100"></label><label>العيار<select id="zk"><option value="24">24</option><option value="22">22</option><option value="21" selected>21</option><option value="18">18</option></select></label><label>سعر غرام الذهب عيار 24<input type="number" id="zgp" step="any" min="0" inputmode="decimal" placeholder="400"></label></div>'
                '<div class="row3"><label>وزن الفضة (غرام)<input type="number" id="zs" step="any" min="0" inputmode="decimal" placeholder="0"></label><label>سعر غرام الفضة<input type="number" id="zsp" step="any" min="0" inputmode="decimal" placeholder="5"></label><label>النصاب على أساس<select id="zn"><option value="gold">الذهب (85 غ)</option><option value="silver">الفضة (595 غ)</option></select></label></div>'
                '<label>قيمة عروض التجارة (البضائع المعدّة للبيع)<input type="number" id="zt" step="any" min="0" inputmode="decimal" placeholder="0"></label><label>ديون لك على الآخرين مرجوّة السداد<input type="number" id="zr" step="any" min="0" inputmode="decimal" placeholder="0"></label><label>ديون عليك حالّة (واجبة السداد الآن)<input type="number" id="zd" step="any" min="0" inputmode="decimal" placeholder="5000"></label><button data-run="zakat">احسب الزكاة</button><div id="out" class="out" hidden></div></form>',
        "how": ["أدخل أموالك التي حال عليها الحول (مرّت عليها سنة هجرية): النقود، ووزن الذهب وعياره، والفضة، وعروض التجارة.", "أدخل سعر غرام الذهب عيار 24 (وسعر الفضة إن اخترت نصاب الفضة) بعملتك المحلية من سعر اليوم.", "أدخل الديون الحالّة عليك ثم اضغط «احسب الزكاة» لمعرفة النصاب ومقدار الزكاة."],
        "guide_title": "كيف تحسب زكاة المال والذهب؟ النصاب والنسبة مع مثال عملي",
        "guide_desc": "شرح مبسط لشروط وجوب الزكاة ونصاب الذهب والفضة وطريقة حساب زكاة النقود والذهب وعروض التجارة خطوة بخطوة.",
        "guide": """<p>الزكاة ركن من أركان الإسلام، وتجب في المال إذا بلغ النصاب وحال عليه الحول. في هذا الدليل نشرح باختصار شروط وجوبها وطريقة حسابها في الأموال الأكثر شيوعاً.</p>
<h2>شروط وجوب الزكاة في المال</h2>
<ul><li><strong>بلوغ النصاب:</strong> أن يبلغ المال حداً أدنى معيّناً.</li><li><strong>حولان الحول:</strong> أن تمرّ على المال سنة هجرية كاملة وهو في ملكك ولم ينقص عن النصاب.</li><li><strong>الملك التام:</strong> أن يكون المال مملوكاً لك ملكاً تاماً تتصرف فيه.</li></ul>
<h2>ما هو نصاب الزكاة؟</h2>
<p>النصاب المعتمد عند المعاصرين هو قيمة <strong>85 غراماً من الذهب الخالص (عيار 24)</strong>، أو قيمة <strong>595 غراماً من الفضة</strong>. والنصاب بالفضة أقل بكثير، لذلك يأخذ به من يرى أنه أحظّ للفقراء، بينما يأخذ كثير من الهيئات المعاصرة بنصاب الذهب في النقود. تتيح لك الحاسبة اختيار أيّهما.</p>
<h2>طريقة الحساب</h2>
<ol><li>اجمع النقود التي لديك نقداً وفي الحسابات.</li><li>حوّل الذهب إلى ما يعادله من عيار 24: <strong>الوزن × العيار ÷ 24</strong>، ثم اضربه في سعر الغرام.</li><li>أضف قيمة الفضة وعروض التجارة (تُقوَّم بسعر البيع يوم وجوب الزكاة) والديون المرجوّة السداد.</li><li>اطرح الديون الحالّة التي عليك.</li><li>إذا بلغ المجموع النصاب فالزكاة = <strong>المجموع × 2.5%</strong> (أي ربع العُشر).</li></ol>
<h2>مثال عملي</h2>
<p>لديك 50,000 نقداً، و100 غرام ذهب عيار 21، وسعر غرام عيار 24 هو 400، وعليك دين حالّ 5,000:</p>
<ul><li>الذهب الخالص = 100 × 21 ÷ 24 = 87.5 غ، قيمته = 87.5 × 400 = <strong>35,000</strong></li><li>المال الزكوي = 50,000 + 35,000 − 5,000 = <strong>80,000</strong></li><li>النصاب = 85 × 400 = 34,000 ← المال بلغ النصاب</li><li>الزكاة = 80,000 × 2.5% = <strong>2,000</strong></li></ul>
<h2>مسائل شائعة</h2>
<h3>هل تجب الزكاة في ذهب الزينة؟</h3><p>هذه مسألة خلافية بين العلماء: فمنهم من يوجبها في الحُليّ الملبوس إذا بلغ النصاب، ومنهم من لا يوجبها في الحُليّ المعدّ للاستعمال المعتاد. إن كنت تأخذ بالقول الثاني فلا تُدخل ذهب الزينة في الحاسبة.</p>
<h3>هل تجب الزكاة في البيت والسيارة؟</h3><p>لا زكاة في الأصول المعدّة للاستعمال الشخصي كبيت السكن والسيارة الخاصة، أما العقار المؤجّر فتُزكّى غلّته (الإيجار) إذا بلغت النصاب وحال عليها الحول، والعقار المعدّ للبيع يُعامل معاملة عروض التجارة.</p>
<h3>هل أستخدم التقويم الهجري أم الميلادي؟</h3><p>الأصل أن الحول سنة هجرية (354 يوماً تقريباً). ومن يحسب بالسنة الميلادية لحاجة؍ محاسبية يرى بعض المعاصرين أن تكون النسبة 2.577% لتعويض فرق الأيام.</p>
<p><em>تنبيه: الحاسبة أداة تقديرية مبنية على الأقوال الشائعة، وليست فتوى. في الحالات الخاصة (الشركات، الأسهم، المزارع، المواشي) ارجع إلى أهل العلم أو الجهات الرسمية المختصة بالزكاة في بلدك.</em></p>""",
    },
    "en": {
        "name": "Zakat Calculator",
        "short": "Calculate zakat on cash, gold, silver and trade goods.",
        "desc": "Zakat calculator: work out zakat on cash, gold, silver and business goods, check whether your wealth reaches the nisab, and see the 2.5% zakat due.",
        "form": '<form class="f"><label>Cash (in hand and bank accounts)<input type="number" id="zc" step="any" min="0" inputmode="decimal" placeholder="50000"></label>'
                '<div class="row3"><label>Gold weight (grams)<input type="number" id="zg" step="any" min="0" inputmode="decimal" placeholder="100"></label><label>Karat<select id="zk"><option value="24">24</option><option value="22">22</option><option value="21" selected>21</option><option value="18">18</option></select></label><label>Price per gram of 24k gold<input type="number" id="zgp" step="any" min="0" inputmode="decimal" placeholder="400"></label></div>'
                '<div class="row3"><label>Silver weight (grams)<input type="number" id="zs" step="any" min="0" inputmode="decimal" placeholder="0"></label><label>Price per gram of silver<input type="number" id="zsp" step="any" min="0" inputmode="decimal" placeholder="5"></label><label>Nisab based on<select id="zn"><option value="gold">Gold (85 g)</option><option value="silver">Silver (595 g)</option></select></label></div>'
                '<label>Value of trade goods (stock held for sale)<input type="number" id="zt" step="any" min="0" inputmode="decimal" placeholder="0"></label><label>Money owed to you that you expect to receive<input type="number" id="zr" step="any" min="0" inputmode="decimal" placeholder="0"></label><label>Debts you owe that are due now<input type="number" id="zd" step="any" min="0" inputmode="decimal" placeholder="5000"></label><button data-run="zakat">Calculate zakat</button><div id="out" class="out" hidden></div></form>',
        "how": ["Enter the wealth you have held for a full lunar year: cash, gold weight and karat, silver and trade goods.", "Enter today's price per gram of 24k gold (and silver if you choose the silver nisab) in your local currency.", "Enter debts currently due, then press Calculate zakat to see the nisab and the zakat due."],
        "guide_title": "How to Calculate Zakat on Money and Gold: Nisab, Rate and Worked Example",
        "guide_desc": "A simple guide to the conditions of zakat, the gold and silver nisab, and how to calculate zakat on cash, gold and trade goods step by step.",
        "guide": """<p>Zakat is one of the five pillars of Islam. It becomes due on wealth that reaches the nisab and has been held for a full lunar year. This guide briefly explains the conditions and how to calculate zakat on the most common types of wealth.</p>
<h2>Conditions for zakat on wealth</h2>
<ul><li><strong>Reaching the nisab:</strong> the wealth must reach a minimum threshold.</li><li><strong>A full lunar year (hawl):</strong> the wealth must stay in your possession for a full Hijri year without dropping below the nisab.</li><li><strong>Full ownership:</strong> the wealth must be fully owned and under your control.</li></ul>
<h2>What is the nisab?</h2>
<p>The commonly used contemporary nisab is the value of <strong>85 grams of pure (24k) gold</strong> or <strong>595 grams of silver</strong>. The silver nisab is much lower, so some prefer it as more beneficial to the poor, while many contemporary bodies use the gold nisab for cash. The calculator lets you choose either.</p>
<h2>How to calculate</h2>
<ol><li>Add up your cash in hand and in bank accounts.</li><li>Convert gold to its 24k equivalent: <strong>weight × karat ÷ 24</strong>, then multiply by the price per gram.</li><li>Add silver, trade goods (valued at selling price on the zakat date) and money owed to you that you expect to receive.</li><li>Subtract debts you owe that are currently due.</li><li>If the total reaches the nisab, zakat = <strong>total × 2.5%</strong> (one fortieth).</li></ol>
<h2>Worked example</h2>
<p>You have 50,000 in cash, 100 g of 21k gold, the price of 24k gold is 400 per gram, and you owe a due debt of 5,000:</p>
<ul><li>Pure gold = 100 × 21 ÷ 24 = 87.5 g, worth 87.5 × 400 = <strong>35,000</strong></li><li>Zakatable wealth = 50,000 + 35,000 − 5,000 = <strong>80,000</strong></li><li>Nisab = 85 × 400 = 34,000 → the nisab is reached</li><li>Zakat = 80,000 × 2.5% = <strong>2,000</strong></li></ul>
<h2>Common questions</h2>
<h3>Is zakat due on gold jewelry worn by women?</h3><p>Scholars differ: some require zakat on worn jewelry that reaches the nisab, while others exempt jewelry kept for normal personal use. If you follow the second view, leave such jewelry out of the calculator.</p>
<h3>Is zakat due on my home and car?</h3><p>No zakat is due on assets for personal use such as your home and private car. Rental income from property is zakatable if it reaches the nisab and is held for a year, and property held for sale is treated as trade goods.</p>
<h3>Lunar or Gregorian year?</h3><p>The zakat year is a Hijri year (about 354 days). Some contemporary scholars suggest a rate of 2.577% for those who use the Gregorian year for accounting convenience, to make up the difference in days.</p>
<p><em>Note: this calculator is an estimate based on widely held views and is not a fatwa. For special cases (businesses, shares, crops, livestock), consult a qualified scholar or the official zakat authority in your country.</em></p>""",
    },
}
