# -*- coding: utf-8 -*-
TOOL = {
    "slug": "unit-converter", "icon": "📏",
    "ar": {
        "name": "تحويل الوحدات",
        "short": "حوّل الطول والوزن والمساحة والحجم ودرجات الحرارة.",
        "desc": "محول وحدات شامل: حوّل بين وحدات الطول والوزن والمساحة (الفدان والدونم والهكتار) والحجم ودرجات الحرارة فوراً.",
        "form": '<form class="f"><label>نوع التحويل<select id="uc"><option value="length">الطول والمسافة</option><option value="mass">الوزن</option><option value="area">المساحة</option><option value="volume">الحجم والسعة</option><option value="temp">درجة الحرارة</option></select></label><label>القيمة<input type="number" id="uv" step="any" inputmode="decimal" value="1"></label><div class="row3"><label>من<select id="uf"></select></label><label>إلى<select id="ut"></select></label></div><div id="out" class="out" hidden></div></form>',
        "how": ["اختر نوع التحويل: طول، وزن، مساحة، حجم أو درجة حرارة.", "أدخل القيمة واختر الوحدة الأصلية والوحدة المطلوبة.", "تظهر النتيجة فوراً وتتحدث تلقائياً مع أي تغيير."],
        "guide_title": "جدول تحويل الوحدات: الطول والوزن والمساحة ودرجات الحرارة بالتفصيل",
        "guide_desc": "أهم قيم تحويل الوحدات الشائعة: الإنش والقدم والميل، الرطل والأونصة، الفدان والدونم والهكتار، ومعادلة تحويل المئوي إلى فهرنهايت.",
        "guide": """<p>نحتاج إلى تحويل الوحدات باستمرار: عند شراء شاشة مقاسها بالإنش، أو قراءة وصفة بالأكواب، أو شراء أرض بالفدان أو الدونم. إليك أهم قيم التحويل التي تستخدمها الأداة.</p>
<h2>وحدات الطول</h2>
<table><tr><th>الوحدة</th><th>تساوي</th></tr><tr><td>1 إنش (بوصة)</td><td>2.54 سم</td></tr><tr><td>1 قدم</td><td>30.48 سم (12 إنش)</td></tr><tr><td>1 ياردة</td><td>0.9144 م</td></tr><tr><td>1 ميل</td><td>1.609 كم</td></tr><tr><td>1 ميل بحري</td><td>1.852 كم</td></tr></table>
<p>مثال: شاشة 55 إنش = 55 × 2.54 = <strong>139.7 سم</strong> (قطرياً).</p>
<h2>وحدات الوزن</h2>
<table><tr><th>الوحدة</th><th>تساوي</th></tr><tr><td>1 كيلوغرام</td><td>2.2046 رطل (باوند)</td></tr><tr><td>1 رطل (باوند)</td><td>453.59 غرام</td></tr><tr><td>1 أونصة</td><td>28.35 غرام</td></tr><tr><td>1 طن متري</td><td>1000 كيلوغرام</td></tr></table>
<h2>وحدات المساحة الشائعة عربياً</h2>
<table><tr><th>الوحدة</th><th>تساوي</th></tr><tr><td>1 فدان (مصر)</td><td>4200.83 م² = 24 قيراطاً</td></tr><tr><td>1 دونم</td><td>1000 م² (في الأردن وفلسطين وسوريا)</td></tr><tr><td>1 هكتار</td><td>10,000 م² = 10 دونمات</td></tr><tr><td>1 إيكر</td><td>4046.86 م²</td></tr></table>
<p>ملاحظة: الدونم في العراق يساوي 2500 م²، لذلك تأكد من الوحدة المعتمدة في بلدك.</p>
<h2>تحويل درجات الحرارة</h2>
<ul><li><strong>فهرنهايت = (مئوي × 9 ÷ 5) + 32</strong>، مثال: 37°م = 98.6°ف.</li><li><strong>مئوي = (فهرنهايت − 32) × 5 ÷ 9</strong>، مثال: 100°ف ≈ 37.8°م.</li><li><strong>كلفن = مئوي + 273.15</strong>.</li></ul>
<h2>وحدات الحجم</h2>
<ul><li>1 غالون أمريكي = 3.785 لتر، والغالون البريطاني = 4.546 لتر.</li><li>1 كوب أمريكي = 236.6 مل تقريباً.</li><li>1 متر مكعب = 1000 لتر.</li></ul>""",
    },
    "en": {
        "name": "Unit Converter",
        "short": "Convert length, weight, area, volume and temperature.",
        "desc": "All-in-one unit converter: instantly convert length, weight, area (including feddan, dunam and hectare), volume and temperature units.",
        "form": '<form class="f"><label>Conversion type<select id="uc"><option value="length">Length & distance</option><option value="mass">Weight</option><option value="area">Area</option><option value="volume">Volume & capacity</option><option value="temp">Temperature</option></select></label><label>Value<input type="number" id="uv" step="any" inputmode="decimal" value="1"></label><div class="row3"><label>From<select id="uf"></select></label><label>To<select id="ut"></select></label></div><div id="out" class="out" hidden></div></form>',
        "how": ["Choose the conversion type: length, weight, area, volume or temperature.", "Enter the value and choose the units to convert from and to.", "The result appears instantly and updates with every change."],
        "guide_title": "Unit Conversion Chart: Length, Weight, Area and Temperature Explained",
        "guide_desc": "The most useful unit conversions: inches, feet and miles; pounds and ounces; feddan, dunam and hectare; plus the Celsius to Fahrenheit formula.",
        "guide": """<p>We convert units all the time: buying a TV measured in inches, following a recipe in cups, or buying land measured in feddans or dunams. Here are the key conversion values the tool uses.</p>
<h2>Length</h2>
<table><tr><th>Unit</th><th>Equals</th></tr><tr><td>1 inch</td><td>2.54 cm</td></tr><tr><td>1 foot</td><td>30.48 cm (12 inches)</td></tr><tr><td>1 yard</td><td>0.9144 m</td></tr><tr><td>1 mile</td><td>1.609 km</td></tr><tr><td>1 nautical mile</td><td>1.852 km</td></tr></table>
<p>Example: a 55-inch screen = 55 × 2.54 = <strong>139.7 cm</strong> (diagonal).</p>
<h2>Weight</h2>
<table><tr><th>Unit</th><th>Equals</th></tr><tr><td>1 kilogram</td><td>2.2046 pounds</td></tr><tr><td>1 pound</td><td>453.59 grams</td></tr><tr><td>1 ounce</td><td>28.35 grams</td></tr><tr><td>1 metric ton</td><td>1,000 kilograms</td></tr></table>
<h2>Area units common in the Arab world</h2>
<table><tr><th>Unit</th><th>Equals</th></tr><tr><td>1 feddan (Egypt)</td><td>4,200.83 m² = 24 qirats</td></tr><tr><td>1 dunam</td><td>1,000 m² (Jordan, Palestine, Syria)</td></tr><tr><td>1 hectare</td><td>10,000 m² = 10 dunams</td></tr><tr><td>1 acre</td><td>4,046.86 m²</td></tr></table>
<p>Note: the Iraqi dunam is 2,500 m², so check which unit is used in your country.</p>
<h2>Temperature</h2>
<ul><li><strong>Fahrenheit = (Celsius × 9 ÷ 5) + 32</strong>, e.g. 37°C = 98.6°F.</li><li><strong>Celsius = (Fahrenheit − 32) × 5 ÷ 9</strong>, e.g. 100°F ≈ 37.8°C.</li><li><strong>Kelvin = Celsius + 273.15</strong>.</li></ul>
<h2>Volume</h2>
<ul><li>1 US gallon = 3.785 liters; 1 imperial gallon = 4.546 liters.</li><li>1 US cup ≈ 236.6 mL.</li><li>1 cubic meter = 1,000 liters.</li></ul>""",
    },
}
