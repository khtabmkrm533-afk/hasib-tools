# -*- coding: utf-8 -*-
TOOL = {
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
}
