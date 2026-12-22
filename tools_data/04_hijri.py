# -*- coding: utf-8 -*-
HIJRI_MONTHS = {
    "ar": ["محرم", "صفر", "ربيع الأول", "ربيع الآخر", "جمادى الأولى", "جمادى الآخرة", "رجب", "شعبان", "رمضان", "شوال", "ذو القعدة", "ذو الحجة"],
    "en": ["Muharram", "Safar", "Rabi al-Awwal", "Rabi al-Thani", "Jumada al-Awwal", "Jumada al-Thani", "Rajab", "Sha'ban", "Ramadan", "Shawwal", "Dhu al-Qadah", "Dhu al-Hijjah"],
}


def _months(l):
    return "".join('<option value="%d">%d - %s</option>' % (i + 1, i + 1, m) for i, m in enumerate(HIJRI_MONTHS[l]))


TOOL = {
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
}
