# -*- coding: utf-8 -*-
TOOL = {
    "slug": "installment-calculator", "icon": "🏦",
    "ar": {
        "name": "حاسبة التمويل والقسط الشهري (المرابحة)",
        "short": "احسب أقساط الشراء بالتقسيط وهامش ربح المرابحة.",
        "desc": "حاسبة تمويل متوافقة مع صيغة المرابحة: احسب القسط الشهري لشراء سيارة أو عقار أو أجهزة بالتقسيط، واعرف مبلغ الربح وإجمالي سعر الشراء والمعدل السنوي المكافئ.",
        "form": '<form class="f"><label>سعر السلعة نقداً (سيارة، عقار، جهاز...)<input type="number" id="la" step="any" min="1" inputmode="decimal" placeholder="100000"></label><label>الدفعة الأولى (اختياري)<input type="number" id="ld" step="any" min="0" inputmode="decimal" placeholder="20000"></label><label>هامش الربح السنوي % (حسب عرض البنك أو الجهة البائعة)<input type="number" id="lr" step="any" min="0" inputmode="decimal" placeholder="4"></label><label>مدة التقسيط (سنوات)<input type="number" id="ly" step="any" min="0.1" inputmode="decimal" placeholder="5"></label><button data-run="murabaha">احسب القسط</button><div id="out" class="out" hidden></div></form>',
        "how": ["أدخل سعر السلعة نقداً كما في عرض السعر.", "أدخل الدفعة الأولى إن وجدت، ثم هامش الربح السنوي ومدة التقسيط بالسنوات.", "اضغط «احسب القسط» لمعرفة القسط الشهري ومبلغ الربح وإجمالي سعر الشراء بالتقسيط والمعدل السنوي المكافئ."],
        "guide_title": "كيف تحسب أقساط المرابحة والشراء بالتقسيط؟ المعادلة مع مثال عملي",
        "guide_desc": "شرح طريقة حساب قسط المرابحة الشهري ومبلغ الربح وسعر البيع المؤجل، والضوابط العامة للمرابحة، والفرق بين نسبة الربح المعلنة والمعدل السنوي الفعلي.",
        "guide": """<p>المرابحة من أشهر صيغ التمويل الإسلامي، وتُستخدم في شراء السيارات والعقارات والأجهزة بالتقسيط. في هذا الدليل نشرح فكرتها وطريقة حساب القسط الشهري خطوة بخطوة، حتى تعرف بدقة كم ستدفع قبل التوقيع.</p>
<h2>ما هي المرابحة؟</h2>
<p>المرابحة (المرابحة للآمر بالشراء) هي أن تشتري جهةُ التمويل السلعةَ التي تريدها وتتملّكها أولاً، ثم تبيعها لك بسعر يساوي تكلفتها مضافاً إليه ربح معلوم متفق عليه، وتسدّد الثمن على أقساط. الفرق الجوهري عن القرض الربوي أن العقد عقد بيع لسلعة حقيقية وليس إقراضاً للنقود بفائدة، وأن الثمن يُحدَّد مرة واحدة عند العقد ولا يزيد بعد ذلك.</p>
<h2>طريقة حساب قسط المرابحة</h2>
<ol><li><strong>المبلغ المموَّل</strong> = سعر السلعة − الدفعة الأولى</li><li><strong>مبلغ الربح</strong> = المبلغ المموَّل × نسبة الربح السنوية × عدد السنوات</li><li><strong>سعر البيع المؤجل (إجمالي الأقساط)</strong> = المبلغ المموَّل + مبلغ الربح</li><li><strong>القسط الشهري</strong> = إجمالي الأقساط ÷ عدد الأشهر</li></ol>
<h2>مثال عملي</h2>
<p>تريد شراء سيارة سعرها 100,000 بدفعة أولى 20,000، ونسبة ربح 4% سنوياً لمدة 5 سنوات:</p>
<ul><li>المبلغ المموَّل = 100,000 − 20,000 = <strong>80,000</strong></li><li>الربح = 80,000 × 4% × 5 = <strong>16,000</strong></li><li>إجمالي الأقساط = 80,000 + 16,000 = <strong>96,000</strong></li><li>القسط الشهري = 96,000 ÷ 60 شهراً = <strong>1,600</strong></li><li>إجمالي ما تدفعه مع الدفعة الأولى = <strong>116,000</strong></li></ul>
<h2>لماذا نسبة 4% ليست 4% فعلياً؟</h2>
<p>نسبة الربح في المرابحة تُحسب عادةً على <strong>كامل المبلغ المموَّل طوال المدة</strong> (نسبة ثابتة)، مع أنك تسدّد جزءاً منه كل شهر. لذلك تكون التكلفة الفعلية أعلى من النسبة المعلنة: في المثال السابق يعادل الربحُ معدلاً سنوياً مكافئاً (APR) قدره نحو <strong>7.4%</strong>. تعرض الحاسبة هذا المعدل تلقائياً حتى تقارن بين العروض بإنصاف، وهو المعدل الذي تلزم كثير من الجهات الرقابية جهاتِ التمويل بالإفصاح عنه.</p>
<h2>ضوابط عامة للمرابحة ينبغي الانتباه لها</h2>
<ul><li>أن تتملّك جهة التمويل السلعة وتقبضها فعلياً قبل بيعها لك.</li><li>أن يكون الثمن ومبلغ الربح معلومَين ومحدَّدَين عند توقيع العقد.</li><li>ألّا يُزاد الثمن بسبب التأخر في السداد؛ وكثير من المصارف الإسلامية تصرف غرامات التأخير في وجوه الخير بدل أن تكون ربحاً لها.</li><li>أن تكون السلعة مباحة وموصوفة وصفاً نافياً للجهالة.</li><li>عند السداد المبكر تمنح بعض الجهات خصماً من الربح المتبقي، فاسأل عن ذلك قبل التوقيع.</li></ul>
<h2>نصائح لتقليل تكلفة التمويل</h2>
<ul><li>اختر أقصر مدة تستطيع تحمّل قسطها؛ فالربح يزيد مع كل سنة إضافية.</li><li>زد الدفعة الأولى إن أمكن لأن الربح يُحسب على المبلغ المموَّل فقط.</li><li>قارن العروض بالمعدل السنوي المكافئ (APR) لا بالنسبة المعلنة فقط.</li><li>اسأل عن الرسوم الإدارية والتأمين (التكافلي) لأنها لا تظهر عادةً في نسبة الربح.</li></ul>
<p><em>تنبيه: النتائج تقديرية وللاسترشاد فقط، ولا تُعد فتوى شرعية أو استشارة مالية. القسط النهائي تحدده شروط العقد، وللتحقق من الجانب الشرعي راجع الهيئة الشرعية لجهة التمويل أو أهل العلم.</em></p>""",
    },
    "en": {
        "name": "Islamic Finance & Installment Calculator (Murabaha)",
        "short": "Calculate Murabaha installments and the profit amount.",
        "desc": "Sharia-compliant Murabaha installment calculator: find the monthly installment for buying a car, home or goods on installments, plus the profit amount, total price and equivalent APR.",
        "form": '<form class="f"><label>Cash price of the item (car, home, device...)<input type="number" id="la" step="any" min="1" inputmode="decimal" placeholder="100000"></label><label>Down payment (optional)<input type="number" id="ld" step="any" min="0" inputmode="decimal" placeholder="20000"></label><label>Annual profit margin % (from the bank or seller offer)<input type="number" id="lr" step="any" min="0" inputmode="decimal" placeholder="4"></label><label>Installment term (years)<input type="number" id="ly" step="any" min="0.1" inputmode="decimal" placeholder="5"></label><button data-run="murabaha">Calculate installment</button><div id="out" class="out" hidden></div></form>',
        "how": ["Enter the cash price of the item as shown in the quotation.", "Enter the down payment (if any), the annual profit margin and the term in years.", "Press Calculate installment to see the monthly installment, profit amount, total installment price and equivalent APR."],
        "guide_title": "How to Calculate Murabaha and Installment-Purchase Payments: Formula and Example",
        "guide_desc": "How Murabaha monthly installments, profit and deferred sale price are calculated, the general rules of Murabaha, and why the quoted profit rate differs from the APR.",
        "guide": """<p>Murabaha is one of the most common forms of Islamic financing, used to buy cars, homes and devices in installments. This guide explains how it works and how the monthly installment is calculated step by step, so you know exactly what you will pay before signing.</p>
<h2>What is Murabaha?</h2>
<p>In Murabaha (cost-plus sale), the financier first buys and takes ownership of the item you want, then sells it to you at its cost plus a known, agreed profit, which you pay in installments. The key difference from an interest-based loan is that the contract is a sale of a real asset rather than lending money for interest, and the price is fixed once at signing and does not increase afterwards.</p>
<h2>How the Murabaha installment is calculated</h2>
<ol><li><strong>Amount financed</strong> = item price − down payment</li><li><strong>Profit</strong> = amount financed × annual profit rate × number of years</li><li><strong>Deferred sale price (total installments)</strong> = amount financed + profit</li><li><strong>Monthly installment</strong> = total installments ÷ number of months</li></ol>
<h2>Worked example</h2>
<p>You want a car priced at 100,000 with a 20,000 down payment, at a 4% annual profit rate over 5 years:</p>
<ul><li>Amount financed = 100,000 − 20,000 = <strong>80,000</strong></li><li>Profit = 80,000 × 4% × 5 = <strong>16,000</strong></li><li>Total installments = 80,000 + 16,000 = <strong>96,000</strong></li><li>Monthly installment = 96,000 ÷ 60 = <strong>1,600</strong></li><li>Total you pay including the down payment = <strong>116,000</strong></li></ul>
<h2>Why 4% is not really 4%</h2>
<p>The Murabaha profit rate is usually charged on the <strong>full financed amount for the whole term</strong> (a flat rate), even though you repay part of it every month. So the real cost is higher than the quoted rate: in the example above, the profit is equivalent to an annual percentage rate (APR) of about <strong>7.4%</strong>. The calculator shows this equivalent rate automatically so you can compare offers fairly; many regulators require financiers to disclose it.</p>
<h2>General Murabaha rules to look out for</h2>
<ul><li>The financier must own and actually take possession of the item before selling it to you.</li><li>The price and profit must be known and fixed when the contract is signed.</li><li>The price must not increase because of late payment; many Islamic banks donate late-payment charges to charity instead of keeping them as profit.</li><li>The item must be permissible and clearly described.</li><li>For early settlement, some financiers grant a rebate on the remaining profit — ask before signing.</li></ul>
<h2>Tips to lower your financing cost</h2>
<ul><li>Choose the shortest term you can afford; profit grows with every extra year.</li><li>Increase the down payment if you can, because profit is charged only on the financed amount.</li><li>Compare offers by APR, not just the quoted profit rate.</li><li>Ask about admin fees and (takaful) insurance, which are usually not included in the profit rate.</li></ul>
<p><em>Note: results are estimates for guidance only and are not a religious ruling (fatwa) or financial advice. The final installment depends on the contract terms; for Sharia questions, consult the financier's Sharia board or a qualified scholar.</em></p>""",
    },
}
