(function () {
  var L = document.documentElement.lang === 'ar' ? 'ar' : 'en';
  var T = {
    ar: { needDate: 'الرجاء إدخال تاريخ صحيح.', future: 'تاريخ الميلاد يأتي بعد التاريخ المحدد!', years: 'سنة', months: 'شهر', days: 'يوم', sep: '، ',
      totalMonths: 'إجمالي الأشهر', totalWeeks: 'إجمالي الأسابيع', totalDays: 'إجمالي الأيام', nextBday: 'المتبقي على عيد ميلادك', today: 'اليوم! 🎉',
      invalid: 'الرجاء إدخال قيم صحيحة.', bmi: 'مؤشر كتلة الجسم', cat: 'التصنيف', healthy: 'الوزن الصحي لطولك', kg: 'كغ',
      under: 'نقص في الوزن', normal: 'وزن طبيعي', over: 'زيادة في الوزن', obese: 'سمنة', of: 'من', increase: 'زيادة', decrease: 'انخفاض', diff: 'الفرق',
      monthly: 'القسط الشهري', nMonths: 'عدد الأقساط', financed: 'المبلغ المموّل', profit: 'مبلغ الربح', totalInst: 'إجمالي الأقساط',
      totalPrice: 'إجمالي سعر الشراء (مع الدفعة الأولى)', apr: 'النسبة السنوية الفعلية المكافئة (تقريبية)', downErr: 'الدفعة الأولى يجب أن تكون أقل من سعر السلعة.',
      words: 'الكلمات', chars: 'الأحرف', charsNo: 'الأحرف بدون مسافات', sentences: 'الجمل', paras: 'الفقرات', read: 'وقت القراءة التقريبي', min: 'دقيقة', notFound: 'تعذّر التحويل، تحقق من التاريخ الهجري.' },
    en: { needDate: 'Please enter a valid date.', future: 'The birth date is after the selected date!', years: 'years', months: 'months', days: 'days', sep: ', ',
      totalMonths: 'Total months', totalWeeks: 'Total weeks', totalDays: 'Total days', nextBday: 'Until your next birthday', today: 'Today! 🎉',
      invalid: 'Please enter valid values.', bmi: 'Body Mass Index', cat: 'Category', healthy: 'Healthy weight for your height', kg: 'kg',
      under: 'Underweight', normal: 'Normal weight', over: 'Overweight', obese: 'Obesity', of: 'of', increase: 'increase', decrease: 'decrease', diff: 'Difference',
      monthly: 'Monthly installment', nMonths: 'Number of installments', financed: 'Financed amount', profit: 'Profit amount', totalInst: 'Total installments',
      totalPrice: 'Total purchase price (incl. down payment)', apr: 'Equivalent effective annual rate (approx.)', downErr: 'The down payment must be less than the item price.',
      words: 'Words', chars: 'Characters', charsNo: 'Characters without spaces', sentences: 'Sentences', paras: 'Paragraphs', read: 'Estimated reading time', min: 'min', notFound: 'Could not convert, please check the Hijri date.' }
  };
  function t(k) { return T[L][k]; }
  function nf(n, d) { return Number(n).toLocaleString(L === 'ar' ? 'ar-u-nu-latn' : 'en-US', { maximumFractionDigits: d === undefined ? 2 : d }); }
  function $(id) { return document.getElementById(id); }
  function show(html, id) { var o = $(id || 'out'); if (!o) return; o.innerHTML = html; o.hidden = false; }
  function row(k, v) { return '<div class="r"><span>' + k + '</span><b>' + v + '</b></div>'; }
  function err(m, id) { show('<p class="err">' + m + '</p>', id); }
  function num(id) { var e = $(id); if (!e) return NaN; var v = e.value; return v === '' ? NaN : parseFloat(v); }
  var DAY = 864e5;

  var HP = null;
  function hp(d) {
    if (!HP) HP = new Intl.DateTimeFormat('en-u-ca-islamic-umalqura-nu-latn', { day: 'numeric', month: 'numeric', year: 'numeric', timeZone: 'UTC' });
    var o = {};
    HP.formatToParts(d).forEach(function (p) { if (p.type === 'day' || p.type === 'month' || p.type === 'year') o[p.type] = parseInt(p.value, 10); });
    return o;
  }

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
      var est = Date.UTC(622, 6, 16) + ((Y - 1) * 354.36707 + (M - 1) * 29.530588 + (D - 1)) * DAY;
      for (var i = 0; i <= 60; i++) {
        for (var s = -1; s <= 1; s += 2) {
          var d = new Date(Math.floor(est / DAY) * DAY + s * i * DAY), p = hp(d);
          if (p.year === Y && p.month === M && p.day === D) {
            var f = new Intl.DateTimeFormat(L === 'ar' ? 'ar-u-nu-latn' : 'en-US', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
            return show('<p class="big">' + f.format(d) + '</p>', 'out2');
          }
        }
      }
      err(t('notFound'), 'out2');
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
        for (var k = 0; k < 100; k++) { var i = (lo + hi) / 2, pay = F * i / (1 - Math.pow(1 + i, -n)); if (pay > M) hi = i; else lo = i; }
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
    }
  };

  document.querySelectorAll('form.f').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var b = f.querySelector('[data-run]');
      if (b && tools[b.getAttribute('data-run')]) tools[b.getAttribute('data-run')]();
    });
  });
  if ($('txt')) { $('txt').addEventListener('input', tools.words); tools.words(); }
})();
