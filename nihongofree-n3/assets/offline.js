

    // ==========================================
    // THEME MANAGEMENT (Light / Dark Mode) - UNIFIED API
    // ==========================================
    function updateThemeToggle(validTheme) {
        var toggleBtns = document.querySelectorAll('#theme-toggle, .theme-toggle-btn');
        toggleBtns.forEach(function(btn) {
            btn.setAttribute('title', validTheme === 'dark' ? 'Chuyển sang giao diện Sáng' : 'Chuyển sang giao diện Tối');
            btn.setAttribute('aria-label', validTheme === 'dark' ? 'Chuyển sang giao diện Sáng' : 'Chuyển sang giao diện Tối');
        });
    }
    window.updateThemeToggle = updateThemeToggle;

    window.setTheme = function(theme) {
        var validTheme = theme === 'dark' ? 'dark' : 'light';
        document.documentElement.dataset.theme = validTheme;
        document.documentElement.setAttribute('data-theme', validTheme);
        if (document.body) document.body.setAttribute('data-theme', validTheme);
        var root = document.getElementById('nihongofree-live-root');
        if (root) root.setAttribute('data-theme', validTheme);

        try {
            localStorage.setItem('nihongofree_theme', validTheme);
        } catch(e) {}

        updateThemeToggle(validTheme);
    };

    window.toggleTheme = function() {
        var currentTheme = document.documentElement.getAttribute('data-theme') || document.documentElement.dataset.theme || 'light';
        var nextTheme = currentTheme === 'dark' ? 'light' : 'dark';
        window.setTheme(nextTheme);
    };

    // Ensure body and toggle buttons are in sync on DOMContentLoaded
    document.addEventListener('DOMContentLoaded', function() {
        var currentTheme = document.documentElement.getAttribute('data-theme') || 'light';
        if (document.body) document.body.setAttribute('data-theme', currentTheme);
        updateThemeToggle(currentTheme);
    });

    // Single delegated listener
    if (!window._themeListenerAttached) {
        window._themeListenerAttached = true;
        document.addEventListener('click', function(e) {
            var btn = e.target.closest('#theme-toggle, .theme-toggle-btn');
            if (btn) {
                e.preventDefault();
                e.stopPropagation();
                window.toggleTheme();
            }
        });
    }


    // Web Speech API for native Japanese pronunciation
    window.nihongoSpeak = function(text) {
        if (!('speechSynthesis' in window)) {
            alert('Trình duyệt của bạn chưa hỗ trợ Web Speech API.');
            return;
        }
        window.speechSynthesis.cancel();
        var u = new SpeechSynthesisUtterance(text);
        u.lang = 'ja-JP';
        u.rate = 0.85;
        window.speechSynthesis.speak(u);
    };

    // Toggle Romaji visibility
    window.toggleRomaji = function() {
        document.body.classList.toggle('show-romaji');
        var isShow = document.body.classList.contains('show-romaji');
        var btns = document.querySelectorAll('.btn-toggle-romaji');
        btns.forEach(function(b) {
            b.textContent = isShow ? '👁️ Ẩn Romaji' : '👁️ Hiện Romaji';
        });
        try {
            localStorage.setItem('nhf_show_romaji', isShow ? '1' : '0');
        } catch(e) {}
    };

    // Toggle Furigana visibility
    window.toggleFurigana = function() {
        document.body.classList.toggle('hide-furigana');
        var isHide = document.body.classList.contains('hide-furigana');
        var btns = document.querySelectorAll('.btn-toggle-furigana');
        btns.forEach(function(b) {
            b.textContent = isHide ? '👁️ Hiện Furigana' : '👁️ Ẩn Furigana';
        });
        try {
            localStorage.setItem('nhf_hide_furigana', isHide ? '1' : '0');
        } catch(e) {}
    };

    // Restore preferences
    document.addEventListener('DOMContentLoaded', function() {
        try {
            if (localStorage.getItem('nhf_show_romaji') === '1') {
                document.body.classList.add('show-romaji');
                var btns = document.querySelectorAll('.btn-toggle-romaji');
                btns.forEach(function(b) { b.textContent = '👁️ Ẩn Romaji'; });
            }
            if (localStorage.getItem('nhf_hide_furigana') === '1') {
                document.body.classList.add('hide-furigana');
                var btnsF = document.querySelectorAll('.btn-toggle-furigana');
                btnsF.forEach(function(b) { b.textContent = '👁️ Hiện Furigana'; });
            }
        } catch(e) {}
    });

    // Interactive Quiz Handler
    window.selectQuizOpt = function(btn, isCorrect, feedbackText) {
        var card = btn.closest('.nhf-quiz-card');
        if (!card) return;
        var opts = card.querySelectorAll('.nhf-quiz-opt');
        opts.forEach(function(o) {
            o.disabled = true;
            o.classList.remove('correct', 'incorrect');
        });
        if (isCorrect) {
            btn.classList.add('correct');
        } else {
            btn.classList.add('incorrect');
            opts.forEach(function(o) {
                if (o.getAttribute('data-correct') === 'true') {
                    o.classList.add('correct');
                }
            });
        }
        var fb = card.querySelector('.nhf-quiz-feedback');
        if (fb) {
            fb.classList.add('show');
            fb.classList.toggle('is-correct', isCorrect);
            fb.classList.toggle('is-wrong', !isCorrect);
            fb.innerHTML = (isCorrect ? '<strong>✅ Chính xác!</strong> ' : '<strong>❌ Chưa đúng!</strong> ') + feedbackText;
        }
    };

    // Verb Conjugator Data and Logic (Te-form)
    window.VERB_DB = {
        '買う': { group: 'Nhóm 1 (Godan)', te: '買って (katte)', rule: 'Đuôi [い/u] biến thành [って]', mean: 'Mua', speech: 'かって' },
        '行く': { group: 'Nhóm 1 (Ngoại lệ)', te: '行って (itte)', rule: 'Ngoại lệ đặc biệt: 行く biến thành [行って] thay vì iite', mean: 'Đi', speech: 'いって' },
        '待つ': { group: 'Nhóm 1 (Godan)', te: '待って (matte)', rule: 'Đuôi [ち/tsu] biến thành [って]', mean: 'Chờ, đợi', speech: 'まって' },
        '帰る': { group: 'Nhóm 1 (Đặc biệt)', te: '帰って (kaette)', rule: 'Động từ Nhóm 1 đuôi [り/ru] biến thành [って]', mean: 'Về nhà', speech: 'かえって' },
        '飲む': { group: 'Nhóm 1 (Godan)', te: '飲んで (nonde)', rule: 'Đuôi [み/mu] biến thành [んで]', mean: 'Uống', speech: 'のんで' },
        '書く': { group: 'Nhóm 1 (Godan)', te: '書いて (kaite)', rule: 'Đuôi [き/ku] biến thành [いて]', mean: 'Viết', speech: 'かite' },
        '泳ぐ': { group: 'Nhóm 1 (Godan)', te: '泳いで (oyoide)', rule: 'Đuôi [ぎ/gu] biến thành [いで]', mean: 'Bơi', speech: 'およいで' },
        '話す': { group: 'Nhóm 1 (Godan)', te: '話して (hanashite)', rule: 'Đuôi [し/su] biến thành [して]', mean: 'Nói chuyện', speech: 'はなして' },
        '食べる': { group: 'Nhóm 2 (Ichidan)', te: '食べて (tabete)', rule: 'Bỏ [ます/る] thêm [て]', mean: 'Ăn', speech: 'たべて' },
        '見る': { group: 'Nhóm 2 (Ichidan)', te: '見て (mite)', rule: 'Bỏ [ます/る] thêm [て]', mean: 'Nhìn, xem', speech: 'みて' },
        '起きる': { group: 'Nhóm 2 (Ichidan)', te: '起きて (okite)', rule: 'Bỏ [ます/る] thêm [て]', mean: 'Thức dậy', speech: 'おきて' },
        '来る': { group: 'Nhóm 3 (Bất quy tắc)', te: '来て (kite)', rule: 'Động từ bất quy tắc: くる biến thành きて', mean: 'Đến', speech: 'きて' },
        'する': { group: 'Nhóm 3 (Bất quy tắc)', te: 'して (shite)', rule: 'Động từ bất quy tắc: する biến thành して', mean: 'Làm', speech: 'して' }
    };

    window.selectSampleVerb = function(verb) {
        if (!verb || !window.VERB_DB[verb]) return;
        var inp = document.getElementById('te-verb-input');
        if (inp) inp.value = verb;
        var d = window.VERB_DB[verb];
        var elOrig = document.getElementById('res-original');
        var elGrp = document.getElementById('res-group');
        var elTe = document.getElementById('res-te');
        var elRule = document.getElementById('res-rule');
        var elMean = document.getElementById('res-meaning');
        if (elOrig) elOrig.textContent = verb;
        if (elGrp) elGrp.textContent = d.group;
        if (elTe) {
            elTe.textContent = d.te + ' ';
            var btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'btn-speak';
            btn.textContent = '🔊 Nghe';
            btn.onclick = function() { window.nihongoSpeak(d.speech); };
            elTe.appendChild(btn);
        }
        if (elRule) elRule.textContent = d.rule;
        if (elMean) elMean.textContent = d.mean;
    };

    window.conjugateVerbInput = function() {
        var inp = document.getElementById('te-verb-input');
        if (!inp) return;
        var val = inp.value.trim();
        if (!val) {
            alert('Vui lòng nhập hoặc chọn một động từ.');
            return;
        }
        if (window.VERB_DB[val]) {
            window.selectSampleVerb(val);
        } else {
            var te = '';
            var rule = '';
            var grp = 'Nhóm 1';
            if (val.endsWith('る') || val.endsWith('ます')) {
                te = val.slice(0, -1) + 'て';
                grp = 'Nhóm 2 (Dự đoán)';
                rule = 'Bỏ đuôi thêm [て]';
            } else {
                te = val + 'て';
                rule = 'Quy tắc chuyển đuôi';
            }
            var elOrig = document.getElementById('res-original');
            var elGrp = document.getElementById('res-group');
            var elTe = document.getElementById('res-te');
            var elRule = document.getElementById('res-rule');
            var elMean = document.getElementById('res-meaning');
            if (elOrig) elOrig.textContent = val;
            if (elGrp) elGrp.textContent = grp;
            if (elTe) elTe.textContent = te;
            if (elRule) elRule.textContent = rule;
            if (elMean) elMean.textContent = 'Đang cập nhật từ điển';
        }
    };

    // Verb Conjugator Data and Logic (Nai-form)
    window.NAI_VERB_DB = {
        '買う': { group: 'Nhóm 1 (Godan)', nai: '買わない (kawanai)', rule: 'Đuôi [い/u] biến thành [わ/wa] + ない', mean: 'Không mua', speech: 'かわない' },
        '会う': { group: 'Nhóm 1 (Godan)', nai: '会わない (awanai)', rule: 'Đuôi [い/u] biến thành [わ/wa] + ない', mean: 'Không gặp', speech: 'あわない' },
        '言う': { group: 'Nhóm 1 (Godan)', nai: '言わない (iwanai)', rule: 'Đuôi [い/u] biến thành [わ/wa] + ない', mean: 'Không nói', speech: 'いわない' },
        '待つ': { group: 'Nhóm 1 (Godan)', nai: '待たない (matanai)', rule: 'Đuôi [ち/tsu] biến thành [た/ta] + ない', mean: 'Không chờ', speech: 'またない' },
        '帰る': { group: 'Nhóm 1 (Đặc biệt)', nai: '帰らない (kaeranai)', rule: 'Động từ Nhóm 1 đuôi [り/ru] biến thành [ら/ra] + ない', mean: 'Không về', speech: 'かえらない' },
        '飲む': { group: 'Nhóm 1 (Godan)', nai: '飲まない (nomanai)', rule: 'Đuôi [み/mu] biến thành [ま/ma] + ない', mean: 'Không uống', speech: 'のまない' },
        '読む': { group: 'Nhóm 1 (Godan)', nai: '読まない (yomanai)', rule: 'Đuôi [み/mu] biến thành [ま/ma] + ない', mean: 'Không đọc', speech: 'よまない' },
        '書く': { group: 'Nhóm 1 (Godan)', nai: '書かない (kakanai)', rule: 'Đuôi [き/ku] biến thành [か/ka] + ない', mean: 'Không viết', speech: 'かかない' },
        '行く': { group: 'Nhóm 1 (Godan)', nai: '行かない (ikanai)', rule: 'Đuôi [き/ku] biến thành [か/ka] + ない (chia bình thường)', mean: 'Không đi', speech: 'いかない' },
        '泳ぐ': { group: 'Nhóm 1 (Godan)', nai: '泳がない (oyoganai)', rule: 'Đuôi [ぎ/gu] biến thành [が/ga] + ない', mean: 'Không bơi', speech: 'およがない' },
        '話す': { group: 'Nhóm 1 (Godan)', nai: '話さない (hanasanai)', rule: 'Đuôi [し/su] biến thành [さ/sa] + ない', mean: 'Không nói', speech: 'はなさない' },
        'ある': { group: 'Nhóm 1 (Ngoại lệ tối thượng)', nai: 'ない (nai)', rule: 'Ngoại lệ đặc biệt: ある phủ định biến thành [ない]', mean: 'Không có', speech: 'ない' },
        '食べる': { group: 'Nhóm 2 (Ichidan)', nai: '食べない (tabenai)', rule: 'Bỏ [ます/る] thêm [ない]', mean: 'Không ăn', speech: 'たべない' },
        '見る': { group: 'Nhóm 2 (Ichidan)', nai: '見ない (minai)', rule: 'Bỏ [ます/る] thêm [ない]', mean: 'Không nhìn', speech: 'みない' },
        '起きる': { group: 'Nhóm 2 (Ichidan)', nai: '起きない (okinai)', rule: 'Bỏ [ます/る] thêm [ない]', mean: 'Không thức dậy', speech: 'おきない' },
        '寝る': { group: 'Nhóm 2 (Ichidan)', nai: '寝ない (nenai)', rule: 'Bỏ [ます/る] thêm [ない]', mean: 'Không ngủ', speech: 'ねない' },
        '来る': { group: 'Nhóm 3 (Bất quy tắc)', nai: '来ない (こない - konai)', rule: 'Động từ bất quy tắc: くる đọc là [こない]', mean: 'Không đến', speech: 'こない' },
        'する': { group: 'Nhóm 3 (Bất quy tắc)', nai: 'しない (shinai)', rule: 'Động từ bất quy tắc: する biến thành [しない]', mean: 'Không làm', speech: 'しない' },
        '勉強する': { group: 'Nhóm 3 (Bất quy tắc)', nai: '勉強しない (benkyoushinai)', rule: 'Danh động từ: する biến thành [しない]', mean: 'Không học', speech: 'べんきょうしない' }
    };

    window.selectNaiSampleVerb = function(verb) {
        if (!verb || !window.NAI_VERB_DB[verb]) return;
        var inp = document.getElementById('nai-verb-input');
        if (inp) inp.value = verb;
        var d = window.NAI_VERB_DB[verb];
        var elOrig = document.getElementById('nai-res-original');
        var elGrp = document.getElementById('nai-res-group');
        var elNai = document.getElementById('nai-res-nai');
        var elRule = document.getElementById('nai-res-rule');
        var elMean = document.getElementById('nai-res-meaning');
        if (elOrig) elOrig.textContent = verb;
        if (elGrp) elGrp.textContent = d.group;
        if (elNai) {
            elNai.textContent = d.nai + ' ';
            var btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'btn-speak';
            btn.textContent = '🔊 Nghe';
            btn.onclick = function() { window.nihongoSpeak(d.speech); };
            elNai.appendChild(btn);
        }
        if (elRule) elRule.textContent = d.rule;
        if (elMean) elMean.textContent = d.mean;
    };

    window.conjugateNaiVerbInput = function() {
        var inp = document.getElementById('nai-verb-input');
        if (!inp) return;
        var val = inp.value.trim();
        if (!val) {
            alert('Vui lòng nhập hoặc chọn một động từ.');
            return;
        }
        if (window.NAI_VERB_DB[val]) {
            window.selectNaiSampleVerb(val);
        } else {
            var nai = '';
            var rule = '';
            var grp = 'Nhóm 1';
            if (val.endsWith('る') || val.endsWith('ます')) {
                nai = val.slice(0, -1) + 'ない';
                grp = 'Nhóm 2 (Dự đoán)';
                rule = 'Bỏ đuôi thêm [ない]';
            } else {
                nai = val + 'ない';
                rule = 'Quy tắc chuyển đuôi sang cột [a]';
            }
            var elOrig = document.getElementById('nai-res-original');
            var elGrp = document.getElementById('nai-res-group');
            var elNai = document.getElementById('nai-res-nai');
            var elRule = document.getElementById('nai-res-rule');
            var elMean = document.getElementById('nai-res-meaning');
            if (elOrig) elOrig.textContent = val;
            if (elGrp) elGrp.textContent = grp;
            if (elNai) elNai.textContent = nai;
            if (elRule) elRule.textContent = rule;
            if (elMean) elMean.textContent = 'Đang cập nhật từ điển';
        }
    };
    
    // Kanji Flashcard Deck and Logic
    window.KANJI_DECK = [
      { kanji: '日', han: 'NHẤT', on: 'NICHI, JITSU', kun: 'hi, -bi, -ka', jukugo: '日本 (Nihon), 日曜日 (Nichiyoubi)', mean: 'Mặt trời, ngày', audio: 'にほん' },
      { kanji: '月', han: 'NGUYỆT', on: 'GETSU, GATSU', kun: 'tsuki', jukugo: '一月 (Ichigatsu), 月曜日 (Getsuyoubi)', mean: 'Mặt trăng, tháng', audio: 'つき' },
      { kanji: '木', han: 'MỘC', on: 'MOKU, BOKU', kun: 'ki', jukugo: '木曜日 (Mokuyoubi), 大木 (Taiboku)', mean: 'Cây cối, gỗ', audio: 'き' },
      { kanji: '山', han: 'SƠN / SAN', on: 'SAN', kun: 'yama', jukugo: '富士山 (Fujisan), 火山 (Kazan)', mean: 'Núi', audio: 'やま' },
      { kanji: '川', han: 'XUYÊN', on: 'SEN', kun: 'kawa', jukugo: 'ナイル川 (Nairu-gawa), 河川 (Kasen)', mean: 'Sông suối', audio: 'かわ' },
      { kanji: '人', han: 'NHÂN', on: 'JIN, NIN', kun: 'hito', jukugo: '日本人 (Nihonjin), 三人 (Sannin)', mean: 'Con người', audio: 'ひと' },
      { kanji: '学', han: 'HỌC', on: 'GAKU', kun: 'mana-bu', jukugo: '学生 (Gakusei), 大学 (Daigaku)', mean: 'Học tập, trường học', audio: 'がくせい' },
      { kanji: '生', han: 'SINH', on: 'SEI, SHOU', kun: 'i-kiru, u-mareru', jukugo: '先生 (Sensei), 生活 (Seikatsu)', mean: 'Sinh ra, sống', audio: 'せんせい' },
      { kanji: '先', han: 'TIÊN', on: 'SEN', kun: 'saki', jukugo: '先月 (Sengetsu), 先週 (Senshuu)', mean: 'Trước, đi trước', audio: 'せんげつ' },
      { kanji: '本', han: 'BẢN / BỔN', on: 'HON', kun: 'moto', jukugo: '本屋 (Hon-ya), 日本 (Nihon)', mean: 'Sách, gốc rễ', audio: 'ほん' },
      { kanji: '年', han: 'NIÊN', on: 'NEN', kun: 'toshi', jukugo: '今年 (Kotoshi), 来年 (Rainen)', mean: 'Năm, tuổi', audio: 'ことし' },
      { kanji: '大', han: 'ĐẠI', on: 'DAI, TAI', kun: 'oo-kii', jukugo: '大きい (Ookii), 大学 (Daigaku)', mean: 'To lớn', audio: 'おおきい' },
      { kanji: '小', han: 'TIỂU', on: 'SHOU', kun: 'chii-sai, ko-', jukugo: '小さい (Chiisai), 小学校 (Shougakkou)', mean: 'Nhỏ bé', audio: 'ちいさい' },
      { kanji: '中', han: 'TRUNG', on: 'CHUU', kun: 'naka', jukugo: '中国 (Chuugoku), 一日中 (Ichinichijuu)', mean: 'Ở giữa, bên trong', audio: 'なか' },
      { kanji: '国', han: 'QUỐC', on: 'KOKU', kun: 'kuni', jukugo: '外国 (Gaikoku), 国際 (Kokusai)', mean: 'Đất nước, quốc gia', audio: 'くに' },
      { kanji: '上', han: 'THƯỢNG', on: 'JOU', kun: 'ue, a-garu', jukugo: '上着 (Uwagi), 上手 (Jouzu)', mean: 'Ở trên, lên', audio: 'うえ' },
      { kanji: '下', han: 'HẠ', on: 'KA, GE', kun: 'shita, sa-garu', jukugo: '地下鉄 (Chikatetsu), 下手 (Heta)', mean: 'Ở dưới, xuống', audio: 'した' },
      { kanji: '前', han: 'TIỀN', on: 'ZEN', kun: 'mae', jukugo: '午前 (Gozen), 前半 (Zenhan)', mean: 'Phía trước, trước đây', audio: 'まえ' },
      { kanji: '後', han: 'HẬU', on: 'GO, KOU', kun: 'ushi-ro, ato', jukugo: '午後 (Gogo), 後ろ (Ushiro)', mean: 'Phía sau, sau này', audio: 'うしろ' },
      { kanji: '時', han: 'THỜI', on: 'JI', kun: 'toki', jukugo: '時間 (Jikan), 一時 (Ichiji)', mean: 'Thời gian, giờ', audio: 'じかん' }
    ];

    window.fcIndex = 0;
    window.isFlipped = false;
    window.CURRENT_FC_AUDIO = window.KANJI_DECK ? window.KANJI_DECK[0].audio : '';

    window.renderCard = function() {
      if (!window.KANJI_DECK || !document.getElementById('kanji-flashcard')) return;
      var card = window.KANJI_DECK[window.fcIndex];
      window.CURRENT_FC_AUDIO = card.audio;
      var elCnt = document.getElementById('fc-counter');
      var elK = document.getElementById('fc-kanji');
      var elH = document.getElementById('fc-hanviet');
      var elOn = document.getElementById('fc-on');
      var elKun = document.getElementById('fc-kun');
      var elJuk = document.getElementById('fc-jukugo');
      var elM = document.getElementById('fc-meaning');
      if (elCnt) elCnt.textContent = (window.fcIndex + 1) + ' / ' + window.KANJI_DECK.length + ' Kanji Cốt Lõi';
      if (elK) elK.textContent = card.kanji;
      if (elH) elH.textContent = card.han;
      if (elOn) elOn.textContent = card.on;
      if (elKun) elKun.textContent = card.kun;
      if (elJuk) elJuk.textContent = card.jukugo;
      if (elM) elM.textContent = card.mean;
      
      window.isFlipped = false;
      var f = document.getElementById('card-front');
      var b = document.getElementById('card-back');
      if (f) f.style.display = 'block';
      if (b) b.style.display = 'none';
    };

    window.flipKanjiCard = function() {
      window.isFlipped = !window.isFlipped;
      var f = document.getElementById('card-front');
      var b = document.getElementById('card-back');
      if (f) f.style.display = window.isFlipped ? 'none' : 'block';
      if (b) b.style.display = window.isFlipped ? 'block' : 'none';
    };

    window.nextKanjiCard = function() {
      if (!window.KANJI_DECK) return;
      window.fcIndex = (window.fcIndex + 1) % window.KANJI_DECK.length;
      window.renderCard();
    };

    window.prevKanjiCard = function() {
      if (!window.KANJI_DECK) return;
      window.fcIndex = (window.fcIndex - 1 + window.KANJI_DECK.length) % window.KANJI_DECK.length;
      window.renderCard();
    };

    // Auto-init flashcard on DOMContentLoaded if present
    document.addEventListener('DOMContentLoaded', function() {
      if (document.getElementById('kanji-flashcard')) {
        window.renderCard();
      }
    });

    
    // Verb Conjugator Data and Logic (Jishokei - Dictionary form)
    window.JISHO_VERB_DB = {
        '買います': { group: 'Nhóm 1 (Godan)', jisho: '買う (kau)', rule: 'Chuyển hàng [い] thành hàng [う]: かい -> かう', mean: 'Mua', speech: 'かう' },
        '行きます': { group: 'Nhóm 1 (Godan)', jisho: '行く (iku)', rule: 'Chuyển hàng [い] thành hàng [う]: いき -> いく', mean: 'Đi', speech: 'いく' },
        '待ちます': { group: 'Nhóm 1 (Godan)', jisho: '待つ (matsu)', rule: 'Chuyển hàng [い] thành hàng [う]: まち -> まつ', mean: 'Chờ, đợi', speech: 'まつ' },
        '帰ります': { group: 'Nhóm 1 (Đặc biệt)', jisho: '帰る (kaeru)', rule: 'Động từ nhóm 1 đuôi eru: かえり -> かえる', mean: 'Về nhà', speech: 'かえる' },
        '飲みます': { group: 'Nhóm 1 (Godan)', jisho: '飲む (nomu)', rule: 'Chuyển hàng [い] thành hàng [う]: のみ -> のむ', mean: 'Uống', speech: 'nomu' },
        '読みます': { group: 'Nhóm 1 (Godan)', jisho: '読む (yomu)', rule: 'Chuyển hàng [い] thành hàng [う]: よみ -> よむ', mean: 'Đọc', speech: 'よむ' },
        '書きます': { group: 'Nhóm 1 (Godan)', jisho: '書く (kaku)', rule: 'Chuyển hàng [い] thành hàng [う]: かき -> かく', mean: 'Viết', speech: 'かく' },
        '泳ぎます': { group: 'Nhóm 1 (Godan)', jisho: '泳ぐ (oyogu)', rule: 'Chuyển hàng [い] thành hàng [う]: およぎ -> およぐ', mean: 'Bơi', speech: 'およぐ' },
        '話します': { group: 'Nhóm 1 (Godan)', jisho: '話す (hanasu)', rule: 'Chuyển hàng [い] thành hàng [う]: はなし -> はなす', mean: 'Nói chuyện', speech: 'はなす' },
        '遊びます': { group: 'Nhóm 1 (Godan)', jisho: '遊ぶ (asobu)', rule: 'Chuyển hàng [い] thành hàng [う]: あそび -> あそぶ', mean: 'Chơi', speech: 'あそぶ' },
        '食べます': { group: 'Nhóm 2 (Ichidan)', jisho: '食べる (taberu)', rule: 'Bỏ ます thêm る: たべ -> たべる', mean: 'Ăn', speech: 'たべる' },
        '見ます': { group: 'Nhóm 2 (Ichidan)', jisho: '見る (miru)', rule: 'Bỏ ます thêm る: み -> みる', mean: 'Nhìn, xem', speech: 'みる' },
        '起きます': { group: 'Nhóm 2 (Ichidan)', jisho: '起きる (okiru)', rule: 'Bỏ ます thêm る: おき -> おきる', mean: 'Thức dậy', speech: 'おきる' },
        '寝ます': { group: 'Nhóm 2 (Ichidan)', jisho: '寝る (neru)', rule: 'Bỏ ます thêm る: ね -> ねる', mean: 'Ngủ', speech: 'ねる' },
        '借ります': { group: 'Nhóm 2 (Ichidan)', jisho: '借りる (kariru)', rule: 'Bỏ ます thêm る: かり -> かりる', mean: 'Vay, mượn', speech: 'かりる' },
        '来ます': { group: 'Nhóm 3 (Bất quy tắc)', jisho: '来る (くる - kuru)', rule: 'Động từ bất quy tắc: きます -> くる', mean: 'Đến', speech: 'くる' },
        'します': { group: 'Nhóm 3 (Bất quy tắc)', jisho: 'する (suru)', rule: 'Động từ bất quy tắc: します -> する', mean: 'Làm', speech: 'する' },
        '勉強します': { group: 'Nhóm 3 (Bất quy tắc)', jisho: '勉強する (benkyousuru)', rule: 'Danh động từ: します -> する', mean: 'Học', speech: 'べんきょうする' }
    };

    window.selectJishoSampleVerb = function(verb) {
        if (!verb || !window.JISHO_VERB_DB[verb]) return;
        var inp = document.getElementById('jisho-verb-input');
        if (inp) inp.value = verb;
        var d = window.JISHO_VERB_DB[verb];
        var elOrig = document.getElementById('jisho-res-original');
        var elGrp = document.getElementById('jisho-res-group');
        var elJisho = document.getElementById('jisho-res-jisho');
        var elRule = document.getElementById('jisho-res-rule');
        var elMean = document.getElementById('jisho-res-meaning');
        if (elOrig) elOrig.textContent = verb;
        if (elGrp) elGrp.textContent = d.group;
        if (elJisho) {
            elJisho.textContent = d.jisho + ' ';
            var btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'btn-speak';
            btn.textContent = '🔊 Nghe';
            btn.onclick = function() { window.nihongoSpeak(d.speech); };
            elJisho.appendChild(btn);
        }
        if (elRule) elRule.textContent = d.rule;
        if (elMean) elMean.textContent = d.mean;
    };

    window.conjugateJishoVerbInput = function() {
        var inp = document.getElementById('jisho-verb-input');
        if (!inp) return;
        var val = inp.value.trim();
        if (!val) {
            alert('Vui lòng nhập hoặc chọn một động từ thể ます.');
            return;
        }
        if (window.JISHO_VERB_DB[val]) {
            window.selectJishoSampleVerb(val);
        } else {
            var jisho = '';
            var rule = '';
            var grp = 'Nhóm 1';
            if (val.endsWith('ます')) {
                var stem = val.slice(0, -2);
                var last = stem.slice(-1);
                var prefix = stem.slice(0, -1);
                var mapU = {'い':'う','き':'く','ぎ':'ぐ','し':'す','ち':'つ','に':'ぬ','ひ':'ふ','び':'ぶ','み':'む','り':'る'};
                if (mapU[last]) {
                    jisho = prefix + mapU[last];
                    rule = 'Đổi âm cột [i] (' + last + ') sang cột [u] (' + mapU[last] + ')';
                } else {
                    jisho = stem + 'る';
                    grp = 'Nhóm 2';
                    rule = 'Bỏ ます thêm る';
                }
            } else {
                jisho = val;
                rule = 'Giữ nguyên hoặc đã là thể từ điển';
            }
            var elOrig = document.getElementById('jisho-res-original');
            var elGrp = document.getElementById('jisho-res-group');
            var elJisho = document.getElementById('jisho-res-jisho');
            var elRule = document.getElementById('jisho-res-rule');
            var elMean = document.getElementById('jisho-res-meaning');
            if (elOrig) elOrig.textContent = val;
            if (elGrp) elGrp.textContent = grp;
            if (elJisho) elJisho.textContent = jisho;
            if (elRule) elRule.textContent = rule;
            if (elMean) elMean.textContent = 'Đang cập nhật từ điển';
        }
    };

    
    // Verb Conjugator Data and Logic (Ta-form - Quá khứ ngắn)
    window.TA_VERB_DB = {
        '買う': { group: 'Nhóm 1 (Godan)', ta: '買った (katta)', rule: 'Đuôi [い/u] biến thành [った]', mean: 'Đã mua', speech: 'かった' },
        '行く': { group: 'Nhóm 1 (Ngoại lệ)', ta: '行った (itta)', rule: 'Ngoại lệ đặc biệt: 行く biến thành [行った] thay vì iita', mean: 'Đã đi', speech: 'いった' },
        '待つ': { group: 'Nhóm 1 (Godan)', ta: '待った (matta)', rule: 'Đuôi [ち/tsu] biến thành [った]', mean: 'Đã chờ', speech: 'まった' },
        '帰る': { group: 'Nhóm 1 (Đặc biệt)', ta: '帰った (kaetta)', rule: 'Động từ Nhóm 1 đuôi [り/ru] biến thành [った]', mean: 'Đã về', speech: 'かえった' },
        '飲む': { group: 'Nhóm 1 (Godan)', ta: '飲んだ (nonda)', rule: 'Đuôi [み/mu] biến thành [んだ]', mean: 'Đã uống', speech: 'のんだ' },
        '読む': { group: 'Nhóm 1 (Godan)', ta: '読んだ (yonda)', rule: 'Đuôi [み/mu] biến thành [んだ]', mean: 'Đã đọc', speech: 'よんだ' },
        '書く': { group: 'Nhóm 1 (Godan)', ta: '書いた (kaita)', rule: 'Đuôi [き/ku] biến thành [いた]', mean: 'Đã viết', speech: 'かいた' },
        '泳ぐ': { group: 'Nhóm 1 (Godan)', ta: '泳いだ (oyoida)', rule: 'Đuôi [ぎ/gu] biến thành [いだ]', mean: 'Đã bơi', speech: 'およいだ' },
        '話す': { group: 'Nhóm 1 (Godan)', ta: '話した (hanashita)', rule: 'Đuôi [し/su] biến thành [した]', mean: 'Đã nói', speech: 'はなした' },
        '遊ぶ': { group: 'Nhóm 1 (Godan)', ta: '遊んだ (asonda)', rule: 'Đuôi [び/bu] biến thành [んだ]', mean: 'Đã chơi', speech: 'あそんだ' },
        '食べる': { group: 'Nhóm 2 (Ichidan)', ta: '食べた (tabeta)', rule: 'Bỏ [ます/る] thêm [た]', mean: 'Đã ăn', speech: 'たべた' },
        '見る': { group: 'Nhóm 2 (Ichidan)', ta: '見た (mita)', rule: 'Bỏ [ます/る] thêm [た]', mean: 'Đã nhìn, xem', speech: 'みた' },
        '起きる': { group: 'Nhóm 2 (Ichidan)', ta: '起きた (okita)', rule: 'Bỏ [ます/る] thêm [た]', mean: 'Đã thức dậy', speech: 'おきた' },
        '寝る': { group: 'Nhóm 2 (Ichidan)', ta: '寝た (neta)', rule: 'Bỏ [ます/る] thêm [た]', mean: 'Đã ngủ', speech: 'ねた' },
        '借りる': { group: 'Nhóm 2 (Ichidan)', ta: '借りた (karita)', rule: 'Bỏ [ます/る] thêm [た]', mean: 'Đã mượn', speech: 'かりた' },
        '来る': { group: 'Nhóm 3 (Bất quy tắc)', ta: '来た (きた - kita)', rule: 'Động từ bất quy tắc: くる biến thành きた', mean: 'Đã đến', speech: 'きた' },
        'する': { group: 'Nhóm 3 (Bất quy tắc)', ta: 'した (shita)', rule: 'Động từ bất quy tắc: する biến thành した', mean: 'Đã làm', speech: 'した' },
        '勉強する': { group: 'Nhóm 3 (Bất quy tắc)', ta: '勉強した (benkyoushita)', rule: 'Danh động từ: する biến thành した', mean: 'Đã học', speech: 'べんきょうした' }
    };

    window.selectTaSampleVerb = function(verb) {
        if (!verb || !window.TA_VERB_DB[verb]) return;
        var inp = document.getElementById('ta-verb-input');
        if (inp) inp.value = verb;
        var d = window.TA_VERB_DB[verb];
        var elOrig = document.getElementById('ta-res-original');
        var elGrp = document.getElementById('ta-res-group');
        var elTa = document.getElementById('ta-res-ta');
        var elRule = document.getElementById('ta-res-rule');
        var elMean = document.getElementById('ta-res-meaning');
        if (elOrig) elOrig.textContent = verb;
        if (elGrp) elGrp.textContent = d.group;
        if (elTa) {
            elTa.textContent = d.ta + ' ';
            var btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'btn-speak';
            btn.textContent = '🔊 Nghe';
            btn.onclick = function() { window.nihongoSpeak(d.speech); };
            elTa.appendChild(btn);
        }
        if (elRule) elRule.textContent = d.rule;
        if (elMean) elMean.textContent = d.mean;
    };

    window.conjugateTaVerbInput = function() {
        var inp = document.getElementById('ta-verb-input');
        if (!inp) return;
        var val = inp.value.trim();
        if (!val) {
            alert('Vui lòng nhập hoặc chọn một động từ.');
            return;
        }
        if (window.TA_VERB_DB[val]) {
            window.selectTaSampleVerb(val);
        } else {
            var ta = '';
            var rule = '';
            var grp = 'Nhóm 1';
            if (val.endsWith('る') || val.endsWith('ます')) {
                ta = val.slice(0, -1) + 'た';
                grp = 'Nhóm 2 (Dự đoán)';
                rule = 'Bỏ đuôi thêm [た]';
            } else {
                ta = val + 'た';
                rule = 'Quy tắc chuyển đuôi giống thể て';
            }
            var elOrig = document.getElementById('ta-res-original');
            var elGrp = document.getElementById('ta-res-group');
            var elTa = document.getElementById('ta-res-ta');
            var elRule = document.getElementById('ta-res-rule');
            var elMean = document.getElementById('ta-res-meaning');
            if (elOrig) elOrig.textContent = val;
            if (elGrp) elGrp.textContent = grp;
            if (elTa) elTa.textContent = ta;
            if (elRule) elRule.textContent = rule;
            if (elMean) elMean.textContent = 'Đang cập nhật từ điển';
        }
    };

    
    // 214 Bushu Table Filter Helper
    window.filterBushu = function(query) {
        query = (query || '').toLowerCase().trim();
        var rows = document.querySelectorAll('#bushu-table tbody tr');
        rows.forEach(function(row) {
            if (!query) {
                row.style.display = '';
                return;
            }
            var text = row.textContent.toLowerCase();
            row.style.display = text.indexOf(query) !== -1 ? '' : 'none';
        });
    };

    
    // 150 Kanji N4 Table Filter Helper
    window.filterKanjiN4 = function(query) {
        query = (query || '').toLowerCase().trim();
        var rows = document.querySelectorAll('#kanji-n4-table tbody tr');
        rows.forEach(function(row) {
            if (!query) {
                row.style.display = '';
                return;
            }
            var text = row.textContent.toLowerCase();
            row.style.display = text.indexOf(query) !== -1 ? '' : 'none';
        });
        var visibleCount = document.querySelectorAll('#kanji-n4-table tbody tr:not([style*="display: none"])').length;
        var countEl = document.getElementById('kanji-n4-count');
        if (countEl) {
            countEl.textContent = visibleCount;
        }
    };

    
    // Automatic Mobile Table Scroll Enhancement & Affordance Hints
    window.enhanceScrollableTables = function(root) {
        var r = root || document;
        var tables = r.querySelectorAll('table');
        for (var i = 0; i < tables.length; i++) {
            var table = tables[i];
            var wrapper = table.closest('.table-scroll');
            if (!wrapper) {
                var parent = table.parentElement;
                if (parent) {
                    if (parent.classList.contains('table-responsive') || parent.classList.contains('article-table-wrap')) {
                        parent.classList.add('table-scroll');
                        wrapper = parent;
                    }
                }
                if (!wrapper) {
                    wrapper = document.createElement('div');
                    wrapper.className = 'table-scroll';
                    if (table.parentNode) {
                        table.parentNode.insertBefore(wrapper, table);
                        wrapper.appendChild(table);
                    }
                }
            }
            if (wrapper) {
                if (!wrapper.hasAttribute('tabindex')) wrapper.setAttribute('tabindex', '0');
                if (!wrapper.hasAttribute('role')) wrapper.setAttribute('role', 'region');
                if (!wrapper.hasAttribute('aria-label')) wrapper.setAttribute('aria-label', 'Bảng có thể cuộn ngang');

                if (!wrapper._hasTableKeyHandler) {
                    wrapper._hasTableKeyHandler = true;
                    wrapper.addEventListener('keydown', function(evt) {
                        if (evt.key === 'ArrowRight') {
                            this.scrollBy({ left: 80, behavior: 'smooth' });
                        } else if (evt.key === 'ArrowLeft') {
                            this.scrollBy({ left: -80, behavior: 'smooth' });
                        }
                    });
                }

                var prev = wrapper.previousElementSibling;
                if (!prev || !prev.classList.contains('table-scroll-hint')) {
                    var hint = document.createElement('p');
                    hint.className = 'table-scroll-hint';
                    hint.setAttribute('aria-hidden', 'true');
                    hint.textContent = 'Vuốt ngang để xem toàn bộ bảng \u2192';
                    if (wrapper.parentNode) wrapper.parentNode.insertBefore(hint, wrapper);
                }
            }
        }
    };

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', function() { window.enhanceScrollableTables(); });
    } else {
        window.enhanceScrollableTables();
    }
