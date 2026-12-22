# -*- coding: utf-8 -*-
TOOL = {
    "slug": "installment-calculator", "icon": "🏦",
    "ar": {
        "name": "حاسبة التمويل والقسط الشهري (المرابحة)",
        "short": "احسب أقساط الشراء بالتقسيط وهامش ربح المرابحة.",
        "desc": "حاسبة تمويل متوافقة مع صيغة المرابحة: احسب القسط الشهري لشراء سيارة أو عقار أو أجهزة بالتقسيط، واعرف مبلغ الربح وإجمالي سعر الشراء بدقة.",
        "form": '<form class="f"><label>سعر السلعة نقداً (سيارة، عقار، جهاز...)<input type="number" id="la" step="any" min="1" inputmode="decimal" placeholder="100000"></label><label>الدفعة الأولى (اختياري)<input type="number" id="ld" step="any" min="0" inputmode="decimal" placeholder="20000"></label><label>هامش الربح السنوي % (حسب عرض البنك أو الجهة البائعة)<input type="number" id="lr" step="any" min="0" inputmode="decimal" placeholder="4"></label><label>مدة التقسيط (سنوات)<input type="number" id="ly" step="any" min="0.1" inputmode="decimal" placeholder="5"></label><button data-run="murabaha">احسب القسط</button><div id="out" class="out" hidden></div></form>',
        "how": ["أدخل سعر السلعة نقداً كما في عرض السعر.", "أدخل الدفعة الأولى إن وجدت، ثم هامش الربح السنوي ومدة التقسيط بالسنوات.", "اضغط «احسب القسط» لمعرفة القسط الشهري ومبلغ الربح وإجمالي سعر الشراء بالتقسيط."],
        "guide_title": "كيف تحسب أقساط المرابحة والشراء بالتقسيط؟ المعادلة مع مثال عملي",
        "guide_desc": "شرح بيع المرابحة للآمر بالشراء وطريقة حساب الربح والقسط الشهري خطوة بخطوة، مع ضوابط المرابحة ونصائح لمقارنة العروض.",
        "guide": """<p>الشراء بالتقسيط عبر المصارف وشركات التمويل الإسلامية يتم غالباً بصيغة <strong>المرابحة للآمر بالشراء</strong>. في هذا الدليل نشرح معنى المرابحة، وكيف يُحسب الربح والقسط الشهري، وما الذي يجب الانتباه إليه قبل التوقيع.</p>
<h2>ما هي المرابحة؟</h2>
<p>المرابحة بيعٌ يُذكر فيه ثمن السلعة الأصلي ومقدار الربح بوضوح. تشتري الجهة المموّلة السلعة (سيارة أو عقاراً مثلاً) وتتملّكها، ثم تبيعها للعميل بثمن أعلى معلوم مسبقاً، يُدفع على أقساط شهرية. أي أن العميل يشتري سلعة بثمن مؤجل، ولا يقترض مالاً بفائدة.</p>
<h2>طريقة حساب أقساط المرابحة</h2>
<ol><li><strong>المبلغ المموّل</strong> = سعر السلعة − الدفعة الأولى</li><li><strong>مبلغ الربح</strong> = المبلغ المموّل × هامش الربح السنوي × عدد السنوات</li><li><strong>إجمالي الأقساط</strong> = المبلغ المموّل + مبلغ الربح</li><li><strong>القسط الشهري</strong> = إجمالي الأقساط ÷ عدد الأشهر</li></ol>
<h2>مثال عملي: شراء سيارة بالتقسيط</h2>
<p>سيارة سعرها نقداً 100,000، دفعت منها 20,000 دفعة أولى، بهامش ربح 4% سنوياً لمدة 5 سنوات:</p>
<table><tr><th>البند</th><th>القيمة</th></tr><tr><td>المبلغ المموّل</td><td>100,000 − 20,000 = 80,000</td></tr><tr><td>مبلغ الربح</td><td>80,000 × 4% × 5 = 16,000</td></tr><tr><td>إجمالي الأقساط</td><td>80,000 + 16,000 = 96,000</td></tr><tr><td>القسط الشهري</td><td>96,000 ÷ 60 = <strong>1,600</strong></td></tr><tr><td>إجمالي ما تدفعه مع الدفعة الأولى</td><td>116,000</td></tr></table>
<h2>لماذا تبدو نسبة الربح أقل مما هي فعلياً؟</h2>
<p>هامش الربح في المرابحة يُحسب غالباً على <strong>كامل المبلغ المموّل طوال المدة</strong> (نسبة ثابتة)، مع أنك تسدّد جزءاً منه كل شهر. لذلك تعرض الحاسبة أيضاً «النسبة السنوية الفعلية المكافئة»؛ ففي المثال السابق يعادل هامش 4% الثابت نحو <strong>7.4%</strong> سنوياً محسوبة على الرصيد المتناقص. هذا الرقم مفيد لمقارنة التكلفة الحقيقية بين العروض المختلفة، وكثير من الجهات تُظهره باسم «معدل النسبة السنوي APR».</p>
<h2>ضوابط مهمة في بيع المرابحة</h2>
<ul><li><strong>التملّك قبل البيع:</strong> يجب أن تملك الجهة المموّلة السلعة وتدخل في ضمانها قبل أن تبيعها لك.</li><li><strong>الثمن معلوم وثابت:</strong> يُحدد الثمن الإجمالي عند العقد، ولا يزيد بعد ذلك.</li><li><strong>لا زيادة مقابل التأخير:</strong> التأخر في السداد لا يُضيف ربحاً للبائع، وفي كثير من المصارف تُصرف غرامات التأخير في وجوه الخير.</li><li><strong>وضوح التكاليف:</strong> اسأل عن رسوم الإدارة والتأمين، فهي لا تدخل عادةً في هامش الربح.</li></ul>
<h2>نصائح قبل الشراء بالتقسيط</h2>
<ul><li>قارن العروض بإجمالي ما ستدفعه وليس بالقسط الشهري فقط.</li><li>كلما زادت الدفعة الأولى وقصرت المدة قلّ مبلغ الربح.</li><li>تأكد ألا يتجاوز القسط نحو ثلث دخلك الشهري.</li><li>اسأل عن شروط السداد المبكر وهل يُمنح خصم من الربح المتبقي.</li><li>اطلع على إجازة الهيئة الشرعية للمنتج لدى البنك أو الجهة المموّلة.</li></ul>
<p><em>تنبيه: هذه الحاسبة أداة حسابية تقديرية، والأرقام النهائية تحددها الجهة المموّلة. والحكم الشرعي لأي عقد بعينه يرجع إلى أهل العلم والهيئات الشرعية المختصة.</em></p>""",
    },
    "en": {
        "name": "Islamic Finance & Installment Calculator (Murabaha)",
        "short": "Calculate Murabaha installments and the profit amount.",
        "desc": "Sharia-compliant Murabaha installment calculator: find the monthly installment for buying a car, home or goods on installments, plus the profit amount and total price.",
        "form": '<form class="f"><label>Cash price of the item (car, home, device...)<input type="number" id="la" step="any" min="1" inputmode="decimal" placeholder="100000"></label><label>Down payment (optional)<input type="number" id="ld" step="any" min="0" inputmode="decimal" placeholder="20000"></label><label>Annual profit margin % (from the bank or seller offer)<input type="number" id="lr" step="any" min="0" inputmode="decimal" placeholder="4"></label><label>Installment term (years)<input type="number" id="ly" step="any" min="0.1" inputmode="decimal" placeholder="5"></label><button data-run="murabaha">Calculate installment</button><div id="out" class="out" hidden></div></form>',
        "how": ["Enter the cash price of the item as shown in the quotation.", "Enter the down payment (if any), the annual profit margin and the term in years.", "Press Calculate installment to see the monthly installment, profit amount and total installment price."],
        "guide_title": "How to Calculate Murabaha Installments: Formula and Worked Example",
        "guide_desc": "Murabaha explained, how the profit and monthly installment are calculated step by step, key Sharia conditions and tips for comparing offers.",
        "guide": """<p>Buying on installments through Islamic banks and finance companies is usually done with <strong>Murabaha</strong> (cost-plus sale). This guide explains what Murabaha is, how the profit and monthly installment are calculated, and what to check before signing.</p>
<h2>What is Murabaha?</h2>
<p>Murabaha is a sale in which the original cost of the item and the profit are disclosed. The financier buys and takes ownership of the item (for example a car or a home), then sells it to the customer at a higher, pre-agreed price paid in monthly installments. The customer is buying goods on deferred payment, not borrowing money at interest.</p>
<h2>How Murabaha installments are calculated</h2>
<ol><li><strong>Financed amount</strong> = item price − down payment</li><li><strong>Profit amount</strong> = financed amount × annual profit margin × number of years</li><li><strong>Total installments</strong> = financed amount + profit amount</li><li><strong>Monthly installment</strong> = total installments ÷ number of months</li></ol>
<h2>Worked example: buying a car on installments</h2>
<p>A car with a cash price of 100,000, a 20,000 down payment, a 4% annual profit margin and a 5-year term:</p>
<table><tr><th>Item</th><th>Value</th></tr><tr><td>Financed amount</td><td>100,000 − 20,000 = 80,000</td></tr><tr><td>Profit amount</td><td>80,000 × 4% × 5 = 16,000</td></tr><tr><td>Total installments</td><td>80,000 + 16,000 = 96,000</td></tr><tr><td>Monthly installment</td><td>96,000 ÷ 60 = <strong>1,600</strong></td></tr><tr><td>Total paid including down payment</td><td>116,000</td></tr></table>
<h2>Why the margin looks lower than it really is</h2>
<p>The Murabaha margin is usually applied to <strong>the full financed amount for the whole term</strong> (a flat rate), even though you repay part of it every month. That is why the calculator also shows the "equivalent effective annual rate". In the example above, a 4% flat margin equals about <strong>7.4%</strong> per year on a reducing balance. This figure helps you compare the true cost of different offers, and many providers disclose it as the APR.</p>
<h2>Key Murabaha conditions</h2>
<ul><li><strong>Ownership before sale:</strong> the financier must own the item and bear its risk before selling it to you.</li><li><strong>Known, fixed price:</strong> the total price is set at contract signing and does not increase afterwards.</li><li><strong>No extra profit for late payment:</strong> delays do not add profit for the seller; many banks donate late-payment charges to charity.</li><li><strong>Transparent costs:</strong> ask about admin fees and insurance, which are usually not included in the margin.</li></ul>
<h2>Tips before buying on installments</h2>
<ul><li>Compare offers by total amount paid, not just the monthly installment.</li><li>A larger down payment and a shorter term reduce the profit amount.</li><li>Keep the installment to roughly a third of your monthly income or less.</li><li>Ask about early settlement and whether part of the remaining profit is waived.</li><li>Review the product's approval by the bank's Sharia board.</li></ul>
<p><em>Note: this is an estimation tool; final figures are set by the financier. The Sharia ruling on any specific contract should be referred to qualified scholars and Sharia boards.</em></p>""",
    },
}
