(function () {
  var L = document.documentElement.lang === 'ar' ? 'ar' : 'en';
  var T = {
    ar: { needDate: 'الرجاء إدخال تاريخ صحيح.', future: 'تاريخ الميلاد يأتي بعد التاريخ المحدد!', years: 'سنة', months: 'شهر', days: 'يوم', weeks: 'أسبوع', sep: '، ',
      totalMonths: 'إجمالي الأشهر', totalWeeks: 'إجمالي الأسابيع', totalDays: 'إجمالي الأيام', nextBday: 'المتبقي على عيد ميلادك', today: 'اليوم! 🎉',
      invalid: 'الرجاء إدخال قيم صحيحة.', bmi: 'مؤشر كتلة الجسم', cat: 'التصنيف', healthy: 'الوزن الصحي لطولك', kg: 'كغ',
      under: 'نقص في الوزن', normal: 'وزن طبيعي', over: 'زيادة في الوزن', obese: 'سمنة', of: 'من', increase: 'زيادة', decrease: 'انخفاض', diff: 'الفرق',
      monthly: 'القسط الشهري', nMonths: 'عدد الأقساط', financed: 'المبلغ المموَّل', profit: 'مبلغ الربح', totalInst: 'إجمالي الأقساط (سعر البيع المؤجل)',
      totalPrice: 'إجمالي سعر الشراء (مع الدفعة الأولى)', apr: 'المعدل السنوي المكافئ (APR تقريبي)', downErr: 'الدفعة الأولى يجب أن تكون أقل من سعر السلعة.',
      words: 'الكلمات', chars: 'الأحرف', charsNo: 'الأحرف بدون مسافات', sentences: 'الجمل', paras: 'الفقرات', read: 'وقت القراءة التقريبي', min: 'دقيقة', notFound: 'تعذّر التحويل، تحقق من التاريخ الهجري.',
      needGold: 'أدخل سعر غرام الذهب عيار 24 لحساب النصاب.', needSilver: 'أدخل سعر غرام الفضة لحساب النصاب.', zakatDue: 'الزكاة الواجبة', noZakat: 'لم يبلغ مالك النصاب، فلا تجب فيه الزكاة.',
      zTotal: 'إجمالي المال الزكوي (بعد خصم الديون)', nisab: 'النصاب', gold: 'بالذهب 85 غ', silver: 'بالفضة 595 غ', goldVal: 'قيمة الذهب (محوَّلاً إلى عيار 24)', silverVal: 'قيمة الفضة',
      inRamadan: 'نحن في شهر رمضان المبارك — اليوم', ramadan: 'بداية شهر رمضان', fitr: 'عيد الفطر', adha: 'عيد الأضحى',
      eosAmt: 'مكافأة نهاية الخدمة', service: 'مدة الخدمة', fullAward: 'المكافأة الكاملة', ratio: 'النسبة المستحقة', endBefore: 'تاريخ النهاية يجب أن يكون بعد تاريخ البداية.',
      due: 'موعد الولادة المتوقع', conc: 'تاريخ الإخصاب التقريبي', ga: 'عمر الحمل اليوم', tri: 'المرحلة', tri1: 'الثلث الأول', tri2: 'الثلث الثاني', tri3: 'الثلث الثالث', left: 'المتبقي على الولادة', futureLmp: 'تاريخ آخر دورة لا يمكن أن يكون في المستقبل.' },
    en: { needDate: 'Please enter a valid date.', future: 'The birth date is after the selected date!', years: 'years', months: 'months', days: 'days', weeks: 'weeks', sep: ', ',
      totalMonths: 'Total months', totalWeeks: 'Total weeks', totalDays: 'Total days', nextBday: 'Until your next birthday', today: 'Today! 🎉',
      invalid: 'Please enter valid values.', bmi: 'Body Mass Index', cat: 'Category', healthy: 'Healthy weight for your height', kg: 'kg',
      under: 'Underweight', normal: 'Normal weight', over: 'Overweight', obese: 'Obesity', of: 'of', increase: 'increase', decrease: 'decrease', diff: 'Difference',
      monthly: 'Monthly installment', nMonths: 'Number of installments', financed: 'Financed amount', profit: 'Profit amount', totalInst: 'Total installments (deferred sale price)',
      totalPrice: 'Total purchase price (incl. down payment)', apr: 'Equivalent annual rate (approx. APR)', downErr: 'The down payment must be less than the item price.',
      words: 'Words', chars: 'Characters', charsNo: 'Characters without spaces', sentences: 'Sentences', paras: 'Paragraphs', read: 'Estimated reading time', min: 'min', notFound: 'Could not convert, please check the Hijri date.',
      needGold: 'Enter the price of one gram of 24k gold to calculate the nisab.', needSilver: 'Enter the price of one gram of silver to calculate the nisab.', zakatDue: 'Zakat due', noZakat: 'Your wealth is below the nisab, so no zakat is due.',
      zTotal: 'Total zakatable wealth (after debts)', nisab: 'Nisab', gold: 'gold 85 g', silver: 'silver 595 g', goldVal: 'Gold value (as 24k)', silverVal: 'Silver value',
      inRamadan: 'It is the blessed month of Ramadan — today is day', ramadan: 'Start of Ramadan', fitr: 'Eid al-Fitr', adha: 'Eid al-Adha',
      eosAmt: 'End-of-service award', service: 'Length of service', fullAward: 'Full award', ratio: 'Entitled share', endBefore: 'The end date must be after the start date.',
      due: 'Estimated due date', conc: 'Approximate conception date', ga: 'Pregnancy age today', tri: 'Stage', tri1: 'First trimester', tri2: 'Second trimester', tri3: 'Third trimester', left: 'Days until due date', futureLmp: 'The last period date cannot be in the future.' }
  };
  function t(k) { return T[L][k]; }
  function nf(n, d) { return Number(n).toLocaleString(L === 'ar' ? 'ar-u-nu-latn' : 'en-US', { maximumFractionDigits: d === undefined ? 2 : d }); }
  function $(id) { return document.getElementById(id); }
  function show(html, id) { var o = $(id || 'out'); if (!o) return; o.innerHTML = html; o.hidden = false; }
  function row(k, v) { return '<div class="r"><span>' + k + '</span><b>' + v + '</b></div>'; }
  function err(m, id) { show('<p class="err">' + m + '</p>', id); }
  function num(id) { var e = $(id); if (!e) return NaN; var v = e.value; return v === '' ? NaN : parseFloat(v); }
  function num0(id) { var x = num(id); return isNaN(x) ? 0 : x; }
  function pad(x) { return (x < 10 ? '0' : '') + x; }
  var DAY = 864e5;
  function fd(d) { return new Intl.DateTimeFormat(L === 'ar' ? 'ar-u-nu-latn' : 'en-US', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' }).format(d); }

  var HP = null;
  function hp(d) {
    if (!HP) HP = new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn', { day: 'numeric', month: 'numeric', year: 'numeric', timeZone: 'UTC' });
    var o = {};
    HP.formatToParts(d).forEach(function (p) { if (p.type === 'day' || p.type === 'month' || p.type === 'year') o[p.type] = parseInt(p.value, 10); });
    return o;
  }
  function h2gDate(D, M, Y) {
    var est = Date.UTC(622, 6, 16) + ((Y - 1) * 354.36707 + (M - 1) * 29.530588 + (D - 1)) * DAY;
    for (var i = 0; i <= 60; i++) {
      for (var s = -1; s <= 1; s += 2) {
        var d = new Date(Math.floor(est / DAY) * DAY + s * i * DAY), p = hp(d);
        if (p.year === Y && p.month === M && p.day === D) return d;
      }
    }
    return null;
  }

  var UNITS = {
    length: { m: 1, km: 1000, cm: 0.01, mm: 0.001, inch: 0.0254, ft: 0.3048, yd: 0.9144, mi: 1609.344, nmi: 1852 },
    mass: { kg: 1, g: 0.001, mg: 1e-6, ton: 1000, lb: 0.45359237, oz: 0.028349523125 },
    area: { m2: 1, km2: 1e6, ha: 1e4, dunam: 1000, feddan: 4200.83, acre: 4046.8564224, ft2: 0.09290304 },
    volume: { l: 1, ml: 0.001, m3: 1000, galUS: 3.785411784, galUK: 4.54609, cup: 0.2365882365 },
    temp: { C: 0, F: 0, K: 0 }
  };
  var UN = {
    m: ['متر (m)', 'Meter (m)'], km: ['كيلومتر (km)', 'Kilometer (km)'], cm: ['سنتيمتر (cm)', 'Centimeter (cm)'], mm: ['مليمتر (mm)', 'Millimeter (mm)'],
    inch: ['إنش / بوصة (in)', 'Inch (in)'], ft: ['قدم (ft)', 'Foot (ft)'], yd: ['ياردة (yd)', 'Yard (yd)'], mi: ['ميل (mi)', 'Mile (mi)'], nmi: ['ميل بحري', 'Nautical mile'],
    kg: ['كيلوغرام (kg)', 'Kilogram (kg)'], g: ['غرام (g)', 'Gram (g)'], mg: ['مليغرام (mg)', 'Milligram (mg)'], ton: ['طن (t)', 'Metric ton (t)'], lb: ['رطل / باوند (lb)', 'Pound (lb)'], oz: ['أونصة (oz)', 'Ounce (oz)'],
    m2: ['متر مربع (m²)', 'Square meter (m²)'], km2: ['كيلومتر مربع (km²)', 'Square kilometer (km²)'], ha: ['هكتار', 'Hectare'], dunam: ['دونم', 'Dunam'], feddan: ['فدان (مصري)', 'Feddan (Egypt)'], acre: ['إيكر', 'Acre'], ft2: ['قدم مربع (ft²)', 'Square foot (ft²)'],
    l: ['لتر (L)', 'Liter (L)'], ml: ['مليلتر (mL)', 'Milliliter (mL)'], m3: ['متر مكعب (m³)', 'Cubic meter (m³)'], galUS: ['غالون أمريكي', 'US gallon'], galUK: ['غالون بريطاني', 'Imperial gallon'], cup: ['كوب أمريكي', 'US cup'],
    C: ['درجة مئوية (°C)', 'Celsius (°C)'], F: ['فهرنهايت (°F)', 'Fahrenheit (°F)'], K: ['كلفن (K)', 'Kelvin (K)']
  };
  function un(k) { return UN[k][L === 'ar' ? 0 : 1]; }

  var tools = {
    age: function () {
      var v = $('dob').value; if (!v) return err(t('needDate'));
      var b = new Date(v + 'T00:00:00');
      var on = $('on').value ? new Date($('on').value + 'T00:00:00') : new Date();
      on.setHours(0, 0, 0, 0);
      if (b > on) return err(t('future'));
      var y = on.getFullYear() - b.getFullYear(), m = on.getMonth() - b.getMonth(), d = on.getDate() - b.getDate();
      if (d < 0) { m--; d += new Date(on.getFullYear(), on.getMonth(), 0).getDate(); }
      if (m < 0) { y--; m += 12; }
      var days = Math.round((on - b) / DAY);
      var nb = new Date(on.getFullYear(), b.getMonth(), b.getDate());
      if (nb < on) nb = new Date(on.getFullYear() + 1, b.getMonth(), b.getDate());
      var left = Math.round((nb - on) / DAY);
      show('<p class="big">' + y + ' ' + t('years') + t('sep') + m + ' ' + t('months') + t('sep') + d + ' ' + t('days') + '</p>' +
        row(t('totalMonths'), nf(y * 12 + m, 0)) + row(t('totalWeeks'), nf(Math.floor(days / 7), 0)) +
        row(t('totalDays'), nf(days, 0)) + row(t('nextBday'), left === 0 ? t('today') : nf(left, 0) + ' ' + t('days')));
    },
    bmi: function () {
      var w = num('w'), h = num('h') / 100;
      if (!(w > 0) || !(h > 0)) return err(t('invalid'));
      var b = w / (h * h);
      var c = b < 18.5 ? 'under' : b < 25 ? 'normal' : b < 30 ? 'over' : 'obese';
      show('<p class="big">' + t('bmi') + ': ' + nf(b, 1) + '</p>' + row(t('cat'), t(c)) +
        row(t('healthy'), nf(18.5 * h * h, 1) + ' – ' + nf(24.9 * h * h, 1) + ' ' + t('kg')));
    },
    p1: function () {
      var a = num('p1a'), b = num('p1b'); if (isNaN(a) || isNaN(b)) return err(t('invalid'), 'out1');
      show('<p class="big">' + nf(a) + '% ' + t('of') + ' ' + nf(b) + ' = ' + nf(a * b / 100, 4) + '</p>', 'out1');
    },
    p2: function () {
      var a = num('p2a'), b = num('p2b'); if (isNaN(a) || isNaN(b) || b === 0) return err(t('invalid'), 'out2');
      show('<p class="big">' + nf(a) + ' = ' + nf(a / b * 100, 4) + '% ' + t('of') + ' ' + nf(b) + '</p>', 'out2');
    },
    p3: function () {
      var a = num('p3a'), b = num('p3b'); if (isNaN(a) || isNaN(b) || a === 0) return err(t('invalid'), 'out3');
      var r = (b - a) / Math.abs(a) * 100;
      show('<p class="big">' + nf(Math.abs(r), 4) + '% ' + (r >= 0 ? t('increase') : t('decrease')) + '</p>' + row(t('diff'), nf(b - a, 4)), 'out3');
    },
    g2h: function () {
      var v = $('gdate').value; if (!v) return err(t('needDate'), 'out1');
      var d = new Date(v + 'T00:00:00Z');
      var f = new Intl.DateTimeFormat(L === 'ar' ? 'ar-SA-u-ca-islamic-umalqura-nu-latn' : 'en-u-ca-islamic-umalqura', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
      show('<p class="big">' + f.format(d) + '</p>', 'out1');
    },
    h2g: function () {
      var D = num('hd'), M = num('hm'), Y = num('hy');
      if (!(D >= 1 && D <= 30) || !(M >= 1 && M <= 12) || !(Y > 0)) return err(t('invalid'), 'out2');
      var d = h2gDate(D, M, Y);
      if (!d) return err(t('notFound'), 'out2');
      show('<p class="big">' + fd(d) + '</p>', 'out2');
    },
    murabaha: function () {
      var P = num('la'), D = num('ld'), R = num('lr'), Y = num('ly');
      if (isNaN(D)) D = 0;
      if (!(P > 0) || !(Y > 0) || isNaN(R) || R < 0 || D < 0) return err(t('invalid'));
      if (D >= P) return err(t('downErr'));
      var F = P - D, n = Math.max(1, Math.round(Y * 12));
      var profit = F * (R / 100) * Y, total = F + profit, M = total / n;
      var apr = 0;
      if (profit > 0 && n > 1) {
        var lo = 0, hi = 1;
        for (var k = 0; k < 200; k++) { var i = (lo + hi) / 2, pay = F * i / (1 - Math.pow(1 + i, -n)); if (pay > M) hi = i; else lo = i; }
        apr = lo * 1200;
      }
      show('<p class="big">' + t('monthly') + ': ' + nf(M) + '</p>' + row(t('financed'), nf(F)) + row(t('profit'), nf(profit)) +
        row(t('totalInst'), nf(total)) + row(t('totalPrice'), nf(total + D)) + row(t('nMonths'), nf(n, 0)) +
        (apr ? row(t('apr'), nf(apr, 2) + '%') : ''));
    },
    words: function () {
      var s = $('txt').value, tr = s.trim();
      var w = tr ? tr.split(/\s+/).length : 0;
      var sent = tr ? (tr.match(/[^.!?؟…]+[.!?؟…]+/g) || []).length : 0;
      if (tr && !/[.!?؟…]\s*$/.test(tr)) sent++;
      var par = tr ? tr.split(/\n+/).filter(function (x) { return x.trim(); }).length : 0;
      show(row(t('words'), nf(w, 0)) + row(t('chars'), nf(s.length, 0)) + row(t('charsNo'), nf(s.replace(/\s/g, '').length, 0)) +
        row(t('sentences'), nf(sent, 0)) + row(t('paras'), nf(par, 0)) + row(t('read'), nf(Math.max(w ? 1 : 0, Math.ceil(w / 200)), 0) + ' ' + t('min')));
    },
    zakat: function () {
      var gp = num0('zgp'), sp = num0('zsp'), k = parseFloat($('zk').value) || 24, basis = $('zn').value;
      var vals = ['zc', 'zg', 'zgp', 'zs', 'zsp', 'zt', 'zr', 'zd'].map(num0);
      if (vals.some(function (x) { return x < 0; })) return err(t('invalid'));
      var gold = num0('zg') * k / 24 * gp, silver = num0('zs') * sp;
      var total = num0('zc') + gold + silver + num0('zt') + num0('zr') - num0('zd');
      var nis = basis === 'silver' ? 595 * sp : 85 * gp;
      if (!(nis > 0)) return err(t(basis === 'silver' ? 'needSilver' : 'needGold'));
      var html = total >= nis ? '<p class="big">' + t('zakatDue') + ': ' + nf(total * 0.025) + '</p>' : '<p class="big">' + t('noZakat') + '</p>';
      html += row(t('zTotal'), nf(Math.max(total, 0))) + row(t('nisab') + ' (' + t(basis) + ')', nf(nis));
      if (gold) html += row(t('goldVal'), nf(gold));
      if (silver) html += row(t('silverVal'), nf(silver));
      show(html);
    },
    eos: function () {
      var s = $('es').value, e = $('ee').value, W = num('ew');
      if (!s || !e) return err(t('needDate'));
      if (!(W > 0)) return err(t('invalid'));
      var a = new Date(s + 'T00:00:00Z'), b = new Date(e + 'T00:00:00Z');
      if (b <= a) return err(t('endBefore'));
      var y = b.getUTCFullYear() - a.getUTCFullYear(), m = b.getUTCMonth() - a.getUTCMonth(), d = b.getUTCDate() - a.getUTCDate();
      if (d < 0) { m--; d += new Date(Date.UTC(b.getUTCFullYear(), b.getUTCMonth(), 0)).getUTCDate(); }
      if (m < 0) { y--; m += 12; }
      var Y = y + m / 12 + d / 365;
      var full = Y <= 5 ? W / 2 * Y : W / 2 * 5 + W * (Y - 5);
      var f = 1;
      if ($('er').value === 'resign') f = Y < 2 ? 0 : Y < 5 ? 1 / 3 : Y < 10 ? 2 / 3 : 1;
      show('<p class="big">' + t('eosAmt') + ': ' + nf(full * f) + '</p>' +
        row(t('service'), y + ' ' + t('years') + t('sep') + m + ' ' + t('months') + t('sep') + d + ' ' + t('days')) +
        row(t('fullAward'), nf(full)) + row(t('ratio'), nf(f * 100, 1) + '%'));
    },
    preg: function () {
      var v = $('pl').value; if (!v) return err(t('needDate'));
      var c = num('pc'); if (isNaN(c)) c = 28;
      if (c < 20 || c > 45) return err(t('invalid'));
      var l = new Date(v + 'T00:00:00Z').getTime(), adj = (c - 28) * DAY;
      var due = new Date(l + 280 * DAY + adj), conc = new Date(l + 14 * DAY + adj);
      var now = new Date(), today = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate());
      var ga = Math.floor((today - l - adj) / DAY);
      if (today < l) return err(t('futureLmp'));
      var html = '<p class="big">' + t('due') + ': ' + fd(due) + '</p>' + row(t('conc'), fd(conc));
      if (ga >= 0 && ga <= 300) {
        html += row(t('ga'), Math.floor(ga / 7) + ' ' + t('weeks') + ' + ' + (ga % 7) + ' ' + t('days')) +
          row(t('tri'), t(ga < 98 ? 'tri1' : ga < 196 ? 'tri2' : 'tri3')) +
          row(t('left'), nf(Math.max(0, Math.round((due - today) / DAY)), 0) + ' ' + t('days'));
      }
      show(html);
    }
  };

  function ramadanInit() {
    var box = $('rcd'); if (!box) return;
    var now = new Date(), today = new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate())), h = hp(today);
    function next(M, D) { var d = h2gDate(D, M, h.year); if (!d || d < today) d = h2gDate(D, M, h.year + 1); return d; }
    var ev = [['ramadan', next(9, 1)], ['fitr', next(10, 1)], ['adha', next(12, 10)]];
    function tick() {
      var n = new Date(), html = '';
      if (h.month === 9) html += '<p class="big">' + t('inRamadan') + ' ' + h.day + ' 🌙</p>';
      ev.forEach(function (e) {
        if (!e[1]) return;
        var tg = new Date(e[1].getUTCFullYear(), e[1].getUTCMonth(), e[1].getUTCDate()), ms = tg - n, val;
        if (ms <= 0) val = t('today');
        else { var s = Math.floor(ms / 1000), d = Math.floor(s / 86400); s %= 86400; val = nf(d, 0) + ' ' + t('days') + ' · ' + pad(Math.floor(s / 3600)) + ':' + pad(Math.floor(s % 3600 / 60)) + ':' + pad(s % 60); }
        html += row(t(e[0]) + '<br><small>' + fd(e[1]) + '</small>', val);
      });
      box.innerHTML = html; box.hidden = false;
    }
    tick(); setInterval(tick, 1000);
  }

  function unitsInit() {
    var c = $('uc'); if (!c) return;
    function conv() {
      var v = num('uv'); if (isNaN(v)) { $('out').hidden = true; return; }
      var a = $('uf').value, b = $('ut').value, r;
      if (c.value === 'temp') {
        var C = a === 'C' ? v : a === 'F' ? (v - 32) * 5 / 9 : v - 273.15;
        r = b === 'C' ? C : b === 'F' ? C * 9 / 5 + 32 : C + 273.15;
      } else { var u = UNITS[c.value]; r = v * u[a] / u[b]; }
      show('<p class="big">' + nf(v, 6) + ' ' + un(a) + ' = ' + nf(r, 6) + ' ' + un(b) + '</p>');
    }
    function fill() {
      var o = '';
      for (var k in UNITS[c.value]) o += '<option value="' + k + '">' + un(k) + '</option>';
      $('uf').innerHTML = o; $('ut').innerHTML = o; $('ut').selectedIndex = 1; conv();
    }
    c.addEventListener('change', fill);
    ['uv', 'uf', 'ut'].forEach(function (id) { $(id).addEventListener('input', conv); $(id).addEventListener('change', conv); });
    fill();
  }

  document.querySelectorAll('form.f').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var b = f.querySelector('[data-run]');
      if (b && tools[b.getAttribute('data-run')]) tools[b.getAttribute('data-run')]();
    });
  });
  if ($('txt')) { $('txt').addEventListener('input', tools.words); tools.words(); }
  ramadanInit();
  unitsInit();
})();
