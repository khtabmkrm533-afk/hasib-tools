# -*- coding: utf-8 -*-
TOOL = {
    "slug": "end-of-service-calculator", "icon": "💼",
    "ar": {
        "name": "حاسبة مكافأة نهاية الخدمة (نظام العمل السعودي)",
        "short": "احسب مكافأة نهاية الخدمة عند انتهاء العقد أو الاستقالة.",
        "desc": "حاسبة مكافأة نهاية الخدمة حسب نظام العمل السعودي: احسب مستحقاتك عند انتهاء العقد أو الاستقالة بناءً على مدة الخدمة وآخر أجر.",
        "form": '<form class="f"><label>تاريخ بداية العمل<input type="date" id="es"></label><label>تاريخ نهاية العمل<input type="date" id="ee"></label><label>آخر أجر شهري فعلي (الأساسي + البدلات الثابتة)<input type="number" id="ew" step="any" min="1" inputmode="decimal" placeholder="10000"></label><label>سبب انتهاء العلاقة<select id="er"><option value="term">انتهاء العقد أو إنهاؤه من صاحب العمل</option><option value="resign">استقالة العامل</option></select></label><button data-run="eos">احسب المكافأة</button><div id="out" class="out" hidden></div></form>',
        "how": ["أدخل تاريخ بداية العمل وتاريخ نهايته.", "أدخل آخر أجر شهري فعلي شاملاً البدلات الثابتة مثل بدل السكن.", "اختر سبب انتهاء العلاقة ثم اضغط «احسب المكافأة»."],
        "guide_title": "كيف تُحسب مكافأة نهاية الخدمة في نظام العمل السعودي؟ شرح مع أمثلة",
        "guide_desc": "شرح المادتين 84 و 85 من نظام العمل السعودي، وطريقة حساب مكافأة نهاية الخدمة عند انتهاء العقد وعند الاستقالة مع أمثلة عملية.",
        "guide": """<p>مكافأة نهاية الخدمة حق يكفله نظام العمل السعودي للعامل عند انتهاء علاقة العمل. ويختلف مقدارها حسب مدة الخدمة وسبب انتهاء العقد. فيما يلي شرح مبسط للقواعد التي تعتمد عليها الحاسبة.</p>
<h2>أولاً: انتهاء العقد أو إنهاؤه من صاحب العمل (المادة 84)</h2>
<ul><li><strong>نصف أجر شهر</strong> عن كل سنة من السنوات الخمس الأولى.</li><li><strong>أجر شهر كامل</strong> عن كل سنة بعد ذلك.</li><li>تُحتسب كسور السنة بنسبة ما قضاه العامل في العمل.</li><li>تُحسب على أساس <strong>آخر أجر فعلي</strong>، وهو الأجر الأساسي مضافاً إليه البدلات الثابتة كبدل السكن.</li></ul>
<h2>ثانياً: الاستقالة (المادة 85)</h2>
<table><tr><th>مدة الخدمة</th><th>النسبة المستحقة من المكافأة</th></tr><tr><td>أقل من سنتين</td><td>لا شيء</td></tr><tr><td>من سنتين إلى أقل من 5 سنوات</td><td>ثلث المكافأة</td></tr><tr><td>من 5 إلى أقل من 10 سنوات</td><td>ثلثا المكافأة</td></tr><tr><td>10 سنوات فأكثر</td><td>المكافأة كاملة</td></tr></table>
<h2>أمثلة عملية</h2>
<p><strong>مثال 1 (انتهاء العقد):</strong> عامل آخر أجر له 10,000 ومدة خدمته 8 سنوات. عن السنوات الخمس الأولى: 5 × 5,000 = 25,000، وعن الثلاث التالية: 3 × 10,000 = 30,000. المجموع: <strong>55,000</strong>.</p>
<p><strong>مثال 2 (استقالة):</strong> العامل نفسه استقال بعد 8 سنوات، فيستحق ثلثي المكافأة: 55,000 × 2/3 ≈ <strong>36,666.67</strong>.</p>
<h2>حالات يستحق فيها العامل المكافأة كاملة رغم تركه العمل</h2>
<p>نصّت المادة 87 على استحقاق المكافأة كاملة في حالات منها: ترك العمل بسبب قوة قاهرة خارجة عن إرادة العامل، أو إنهاء العاملة العقد خلال ستة أشهر من عقد الزواج أو ثلاثة أشهر من الوضع. وفي هذه الحالات اختر «انتهاء العقد» في الحاسبة.</p>
<h2>ملاحظات مهمة</h2>
<ul><li>المكافأة مستقلة عن أجر الإجازات غير المستخدمة والمستحقات الأخرى.</li><li>تحسب الحاسبة السنة 365 يوماً وتوزّع كسور السنة بالتناسب.</li><li>هذه القواعد خاصة بنظام العمل السعودي للقطاع الخاص، وقد تختلف في باقي الدول أو القطاعات.</li></ul>
<p><em>تنبيه: النتيجة تقديرية ولا تُعد استشارة قانونية. ارجع إلى عقدك ونظام العمل الساري أو وزارة الموارد البشرية للتأكد من مستحقاتك.</em></p>""",
    },
    "en": {
        "name": "End-of-Service Award Calculator (Saudi Labor Law)",
        "short": "Calculate your end-of-service award on contract end or resignation.",
        "desc": "End-of-service benefit calculator based on the Saudi Labor Law: estimate your gratuity on contract end or resignation from your length of service and last wage.",
        "form": '<form class="f"><label>Start date<input type="date" id="es"></label><label>End date<input type="date" id="ee"></label><label>Last actual monthly wage (basic + fixed allowances)<input type="number" id="ew" step="any" min="1" inputmode="decimal" placeholder="10000"></label><label>Reason for leaving<select id="er"><option value="term">Contract ended or terminated by employer</option><option value="resign">Employee resignation</option></select></label><button data-run="eos">Calculate award</button><div id="out" class="out" hidden></div></form>',
        "how": ["Enter your start and end dates.", "Enter your last actual monthly wage including fixed allowances such as housing.", "Choose the reason for leaving and press Calculate award."],
        "guide_title": "How Is the End-of-Service Award Calculated Under Saudi Labor Law? Explained with Examples",
        "guide_desc": "Articles 84 and 85 of the Saudi Labor Law explained, with how the end-of-service award is calculated on contract end and on resignation, plus worked examples.",
        "guide": """<p>The end-of-service award is a right guaranteed to employees under the Saudi Labor Law when the employment relationship ends. Its amount depends on the length of service and the reason the contract ended. Here is a simple explanation of the rules the calculator uses.</p>
<h2>1. Contract end or termination by the employer (Article 84)</h2>
<ul><li><strong>Half a month's wage</strong> for each of the first five years.</li><li><strong>A full month's wage</strong> for each year after that.</li><li>Partial years count proportionally to the time worked.</li><li>It is based on the <strong>last actual wage</strong>: basic salary plus fixed allowances such as housing.</li></ul>
<h2>2. Resignation (Article 85)</h2>
<table><tr><th>Length of service</th><th>Share of the award</th></tr><tr><td>Less than 2 years</td><td>Nothing</td></tr><tr><td>2 to less than 5 years</td><td>One third</td></tr><tr><td>5 to less than 10 years</td><td>Two thirds</td></tr><tr><td>10 years or more</td><td>Full award</td></tr></table>
<h2>Worked examples</h2>
<p><strong>Example 1 (contract end):</strong> an employee with a last wage of 10,000 and 8 years of service. First five years: 5 × 5,000 = 25,000; next three years: 3 × 10,000 = 30,000. Total: <strong>55,000</strong>.</p>
<p><strong>Example 2 (resignation):</strong> the same employee resigns after 8 years and receives two thirds: 55,000 × 2/3 ≈ <strong>36,666.67</strong>.</p>
<h2>When you get the full award even if you leave</h2>
<p>Article 87 grants the full award in cases such as leaving due to force majeure beyond the employee's control, or a female employee ending the contract within six months of marriage or three months of giving birth. In these cases choose "Contract ended" in the calculator.</p>
<h2>Important notes</h2>
<ul><li>The award is separate from pay for unused leave and other dues.</li><li>The calculator uses a 365-day year and prorates partial years.</li><li>These rules apply to the Saudi private-sector Labor Law; other countries and sectors may differ.</li></ul>
<p><em>Note: the result is an estimate and not legal advice. Check your contract, the current Labor Law or the Ministry of Human Resources to confirm your entitlements.</em></p>""",
    },
}
