#!/usr/bin/env python3
import re
"""產生給搜尋引擎的介紹頁（包養、Sugar Daddy、Sugar Mommy、甜心）。
   改內容就改下面的 PAGES，然後執行：python3 tools/build_guides.py
   會寫出 /baoyang/index.html 等頁面，並更新 sitemap.xml。"""
import json, html, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://onethirdsugar.com'
TODAY = datetime.date.today().isoformat()

PAGES = [
  {
    'slug': 'baoyang',
    'title': '包養和甜心交友有什麼不一樣？｜微糖 1/3 Sugar',
    'desc': '搜尋「包養網」前先看這篇：包養和甜心交友差在哪裡？微糖是真人審核的台灣甜心交友（Sugar Dating）平台，Sugar Daddy、Sugar Mommy 與甜心坦誠認識彼此。',
    'h1': '包養、甜心交友，有什麼不一樣？',
    'lead': '很多人搜尋「包養網」，其實想找的是一段雙方都清楚期待、彼此照顧的成熟關係。這種關係叫做「甜心交友（Sugar Dating）」：成年人一開始就把期待說清楚，自在地相處。微糖就是提供這樣一個地方。',
    'sections': [
      ('甜心交友是什麼', [
        '甜心交友是成年人之間，以坦誠為前提的交往方式。一方事業有成、願意在生活中照顧對方；另一方年輕、有自己的節奏與追求。',
        '和一般交友最大的不同，是彼此在認識之初就把期待說清楚：見面頻率、相處方式、喜歡的生活方式。少一點猜測，也少一點失望。',
      ]),
      ('微糖怎麼做', [
        '「包養」常被理解成用金錢換取陪伴或親密關係。微糖明確拒絕這件事：平台不經手會員之間的任何金錢，不允許任何以金錢、禮物或利益交換性行為的要求或暗示，違者停權並永久封鎖手機號碼。',
        '檔案上的「生活方式預算」描述的是用餐、旅行、禮物等相處方式，公開只顯示「簡約／舒適／優渥」等等級，不是任何對價。',
        '各類業者、留聯絡方式拉客的帳號，到不了這裡；被檢舉查證屬實會直接停權，那支手機也不能再註冊。',
      ]),
      ('為什麼選微糖', [
        '每一張照片、每一段自介都由真人審核後才公開；一支台灣手機只能註冊一個帳號，假帳號與重複帳號很難存在。',
        '照片不公開存放，私密照只給你同意的人看；可以隱身，只讓聊過、心動過的人看到你；站內就能聊天，不必交換 LINE。',
      ]),
    ],
    'faq': [
      ('微糖是什麼樣的平台？', '微糖是真人審核的甜心交友平台，不經手會員之間的任何金錢，也禁止任何以利益交換性行為的要求；我們重視的是雙方平等、自願、坦誠的關係。'),
      ('使用微糖要付費嗎？', '開站期間，所有會員都免費使用全部功能。正式收費前會提前公告，不會自動扣款。'),
      ('怎麼確認對方是真人？', '所有檔案都經過真人審核；會員也可以申請「真人認證」，依隨機指定動作拍攝自拍與短影片，通過後檔案會顯示認證標章。'),
    ],
  },
  {
    'slug': 'sugar-daddy',
    'title': 'Sugar Daddy 是什麼？台灣甜心爹地交友｜微糖 1/3 Sugar',
    'desc': 'Sugar Daddy（甜心爹地）是事業有成、願意照顧對方的男性。在微糖，Sugar Daddy 可以填寫生活方式預算、申請財力認證，認識真人審核的甜心。',
    'h1': 'Sugar Daddy 是什麼？',
    'lead': 'Sugar Daddy（甜心爹地）指的是事業有成、生活穩定，願意花時間與心力照顧另一半的男性。對他們來說，好的關係是彼此舒服、坦誠，不必猜來猜去。',
    'sections': [
      ('在微糖當 Sugar Daddy', [
        '建立檔案時，你會填寫「生活方式預算」，例如一起用餐、旅行、禮物與生活上照顧的大約範圍。這會顯示在你的檔案上，讓甜心一開始就清楚你的期待。',
        '你也可以自願申請「財力認證」：上傳一份財力文件（姓名可以遮住），由真人確認後，檔案會顯示認證標章，甜心可以申請查看。',
      ]),
      ('認識甜心的方式', [
        '探索只會出現方向互相吻合的會員；遇到想認識的人，可以直接傳一則訊息，或先按「心動」讓對方知道。',
        '每一位甜心的照片與自介都經過真人審核。你也可以篩選「只看真人認證」，或看看「今晚有空」的會員。',
      ]),
      ('我們重視的事', [
        '平台不經手任何金錢，也不允許任何違法的要求；違反者會直接停權。',
        '你的手機號碼與 Email 永遠不會顯示給任何會員，想隱身也可以只讓聊過的人看到你。',
      ]),
    ],
    'faq': [
      ('生活方式預算一定要填嗎？', 'Sugar Daddy／Sugar Mommy 建立檔案時需要填寫，也可以選「見面再談」。這只是讓雙方一開始就清楚期待，平台不經手任何款項。'),
      ('財力認證會公開我的文件嗎？', '不會。文件只給你親自同意的甜心查看，你可以隨時收回；未通過的文件會立即刪除。'),
      ('使用微糖要付費嗎？', '開站期間，所有會員都免費使用全部功能。'),
    ],
  },
  {
    'slug': 'sugar-mommy',
    'title': 'Sugar Mommy 中文意思？台灣的 Sugar Mommy、Sugar Mama 一次看懂｜微糖 1/3 Sugar',
    'desc': 'Sugar Mommy（甜心媽咪，也寫作 Sugar Mom、Sugar Mama、Sugar Mummy，常被拼成 suger mommy）是什麼意思？指事業有成、經濟獨立、願意照顧另一半的女性。和 Sugar Daddy、富婆有什麼不同？微糖一次說清楚。',
    'h1': 'Sugar Mommy 是什麼？',
    'lead': 'Sugar Mommy（甜心媽咪）是事業有成、經濟獨立，願意照顧另一半的女性。她們清楚自己想要什麼，也欣賞坦誠、懂得相處的人。英文裡也常說 Sugar Mama、Sugar Mom，英式拼法是 Sugar Mummy；很多人搜尋時會打成 suger mommy、sugar momey，指的都是同一件事。',
    'sections': [
      ('Sugar Mommy、Sugar Mama、甜心媽咪，有什麼不同？', [
        'Sugar Mommy、Sugar Mom、Sugar Mama、Sugar Mummy 意思幾乎一樣：Mommy 和 Mom 是美式說法，Mummy 是英式拼法，Sugar Mama 則更口語，在歌詞與流行文化裡常見。中文最常見的說法是「甜心媽咪」。',
        '和「富婆」不同的是：富婆只描述身家，Sugar Mommy 強調的是一種交往方式——她願意照顧對方，也會一開始就把期待說清楚。',
        '和 Sugar Daddy 相比，只是性別不同。Sugar Mommy 認識的對象可以是年輕男生，也可以是女生。',
      ]),
      ('Sugar Mommy 通常想要什麼？', [
        '多數 Sugar Mommy 工作忙、生活圈固定，想要的是聊得來、懂分寸、能一起吃飯旅行的陪伴，而不是被奉承。',
        '她們普遍非常重視隱私：不想在一般交友軟體被同事或客戶認出來，所以更偏好有真人審核、模糊照、私密相簿的平台。',
      ]),
      ('在微糖當 Sugar Mommy', [
        '和 Sugar Daddy 一樣，你可以填寫生活方式預算、申請財力認證，讓對方一開始就清楚你的期待。',
        '微糖支援男生找女生、女生找男生，也支援同性的甜心交友。你選擇的方向決定探索裡會看到誰、誰看得到你，保護每一位會員的隱私。',
      ]),
      ('隱私是第一件事', [
        '照片存放在私有空間，只有登入、通過審核、方向吻合的會員看得到，看的時候還會疊上對方的代號浮水印。',
        '私密照只給你點頭的人看；也可以隱身，不出現在探索，只讓你心動過、聊過的人看到你。',
      ]),
      ('我們重視的事', [
        '平台不經手會員之間的任何金錢。每一張照片、每一段自介都由真人審核，業者與假帳號很難存在。',
      ]),
    ],
    'related': ['sugar-mama', 'sugar-mommy-guide', 'find-sugar-mommy', 'sugar-mommy-taiwan', 'mature-women-dating'],
    'faq': [
      ('Sugar Mama 和 Sugar Mommy 一樣嗎？', '一樣。Sugar Mama 是比較口語的說法，Sugar Mummy 是英式拼法，中文都叫甜心媽咪。'),
      ('Sugar Mommy 和富婆有什麼不同？', '富婆只描述身家；Sugar Mommy 是一種交往方式，重點是願意照顧對方、把期待說清楚。'),
      ('女生也可以當 Sugar Mommy 嗎？', '可以。建立檔案時選擇「Sugar Mommy」身分即可，並依你的方向認識想認識的對象。'),
      ('會被認識的人看到嗎？', '不會被路人或搜尋引擎看到。只有登入、通過審核、方向吻合的會員才看得到檔案；你也可以選擇隱身。'),
      ('使用微糖要付費嗎？', '開站期間，所有會員都免費使用全部功能。'),
    ],
  },
  {
    'slug': 'sugar-baby',
    'related': ['want-to-be-cared', 'uncle-type', 'women-dating-apps', 'spot-married-men', 'sugar-baby-guide'],
    'title': '甜心是什麼？女生成為甜心（Sugar Baby）前要知道的事｜微糖 1/3 Sugar',
    'desc': '甜心（Sugar Baby、甜心寶貝）是希望認識成熟、穩定對象的人。微糖是真人審核的甜心交友平台，私密照自己授權、不必交換聯絡方式，安全認識 Sugar Daddy 與 Sugar Mommy。',
    'h1': '甜心是什麼？',
    'lead': '甜心（Sugar Baby，也有人叫甜心寶貝）是希望認識成熟、穩定對象的人。你有自己的生活與追求，也希望遇到懂得照顧、彼此尊重的另一半。',
    'sections': [
      ('在微糖當甜心', [
        'Sugar Daddy／Sugar Mommy 的檔案上會顯示生活方式預算，有些也通過了財力認證，你可以申請查看。彼此一開始就清楚期待，不必猜。',
        '你可以先看看對方的回覆率、真人認證，也可以只回覆你想聊的人。對方回覆前，每段對話只能先傳一則訊息，不會被大量轟炸。',
      ]),
      ('保護自己的方法', [
        '第一次見面請選公開場所、自己安排交通，告訴信任的朋友你的行程；微糖也有「約會安全分享」，可以把見面資訊傳給朋友。',
        '任何在見面前就談錢、要求先匯款，或要你傳私密照片的人，請直接封鎖並檢舉。',
      ]),
      ('我們重視的事', [
        '平台不經手會員之間的任何金錢。照片不公開存放，私密照只給你同意的人看，隨時可以收回。',
      ]),
    ],
    'faq': [
      ('當甜心需要付費嗎？', '開站期間，所有會員都免費使用全部功能。'),
      ('我的照片會被外流嗎？', '照片不公開存放，只有登入、通過審核、方向吻合的會員看得到，查看時會疊上對方的代號浮水印，截圖外流也查得到是誰。'),
      ('遇到奇怪的人怎麼辦？', '直接封鎖並檢舉。封鎖之後對方再也找不到你；檢舉時系統會自動保存你們的對話，供管理員查證。'),
    ],
  },
  {
    'slug': 'dating',
    'title': '台灣約會交友網站｜認真約會、安全見面｜微糖 1/3 Sugar',
    'desc': '在找約會網站、交友網站或交友軟體？微糖是真人審核的台灣約會交友平台，一支手機一個帳號、站內聊天不必交換 LINE，適合想認真約會、認識成熟對象的你。',
    'h1': '想找一個能認真約會的交友網站？',
    'lead': '交友軟體很多，但滑了半天，常常遇到假帳號、業者、聊兩句就消失的人。微糖想做的，是一個讓成年人可以安心、坦誠約會的地方。',
    'sections': [
      ('和一般交友軟體有什麼不同', [
        '每一張照片、每一段自介都由真人審核後才公開；一支台灣手機只能註冊一個帳號，假帳號、重複帳號和被停權的人很難回來。',
        '每個人一開始就寫清楚想要的相處方式：長期穩定、短期相處、晚餐約會、旅伴或生活陪伴，見面頻率與期待也一目了然，不用再猜對方在想什麼。',
      ]),
      ('約會從站內開始', [
        '遇到想認識的人，可以直接傳一則訊息，或先按「心動」。對方回覆前，每段對話只能先傳一則，不會被大量群發騷擾。',
        '站內就能聊天、傳照片、發約會邀請卡，不必一開始就交換 LINE 或電話。想今晚就見面，也可以打開「今晚有空」，讓附近的人知道。',
      ]),
      ('見面前的安心', [
        '可以先看對方有沒有通過真人認證、回覆率如何；見面時用「約會安全分享」把時間地點傳給信任的朋友。',
        '任何讓你不舒服的互動，一鍵封鎖並檢舉，系統會自動保存對話供管理員查證。',
      ]),
    ],
    'faq': [
      ('微糖是什麼樣的交友網站？', '微糖是台灣的甜心交友平台，Sugar Daddy、Sugar Mommy 與甜心在真人審核的環境中認識彼此。也歡迎單純想認真約會、認識成熟對象的人。'),
      ('需要下載 App 嗎？', '不用。用手機或電腦的瀏覽器打開 onethirdsugar.com 就能使用，也可以加到手機主畫面，像 App 一樣打開。'),
      ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能。'),
    ],
  },
  {
    'slug': 'dating-safety',
    'title': '第一次約會、網友見面安全指南｜避開交友詐騙｜微糖 1/3 Sugar',
    'desc': '第一次和網友見面要注意什麼？如何分辨交友詐騙、假帳號與業者？微糖整理約會前、見面時與遇到問題時的安全守則，讓你安心約會。',
    'h1': '第一次約會、網友見面，要注意什麼？',
    'lead': '線上認識的人，請用線下的謹慎對待。以下是我們整理的約會安全守則，不管你在哪個平台認識對方都適用。',
    'sections': [
      ('見面之前', [
        '先在站內多聊幾次，再考慮交換其他聯絡方式；可以要求視訊，確認對方和照片是同一個人。',
        '任何在見面前就談錢、要你先匯款、買點數、投資，或要你傳私密照片的人，都是常見的詐騙手法，請直接封鎖並檢舉。',
      ]),
      ('第一次見面', [
        '選擇公開、人多的地方，例如餐廳、咖啡廳；自己安排交通，不要讓對方接送，也不要去對方家裡。',
        '告訴信任的朋友你的行程與對方的資訊；保持清醒，自己看著自己的飲料。',
      ]),
      ('怎麼分辨假帳號與業者', [
        '照片過於完美像網路圖片、一開口就給 LINE ID 或外部連結、急著談錢、說自己急需用錢，這些都是警訊。',
        '在微糖，每一個帳號都要通過手機驗證與真人審核，會員也可以申請真人認證；各類業者會被直接停權。',
      ]),
      ('遇到問題時', [
        '立即封鎖並檢舉；若涉及威脅、勒索或人身安全，請撥打 110 報警，並保留對話紀錄與截圖。',
      ]),
    ],
    'faq': [
      ('網友要求先匯款或買點數怎麼辦？', '這幾乎都是詐騙。不要匯款、不要提供帳戶或驗證碼，直接封鎖並檢舉；若已經被騙，請撥打 165 反詐騙專線。'),
      ('第一次見面約在哪裡比較安全？', '公開、人多、交通方便的地方，例如餐廳或咖啡廳。避免一開始就去酒吧到很晚、對方家裡或偏僻的地方。'),
      ('微糖怎麼保護會員的安全？', '一支手機只能註冊一個帳號、真人審核每一個檔案、可申請真人認證、一鍵封鎖檢舉，以及見面時的「約會安全分享」。'),
    ],
  },
  {
    'slug': 'elite-dating',
    'title': '高端交友、菁英交友平台｜認識事業有成的對象｜微糖 1/3 Sugar',
    'desc': '想認識事業有成、生活穩定的對象？微糖是重視隱私的台灣高端交友平台，Sugar Daddy、Sugar Mommy 可申請財力認證，所有檔案由真人審核。',
    'h1': '想認識事業有成的對象？',
    'lead': '有些人在找「高端交友」「菁英交友」「富豪交友」，想認識的是生活穩定、懂得經營關係的人。微糖讓這樣的相遇更坦誠，也更安全。',
    'sections': [
      ('看得見的誠意', [
        'Sugar Daddy／Sugar Mommy 會在檔案上寫出生活方式預算，也可以自願申請財力認證：上傳財力文件（姓名可以遮住），由真人確認後顯示認證標章。',
        '檔案也會標示真人認證、回覆率與近期上線狀態，讓你在開口之前就有足夠的判斷。',
      ]),
      ('對隱私的講究', [
        '事業有成的人往往最在意隱私。微糖的照片不公開存放、搜尋引擎與路人都看不到；可以隱身，只讓聊過、心動過的人看到你。',
        '手機號碼與 Email 永遠不會顯示給任何會員；財力文件只給你親自同意的人看，隨時可以收回。',
      ]),
      ('我們重視的事', [
        '平台不經手會員之間的任何金錢。每一張照片、每一段自介都由真人審核，業者與假帳號很難存在。',
      ]),
    ],
    'faq': [
      ('財力認證要上傳什麼？', '一份能說明財力的文件，例如存款或資產證明，姓名等個資可以自行遮住。由真人審核，未通過會立即刪除。'),
      ('會被認識的人看到嗎？', '不會被路人或搜尋引擎看到。只有登入、通過審核、方向吻合的會員才看得到檔案，你也可以選擇隱身。'),
      ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能。'),
    ],
  },
  {
    'slug': 'taipei',
    'title': '台北甜心交友｜在台北認識 Sugar Daddy 與甜心｜微糖 1/3 Sugar',
    'desc': '在台北找甜心交友、約會對象？微糖是真人審核的台灣甜心交友平台，可以只看台北、新北的會員，打開「今晚有空」找附近今晚能見面的人。',
    'h1': '在台北，認識一位剛剛好的人',
    'lead': '台北節奏快，很多人工作忙到沒時間社交。微糖讓你在下班後，就能認識同在台北、期待也相近的人。',
    'sections': [
      ('只看台北的人', [
        '在「探索」選擇地區「北部」或城市「台北市」「新北市」，就只會看到住在這裡的會員；排序選「近期上線＋附近」，最近有在用、離你近的人會排在前面。',
        '有人出差或旅行到台北，也會打開「旅行模式」，出發前兩週起就會出現在台北的探索裡。',
      ]),
      ('台北第一次約會去哪', [
        '第一次見面，建議選公開、好聊天的地方：信義區、大安區、東區一帶的咖啡廳或餐廳，交通方便、人也多。',
        '想要安靜一點，可以選飯店大廳的酒吧或下午茶；不建議第一次就約到太晚或去對方家裡。',
      ]),
      ('今晚就想見面', [
        '打開「今晚有空」，你的檔案會標示今晚可以見面，讓附近的人知道；隔天早上 6 點自動關閉，不用擔心忘記。',
      ]),
    ],
    'faq': [
      ('台北的會員多嗎？', '微糖剛開站，會員持續增加中；開站期間所有人都免費，現在加入的會員也會優先被看見。'),
      ('可以只讓台北的人看到我嗎？', '探索只會顯示方向互相吻合的會員；你也可以隱身，只讓你心動過、聊過的人看到你。'),
      ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能。'),
    ],
  },
  {
    'slug': 'taichung',
    'title': '台中甜心交友｜在台中認識 Sugar Daddy 與甜心｜微糖 1/3 Sugar',
    'desc': '在台中找甜心交友、約會對象？微糖可以只看台中與中部的會員，真人審核每一個檔案，私密照自己授權，安心認識 Sugar Daddy、Sugar Mommy 與甜心。',
    'h1': '在台中，慢慢認識一個人',
    'lead': '台中的生活步調剛剛好，不急不徐。在微糖，你可以只看台中與中部的會員，認識期待相近、住得也不遠的人。',
    'sections': [
      ('只看中部的人', [
        '在「探索」選擇地區「中部」或城市「台中市」，就只會看到住在這裡的會員；也可以篩選身分、年齡、是否通過真人認證。',
        '台北、高雄的會員到台中出差或旅行時，打開「旅行模式」，也會出現在台中的探索裡。',
      ]),
      ('台中第一次約會去哪', [
        '七期、勤美、審計新村一帶有很多適合聊天的咖啡廳與餐廳，白天人多、交通方便，很適合第一次見面。',
        '想安排晚餐，可以選擇公開、有包廂但不封閉的餐廳；自己安排交通，結束後再決定要不要續攤。',
      ]),
      ('慢慢聊，再見面', [
        '站內就能聊天、傳照片、發約會邀請卡，不必一開始就交換 LINE；聊得來再約，比較不會白跑一趟。',
      ]),
    ],
    'faq': [
      ('台中也有會員嗎？', '有，微糖是全台灣的甜心交友平台；開站期間所有人都免費，現在加入的會員也會優先被看見。'),
      ('怎麼確認對方是真人？', '每一個檔案都由真人審核；會員也可以申請真人認證，通過後會顯示認證標章，你也可以只看真人認證的會員。'),
      ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能。'),
    ],
  },
  {
    'slug': 'kaohsiung',
    'title': '高雄甜心交友｜在高雄認識 Sugar Daddy 與甜心｜微糖 1/3 Sugar',
    'desc': '在高雄找甜心交友、約會對象？微糖可以只看高雄與南部的會員，真人審核、一支手機一個帳號，站內聊天不必交換聯絡方式，安心認識彼此。',
    'h1': '在高雄，認識懂得生活的人',
    'lead': '高雄有港口的開闊，也有自己的節奏。在微糖，你可以只看高雄與南部的會員，認識同樣懂得享受生活的人。',
    'sections': [
      ('只看南部的人', [
        '在「探索」選擇地區「南部」或城市「高雄市」，就只會看到住在這裡的會員；排序選「近期上線＋附近」，最近活躍的人會排在前面。',
        '外縣市的會員南下時打開「旅行模式」，也會出現在高雄的探索裡，適合安排一趟有人作伴的旅程。',
      ]),
      ('高雄第一次約會去哪', [
        '駁二、美術館、亞洲新灣區一帶有不少好聊天的咖啡廳和餐廳，環境開闊、人潮也多，很適合第一次見面。',
        '傍晚可以選擇看得到港景的地方；記得自己安排交通，並把見面資訊告訴信任的朋友。',
      ]),
      ('安心見面', [
        '見面前可以先看對方是否通過真人認證、回覆率如何；見面時用「約會安全分享」，把時間地點傳給朋友。',
      ]),
    ],
    'faq': [
      ('南部的會員多嗎？', '微糖剛開站，全台會員持續增加中；開站期間所有人都免費，現在加入的會員也會優先被看見。'),
      ('可以找一起旅行的旅伴嗎？', '可以。建立檔案時可以選擇「旅伴」作為想要的相處方式，也可以用旅行模式出現在目的地城市。'),
      ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能。'),
    ],
  },
  {
    'slug': 'first-message',
    'title': '甜心交友第一則訊息怎麼寫？開場白範例與技巧｜微糖 1/3 Sugar',
    'desc': '甜心交友第一句話該說什麼？整理好的開場白範例與技巧：從對方的檔案找話題、說清楚自己的期待、避開讓人不想回的開場，提高回覆率。',
    'h1': '第一則訊息，怎麼寫才會被回？',
    'lead': '在甜心交友裡，第一則訊息就是你的第一印象。對方回覆前你只能先傳一則，所以這一則值得多花一分鐘。',
    'sections': [
      ('好的開場白有三個元素', [
        '一、提到對方檔案裡的具體細節：一起喜歡的興趣、對方寫的一句話、照片裡的地方。讓對方知道你真的看過他的檔案。',
        '二、簡單說說你自己：你是誰、為什麼想認識他。三、留一個好回答的問題，讓對方容易接話。',
      ]),
      ('開場白範例', [
        '「看到你也喜歡紅酒，最近有喝到什麼喜歡的嗎？我最近在試南法的粉紅酒，覺得很適合夏天。」',
        '「你的自介寫想找一起旅行的人，我也常往日本跑，你最想去的是哪裡？」',
        '「你說重視坦誠，我很認同。我平常工作忙，比較喜歡見面前先聊幾次，你覺得呢？」',
      ]),
      ('讓人不想回的開場', [
        '只有「嗨」「在嗎」「約嗎」；一開口就談錢、談尺度；複製貼上、對誰都一樣的訊息；一開始就要 LINE 或私密照。',
        '在微糖，對方回覆前每段對話只能先傳一則，群發和連環訊息都不會有效果，用心寫的那一則反而最容易被看見。',
      ]),
      ('微糖幫你開場', [
        '開啟對話時，系統會依對方的檔案建議幾句開場白，你也可以把自己常用的開場白存起來，點一下修改後送出。',
      ]),
    ],
    'faq': [
      ('對方一直沒回怎麼辦？', '先給對方一點時間，很多人只在晚上上線。你可以看看對方的回覆率；如果一直沒回，就把心力留給其他人。'),
      ('可以一開始就問預算嗎？', 'Sugar Daddy／Sugar Mommy 的檔案上已經寫了生活方式預算，不必一開口就問。先聊聊彼此，會讓對方更願意認識你。'),
      ('可以傳照片嗎？', '可以在站內傳照片，但第一則訊息建議先用文字介紹自己；私密照請只傳給你信任的人。'),
    ],
  },
  {
    'slug': 'profile-tips',
    'title': '交友自我介紹怎麼寫？甜心交友自介範例與照片技巧｜微糖 1/3 Sugar',
    'desc': '交友自介不知道怎麼寫？整理甜心交友自我介紹範例、照片挑選技巧與常見地雷，讓你的檔案更容易被心動、被回覆，也更快通過審核。',
    'h1': '自我介紹怎麼寫，才會讓人想認識你？',
    'lead': '在探索裡，大家會先看照片，再看自介。一份真誠、具體的自我介紹，是讓對方決定要不要傳訊息給你的關鍵。',
    'sections': [
      ('自介的三個段落', [
        '一、你是誰：工作或生活狀態、平常喜歡做什麼。二、你想認識怎樣的人：個性、相處方式、見面節奏。三、一個小細節：最近在追的東西、最想去的地方，讓對方有話題可以接。',
        '範例：「在外商工作，平日忙、週末喜歡找安靜的餐廳和小旅行。希望認識坦誠、好溝通的人，一個月見兩三次剛好。最近在學品酒，歡迎推薦。」',
      ]),
      ('照片怎麼挑', [
        '頭像用清楚、正面、近期的照片，光線自然、看得到臉；再放幾張生活照，例如旅行、運動、喜歡的餐廳。',
        '不要用明星照、網路圖片、過度修圖或過度裸露的照片，也不要在照片上放聯絡方式，這些都無法通過審核。',
      ]),
      ('常見地雷', [
        '自介只寫「看了再說」「聊了就知道」；寫滿條件卻沒有介紹自己；留下 LINE、電話、IG；寫出金額或不當字眼。',
        '自介中出現聯絡方式、金額或不當字眼，將無法通過審核。',
      ]),
      ('加分的小技巧', [
        '申請真人認證，檔案會顯示「✓ 真人認證」，對方更敢回覆你；Sugar Daddy／Sugar Mommy 也可以申請財力認證。',
        '也可以錄一段 15 秒的語音自我介紹，讓對方先聽聽你的聲音。',
      ]),
    ],
    'faq': [
      ('審核要多久？', '通常在 24 小時內完成。通過後就會出現在探索裡；如果需要修改，會告訴你原因。'),
      ('改自介需要重新審核嗎？', '修改自介、職業、興趣或頭像後會重新送審；審核期間，已經在聊天的人仍然看得到你上一次通過的內容。'),
      ('暱稱可以改嗎？', '暱稱、性別與想認識的對象，送出審核後就無法修改，請確認後再送出。'),
    ],
  },
  {
    'slug': 'sugar-daddy-guide',
    'title': 'Sugar Daddy 怎麼找到合適的甜心？新手指南｜微糖 1/3 Sugar',
    'desc': '第一次當 Sugar Daddy，怎麼找到合適的甜心？從檔案、預算、第一次見面到保護隱私，給 Sugar Daddy 與 Sugar Mommy 的甜心交友新手指南。',
    'h1': 'Sugar Daddy 新手指南：怎麼找到合適的甜心？',
    'lead': '甜心交友最理想的狀態，是雙方都覺得自在、被尊重。以下是給 Sugar Daddy（也適用 Sugar Mommy）的幾個建議。',
    'sections': [
      ('先把自己的檔案準備好', [
        '清楚的照片、真誠的自介、合理的生活方式預算，是甜心決定要不要回覆你的關鍵。申請財力認證與真人認證，能讓你的誠意被看見。',
        '預算可以寫一個範圍，也可以選「見面再談」；重點是讓對方一開始就知道你的期待，彼此不浪費時間。',
      ]),
      ('怎麼挑選、怎麼開口', [
        '先看對方的自介與想要的相處方式：有人想要長期穩定，有人想要旅伴或晚餐約會，期待相近的人比較容易走下去。',
        '第一則訊息提到對方檔案裡的細節，簡單介紹自己，再問一個好回答的問題；不要一開口就談錢或尺度。',
      ]),
      ('第一次見面', [
        '約在公開、好聊天的餐廳或咖啡廳，讓對方自己安排交通，給對方安全感。把第一次見面當成認識一個人，而不是談條件。',
      ]),
      ('保護你的隱私', [
        '可以隱身，只讓你心動過、聊過的人看到你；照片不公開存放，私密照只給你同意的人看；手機與 Email 永遠不會顯示給任何會員。',
      ]),
    ],
    'faq': [
      ('甜心交友是什麼樣的關係？', '甜心交友是成年人自願、坦誠的交往；平台不經手任何金錢，也不允許任何違法的要求。'),
      ('怎麼分辨對方是不是業者？', '一開口就給 LINE、急著談錢、照片像網路圖片，都是警訊。在微糖，業者會被直接停權，你也可以只看真人認證的會員。'),
      ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能。'),
    ],
  },
  {
    'slug': 'relationship-types',
    'title': '長期穩定、短期相處、旅伴、晚餐約會有什麼不同？｜微糖 1/3 Sugar',
    'desc': '甜心交友的相處方式有哪些？長期穩定、短期相處、晚餐約會、旅伴、生活陪伴的差別，以及如何和對方說清楚見面頻率與期待。',
    'h1': '你想要的是哪一種相處？',
    'lead': '甜心交友沒有標準答案。有人想要長期穩定的陪伴，有人只想偶爾一起吃頓好的。先想清楚自己要什麼，才容易遇到對的人。',
    'sections': [
      ('五種常見的相處方式', [
        '長期穩定：固定交往、彼此生活有交集，適合想要穩定關係的人。短期相處：在一段時間內相處，例如外派、交換期間。',
        '晚餐約會：以吃飯聊天為主，輕鬆沒有壓力。旅伴：一起出國或國內旅行。生活陪伴：日常的陪伴與分享，例如逛街、看展、運動。',
      ]),
      ('見面頻率也要說清楚', [
        '每週見面、每月幾次、看彼此時間，不同的頻率適合不同的生活節奏。在微糖的檔案上，你可以勾選想要的相處方式與見面頻率，對方一看就知道。',
      ]),
      ('怎麼和對方確認期待', [
        '聊幾次之後，可以直接問：「你比較想要怎樣的相處？」坦誠說出自己的期待，比猜來猜去更能走得長久。',
        '期待改變了也沒關係，好好說清楚；任何時候覺得不舒服，都可以結束對話或封鎖。',
      ]),
    ],
    'faq': [
      ('可以同時選好幾種相處方式嗎？', '可以，相處方式是複選的；也可以之後再修改。'),
      ('檔案上的預算是什麼意思？', 'Sugar Daddy／Sugar Mommy 會填寫生活方式預算，代表一起用餐、旅行、禮物與生活照顧的大約範圍；只是讓彼此了解生活方式的參考，平台也不經手款項。'),
      ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能。'),
    ],
  },
  {
    'slug': 'is-it-legal',
    'title': '甜心交友合法嗎？台灣甜心交友的界線｜微糖 1/3 Sugar',
    'desc': '甜心交友、包養在台灣合法嗎？成年人自願交往的界線、未成年絕對禁止，以及微糖如何守住規範。本頁為一般說明，非法律意見。',
    'h1': '甜心交友合法嗎？',
    'lead': '這是很多人第一次接觸甜心交友時會問的問題。簡單說：成年人之間自願、坦誠的交往是個人的自由；只要不違反法律，就沒有問題。',
    'sections': [
      ('成年人交往的界線', [
        '成年人可以自由選擇交往的對象與相處方式，包括一方在生活中照顧另一方，例如一起吃飯、旅行、送禮物。',
        '但任何違反法律的約定或交易，不會因為稱作「交友」就變得合法；相關的招攬、媒介行為也受到法律規範。',
      ]),
      ('未成年：絕對禁止', [
        '與未滿 18 歲的人有任何不當接觸都是法律嚴格禁止的重罪。微糖僅限年滿 18 歲的成年人註冊。',
      ]),
      ('微糖怎麼守住界線', [
        '平台不經手會員之間的任何金錢；使用條款明文禁止任何以金錢、財物或利益交換性交或猥褻行為的要求、暗示或約定，也禁止各類業者帳號。',
        '每一段自介都經過真人審核，含有金額、不當字眼或聯絡方式的內容無法上架；訊息中的違規字眼也會被系統擋下。違反者直接停權，那支手機也不能再註冊。',
      ]),
      ('提醒', [
        '本頁為一般性說明，不構成法律意見；如有具體法律問題，請洽詢律師。',
      ]),
    ],
    'faq': [
      ('包養是違法的嗎？', '「包養」不是法律用語。成年人自願的交往本身不違法；但任何違反法律的約定都不被允許，微糖也會直接停權。'),
      ('檔案上的生活方式預算是什麼？', '它描述的是一起用餐、旅行、送禮物的相處方式，公開只顯示「簡約／舒適／優渥」等等級，讓雙方了解彼此的生活節奏；它不是任何對價，平台也不經手款項，更禁止任何以利益交換性行為的約定。'),
      ('微糖怎麼確認會員已成年？', '註冊時需確認年滿 18 歲，出生年不滿 18 歲無法使用；所有檔案都由真人審核，發現疑似未成年會立即停權。'),
    ],
  },
  {'slug': 'taoyuan',
   'title': '桃園甜心交友｜在桃園、中壢認識 Sugar Daddy 與甜心｜微糖 1/3 Sugar',
   'desc': '在桃園、中壢、青埔找甜心交友與約會對象？微糖是真人審核的台灣甜心交友平台，可以只看桃園的會員，也能看到來桃園出差旅行的人。',
   'h1': '在桃園，認識期待相近的人',
   'lead': '桃園有機場、有科技園區，也有很多從外地來工作的人。忙碌之餘，想認識一位相處起來舒服、期待也說得清楚的人，可以從微糖開始。',
   'sections': [('只看桃園的會員', ['在「探索」選擇城市「桃園市」，就只會看到住在桃園的會員；排序選「近期上線＋附近」，最近有在用、離你近的人會排在前面。', '常飛的人也很多：出差或旅行的會員可以打開「旅行模式」，出發前兩週起就會出現在目的地的探索裡。']),
                ('桃園第一次約會去哪', ['第一次見面，建議約在公開、好聊天的地方，例如青埔、藝文特區或中壢火車站附近的咖啡廳與餐廳，交通方便、人也多。', '想安靜一點，可以選飯店的下午茶或餐廳；第一次見面不建議約到太晚，也不要去對方家裡。']),
                ('慢慢認識，不必急', ['可以先看對方的自介、興趣、星座和期待的相處方式，再傳第一則訊息；在站內聊熟了，再決定要不要見面。'])],
   'faq': [('桃園的會員多嗎？', '微糖剛開站，會員持續增加中；開站期間所有人都免費，現在加入的會員也更容易被看見。'), ('可以同時看桃園和台北的會員嗎？', '可以。在探索選擇地區「北部」，就會看到台北、新北、桃園等北部城市的會員。'), ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能。')]},
  {'slug': 'hsinchu',
   'title': '新竹甜心交友｜竹科工程師也能認識的優質約會｜微糖 1/3 Sugar',
   'desc': '在新竹、竹北找甜心交友？工作忙、生活圈小，認識新朋友不容易。微糖是真人審核的甜心交友平台，可以只看新竹的會員，隱私也有保障。',
   'h1': '在新竹，工作再忙也能認識對的人',
   'lead': '新竹的生活圈小、工作時數長，下班後想認識新的人並不容易。微糖讓你在零碎時間裡，認識同樣重視效率與坦誠的人。',
   'sections': [('生活圈小，更需要隱私', ['在新竹，同事、客戶常常就在身邊。微糖可以「不出現在探索」，只讓你心動過、聊過的人看到你；也可以隱藏上線狀態。', '照片可以設成「私密照」或「模糊照」，只有你同意的人才看得到清楚的照片；你的手機號碼與 Email 永遠不會顯示給任何會員。']),
                ('只看新竹的會員', ['在「探索」選擇城市「新竹市」或「新竹縣」，就只會看到住在這裡的會員；也可以加上年齡、身高、興趣等條件篩選。']),
                ('第一次約會去哪', ['建議約在公開、好聊天的地方，例如竹北高鐵站周邊、新竹市區的咖啡廳或餐廳。第一次見面自己安排交通，不要讓對方接送。'])],
   'faq': [('會被同事發現嗎？', '你可以開啟「不出現在探索」，只有你心動過、正在聊天的人才看得到你；照片也可以設成私密或模糊，只給你同意的人看。'), ('新竹縣和新竹市都看得到嗎？', '可以。選擇地區「北部」會包含兩者，也可以分別選擇城市。'), ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能。')]},
  {'slug': 'tainan',
   'title': '台南甜心交友｜在台南認識 Sugar Daddy 與甜心｜微糖 1/3 Sugar',
   'desc': '在台南找甜心交友、約會對象？微糖是真人審核的台灣甜心交友平台，可以只看台南與南部的會員，打開「今晚有空」找今晚能見面的人。',
   'h1': '在台南，慢慢認識一個人',
   'lead': '台南的步調比較慢，適合好好吃一頓飯、好好聊一個下午。微糖讓你認識同在台南、對相處方式也有共識的人。',
   'sections': [('只看台南與南部的會員', ['在「探索」選擇城市「台南市」，或地區「南部」一起看高雄、嘉義的會員；排序選「近期上線＋附近」，最近有在用、離你近的人會排在前面。']),
                ('台南第一次約會去哪', ['中西區、東區一帶的老屋咖啡廳與餐廳，很適合第一次見面：公開、好聊天，也不會太有壓力。', '第一次見面建議選白天或傍晚，自己安排交通，結束後跟信任的朋友報平安。']),
                ('今晚想見面', ['打開「今晚有空」，你的檔案會標示今晚可以見面，讓附近的人知道；隔天早上自動關閉。'])],
   'faq': [('台南的會員多嗎？', '微糖剛開站，會員持續增加中；開站期間所有人都免費，現在加入的會員也更容易被看見。'), ('可以看到來台南旅行的人嗎？', '可以。打開「旅行模式」的會員，出發前兩週起就會出現在目的地城市的探索裡。'), ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能。')]},
  {'slug': 'first-date',
   'title': '第一次約會怎麼安排？地點、聊天話題與注意事項｜微糖 1/3 Sugar',
   'desc': '第一次和網友約會要去哪、聊什麼、穿什麼？微糖整理第一次約會的地點選擇、聊天話題、禮儀與安全提醒，讓見面輕鬆又安心。',
   'h1': '第一次約會，怎麼安排比較好？',
   'lead': '第一次見面不需要很隆重，目標只有一個：讓彼此確認「跟照片和聊天時是同一個人，而且相處起來舒服」。',
   'sections': [('地點：公開、好聊天、好離開', ['咖啡廳、下午茶或餐廳都很適合；選交通方便、人多的地方，雙方都比較自在。', '時間抓一到兩個小時就好。聊得好，下次再約更長的行程；聊得不合，也能自然結束。']),
                ('可以聊什麼', ['從對方自介裡的興趣、最近的旅行、工作的節奏聊起，比問「你為什麼在這裡」自然得多。', '想了解彼此的期待，可以聊見面頻率、喜歡的相處方式；用輕鬆的語氣，不要像面試。']),
                ('禮儀與小細節', ['準時、手機少看、多聽少說。穿著乾淨得體就好，不必過度打扮。', '結束時說一句「今天很開心」或「謝謝你」，回家後傳一則訊息，比任何技巧都加分。']),
                ('安全提醒', ['自己安排交通、看好自己的飲料、告訴朋友你的行程。在微糖，可以用「約會邀請」約好時間地點，並開啟「見面安全報備」，讓朋友知道你平安。'])],
   'faq': [('第一次約會誰付錢？', '沒有標準答案。常見的做法是邀約的一方主動付；若對方想分攤，也可以大方接受，重點是雙方都舒服。'),
           ('第一次約會可以約晚上嗎？', '可以，但建議選人多的餐廳，不要約到太晚，也不要第一次就去酒吧到深夜或對方家裡。'),
           ('見面發現和照片差很多怎麼辦？', '可以禮貌地喝完飲料就結束。回家後若覺得對方用假照片，可以在微糖檢舉，我們會查證處理。')]},
  {'slug': 'avoid-scams',
   'title': '甜心交友詐騙怎麼分辨？常見手法與自保方法｜微糖 1/3 Sugar',
   'desc': '網路交友常見的詐騙手法：先匯款、買點數、投資、假甜心、假 Sugar Daddy。微糖整理分辨方法與遇到詐騙時該怎麼做，保護自己的錢與隱私。',
   'h1': '交友詐騙，怎麼分辨？',
   'lead': '不管在哪個平台，詐騙的套路都很像：先建立好感，再用各種理由要錢。記住一句話：還沒見面就跟你談錢的，幾乎都有問題。',
   'sections': [('最常見的五種手法', ['要你先匯「保證金」「車馬費」「解凍金」，或要你買遊戲點數、禮物卡。', '介紹「穩賺不賠」的投資、虛擬貨幣，或要你下載某個 App、點某個連結。', '自稱急需用錢，例如家人住院、帳戶突然被凍結。', '一開始就要你加 LINE、Telegram，離開平台後再開始要錢。', '要你傳私密照，之後用照片威脅勒索。']),
                ('假帳號的特徵', ['照片過於完美、像網路圖片或模特兒照；自介很短或很空泛；回覆速度很快、話題總是繞回錢。', '在微糖，每個帳號都要通過台灣手機驗證與真人審核，也可以只看「真人認證」的會員，看到「真人認證」標章的人，已經依隨機指定動作拍攝自拍與影片確認過。']),
                ('遇到了怎麼辦', ['不要匯款、不要提供帳戶、驗證碼或身分證件；直接封鎖並檢舉，保留對話截圖。', '如果已經匯款或被威脅，請立刻撥打 165 反詐騙專線，或 110 報警。'])],
   'faq': [('對方說要先付保證金才能見面，正常嗎？', '不正常，這是最常見的詐騙。微糖不經手任何金錢，也不會要求任何人先付款，請直接檢舉。'),
           ('對方要我加 LINE 再聊可以嗎？', '建議先在站內聊熟、確認是真人再交換。微糖的站內聊天可以傳照片、收回訊息，也能隨時封鎖檢舉，比外部通訊軟體更有保障。'),
           ('微糖怎麼擋詐騙？', '一支手機一個帳號、真人審核每個檔案、可申請真人認證；訊息中出現匯款、投資等字眼時會跳出防詐提醒，檢舉查證屬實直接停權，那支手機也不能再註冊。')]},
  {'slug': 'choose-platform',
   'title': '甜心交友平台怎麼挑？選擇交友平台的 7 個檢查點｜微糖 1/3 Sugar',
   'desc': '甜心交友平台那麼多，哪個比較安全？從真人審核、手機驗證、隱私保護、照片權限、防詐機制到收費方式，7 個檢查點幫你挑出值得信任的平台。',
   'h1': '甜心交友平台，怎麼挑才安心？',
   'lead': '平台好不好，不是看廣告說得多好聽，而是看它怎麼處理假帳號、怎麼保護你的隱私。以下 7 個檢查點，適用於任何交友平台。',
   'sections': [('1–3：會員是不是真人', ['一、檔案與照片是否經過真人審核，而不是註冊完就直接上架。', '二、是否需要手機驗證，而且一支手機只能有一個帳號，才能擋住大量假帳號與被停權後重新註冊的人。', '三、有沒有真人認證，例如依隨機動作拍照或錄影，確認照片裡的人就是本人。']),
                ('4–5：你的隱私有沒有被保護', ['四、手機號碼、Email 會不會被其他會員看到；照片是否可以設成私密、只給你同意的人看。', '五、能不能隱身、隱藏上線狀態，避免被認識的人看到。']),
                ('6–7：出事時平台站不站在你這邊', ['六、有沒有一鍵封鎖與檢舉，檢舉後多久處理，違規者會不會被永久停權。', '七、收費是否清楚：有沒有自動扣款、是否明確說明費用；平台本身不應該經手會員之間的金錢。']),
                ('微糖怎麼做', ['真人審核每一個檔案、一支台灣手機一個帳號、可申請真人與財力認證；照片可設私密或模糊、可隱身；站內聊天、約會邀請與見面安全報備；開站期間全部免費。'])],
   'faq': [('免費的平台比較不安全嗎？', '不一定。重點是有沒有審核與防詐機制。微糖開站期間免費，但每一個檔案一樣經過真人審核。'),
           ('為什麼要手機驗證？', '一支手機只能註冊一個帳號，可以大幅減少假帳號；被停權的手機也不能再註冊。你的號碼不會顯示給任何會員。'),
           ('平台會幫忙處理金錢糾紛嗎？', '微糖不經手會員之間的任何金錢，也不允許任何違法的要求。遇到要錢的人，請直接檢舉。')]},
  {'slug': 'sugar-baby-guide',
   'title': 'Sugar Baby 新手指南：糖寶、甜心怎麼開始？檔案到第一次見面｜微糖 1/3 Sugar',
   'desc': '第一次當甜心？從建立檔案、挑選照片、寫自介、和 Sugar Daddy／Sugar Mommy 聊天，到第一次見面與保護自己，微糖整理給甜心的新手指南。',
   'h1': '甜心新手指南',
   'lead': '甜心可以是女生，也可以是男生。不管你是誰，好的開始都一樣：誠實的檔案、清楚的期待，以及保護好自己。',
   'sections': [('建立一份讓人想認識的檔案', ['頭像用近期、看得清楚臉的照片，光線自然就好；再放兩三張生活照，例如旅行、運動、喜歡的餐廳。', '自介寫你的生活、興趣與想要的相處方式；「期望的生活方式預算」可以選範圍，也可以選「見面再談」。']),
                ('怎麼開始聊天', ['從對方檔案上的興趣、去過的地方開始聊，比只說「嗨」更容易得到回覆。', '想知道對方是否真誠，可以看對方有沒有「真人認證」或「財力認證」；有財力認證的 Sugar Daddy／Sugar Mommy，你可以申請查看文件，對方同意後才看得到。']),
                ('第一次見面', ['約在公開的餐廳或咖啡廳，自己安排交通，並告訴朋友行程。可以在微糖用「約會邀請」約好時間地點，再開啟「見面安全報備」。']),
                ('保護自己', ['不要在還沒見面前提供私密照、帳戶或證件；任何要你先付錢、買點數或投資的，都是詐騙。', '遇到不舒服的人，直接封鎖、檢舉；你的手機與 Email 永遠不會顯示給其他會員。'])],
   'faq': [('男生可以當甜心嗎？', '可以。甜心的身分跟性別無關；男生也可以選甜心，認識 Sugar Mommy 或 Sugar Daddy。'), ('甜心要付費嗎？', '開站期間，所有會員都免費使用全部功能；正式收費後，甜心的基本功能仍然免費。'), ('可以不露臉嗎？', '頭像需要清楚的本人照片才能通過審核，但其他照片可以設成「私密照」或「模糊照」，只給你同意的人看。')]},
  {'slug': 'sugar-mommy-guide', 'related': ['sugar-mommy', 'sugar-mama', 'find-sugar-mommy', 'sugar-mommy-taiwan', 'mature-women-dating'],
   'title': 'Sugar Mommy 新手指南：如何在甜心交友中認識對的人｜微糖 1/3 Sugar',
   'desc': '事業有成的女性，想認識相處舒服的年輕男生或女生？微糖整理給 Sugar Mommy 的新手指南：檔案、生活方式預算、財力認證、隱私與安全。',
   'h1': 'Sugar Mommy 新手指南',
   'lead': 'Sugar Mommy 是事業有成、願意照顧另一半的女性。越來越多人選擇這樣的關係：坦誠、平等，也不必配合別人的期待。',
   'sections': [('先想清楚你想要什麼', ['你想要的是固定的陪伴、偶爾一起旅行，還是能一起吃飯聊天的對象？在檔案上寫清楚，能幫你過濾掉不合適的人。', '「生活方式預算」是一起用餐、旅行、禮物與生活照顧的大約範圍；也可以選「見面再談」。']),
                ('保護你的隱私', ['可以開啟「不出現在探索」，只讓你心動過、聊過的人看到你；照片可以設成私密或模糊，只給你同意的人看。', '你的手機與 Email 永遠不會顯示給其他會員；在站內聊天、約時間，不必交換私人聯絡方式。']),
                ('讓對方更信任你', ['自願申請「財力認證」，上傳一份財力文件（姓名可以遮住），真人確認後檔案會顯示標章；甜心可以申請查看，你同意後才看得到。', '申請「真人認證」也能讓對方知道你是本人，提高回覆率。'])],
   'faq': [('Sugar Mommy 可以認識女生嗎？', '可以。註冊時選擇你想認識的對象：男生或女生都可以，探索只會顯示方向互相吻合的會員。'), ('財力認證一定要做嗎？', '不需要，這是自願的加分項目。文件只給你同意的甜心查看，你可以隨時刪除。'), ('使用要付費嗎？', '開站期間，所有會員都免費使用全部功能；正式收費前會提前公告，不會自動扣款。')]},
  {'slug': 'age-gap',
   'title': '年齡差距大的戀愛可以嗎？年下、年上關係的相處之道｜微糖 1/3 Sugar',
   'desc': '和年紀差很多的人交往，會不會沒話聊？怎麼面對別人的眼光？微糖整理年齡差距關係的優點、常見的摩擦，以及讓彼此相處舒服的方法。',
   'h1': '年齡差距大的關係，怎麼相處？',
   'lead': '年齡差距不是問題，期待不一致才是。很多年上、年下的關係之所以舒服，是因為一開始就說清楚彼此想要什麼。',
   'sections': [('年齡差距的好處', ['年長的一方通常生活穩定、懂得照顧人；年輕的一方帶來新的視野與活力。互補，常常比相似更有趣。']),
                ('常見的摩擦', ['生活節奏不同：一方想早點休息，一方想多出去走走。作息與見面頻率，最好一開始就聊。', '朋友圈不同：不一定要融入對方所有的社交場合，給彼此保留自己的空間。']),
                ('讓關係舒服的三件事', ['把期待說清楚：見面頻率、相處方式、彼此能給的時間。', '尊重對方的節奏，不要用「我比較有經驗」或「你不懂」來說服對方。', '把對方當成平等的伴侶，而不是需要被教育或被供養的人。'])],
   'faq': [('年齡差多少算大？', '沒有標準。重要的是彼此是否都是成年人、是否自願，以及相處起來舒不舒服。'), ('可以只看特定年齡範圍的會員嗎？', '可以。在微糖的探索裡設定年齡範圍，就只會看到符合條件的會員。'), ('微糖的會員年齡限制？', '僅限年滿 18 歲的成年人註冊。')]},
  {'slug': 'privacy-tips',
   'title': '交友網站怎麼保護隱私？不被熟人發現的 6 個方法｜微糖 1/3 Sugar',
   'desc': '用交友網站怕被同事、朋友認出來？微糖整理保護隱私的 6 個方法：隱身、隱藏上線、私密照與模糊照、不交換聯絡方式、照片浮水印與封鎖。',
   'h1': '交友時，怎麼保護自己的隱私？',
   'lead': '想認識新的人，不代表要讓所有人知道。以下 6 個方法，讓你在交友時保有自己的空間。',
   'sections': [('不想被熟人看到', ['一、開啟「不出現在探索」：只有你心動過、正在聊天的人看得到你。', '二、隱藏上線狀態：別人看不到你「在線上」或「今天上線」。', '三、封鎖認識的人：封鎖後，雙方都看不到彼此。']),
                ('照片只給想給的人看', ['四、把照片設成「私密照」或「模糊照」：其他人只看得到上鎖或模糊的版本，你同意後對方才看得到清楚的照片，也可以隨時收回。', '五、照片與聊天照片都會加上看照片的人自己的浮水印，不能下載，就算被截圖也查得到來源。']),
                ('個人資料不外流', ['六、在站內聊天、約時間，不急著交換 LINE 或電話；微糖不會把你的手機號碼、Email 顯示給任何會員。'])],
   'faq': [('隱身後還能主動傳訊息嗎？', '可以。你主動心動或傳訊息的人，就看得到你的檔案。'), ('刪除帳號後資料會留著嗎？', '刪除帳號後，你的檔案、照片、對話與手機號碼都會永久刪除。'), ('別人截圖我的照片怎麼辦？', '照片上會有看照片那個人的浮水印，可以追查來源；遇到不當散布，請檢舉並保留證據，必要時報警。')]}
]

CSS = '''
:root{--ink:#1A1A1A;--grey:#5f5b57;--rule:#E3E1DD;--wine:#B04A62;--paper:#F7F6F4}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,BlinkMacSystemFont,"PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif;color:var(--ink);background:#fff;line-height:1.9;line-break:strict;overflow-wrap:break-word;-webkit-font-smoothing:antialiased}
p,li,dd,.lead{text-wrap:pretty}
span.w{white-space:nowrap;display:inline!important;margin:0!important;font:inherit!important;color:inherit!important}
html{overflow-x:hidden}
a{color:inherit;text-underline-offset:4px}
header{border-bottom:1px solid var(--rule)}
header .in,main,footer .in{max-width:760px;margin:0 auto;padding:0 22px}
header .in{height:64px;display:flex;align-items:center;justify-content:space-between}
.logo{display:inline-flex;align-items:center;gap:10px;font-family:"Noto Serif TC",serif;font-size:21px;letter-spacing:.12em;text-decoration:none}
.logo img{width:26px;height:26px}
.top a.btn{min-height:40px;padding:0 18px;font-size:13px}
h1,h2{font-family:"Noto Serif TC",serif;font-weight:300;letter-spacing:.06em;line-height:1.45;text-wrap:balance}
h1{font-size:32px;margin:56px 0 18px}
h2{font-size:21px;margin:44px 0 12px}
p{margin:0 0 14px;color:#333}
.lead{font-size:17px;color:var(--ink)}
.topcta{display:flex;flex-wrap:wrap;gap:12px;margin:28px 0 8px}
.wtop{margin:22px 0 4px;padding:12px 16px;background:#F7EEF0;border-left:2px solid #B04A62;font-size:14px;line-height:1.8;color:#3A3A3A}.wtop a{color:#B04A62;font-weight:600;white-space:nowrap}
.kicker a{color:inherit;text-decoration:none}
.tw{overflow-x:auto;margin:20px 0}
table{border-collapse:collapse;width:100%;min-width:620px;font-size:14px;line-height:1.6}
th,td{border:1px solid #e3ddd2;padding:10px 12px;text-align:left;vertical-align:top}
thead th{background:#f4efe5;font-weight:500}
tbody th{font-weight:500;white-space:nowrap;background:#faf7f1}
tbody td:last-child{background:#fbf3f4}
.kicker{font-size:12px;letter-spacing:.2em;color:var(--wine);margin-top:48px}
.faq{margin-top:50px;border-top:1px solid var(--rule)}
.faq details{border-bottom:1px solid var(--rule);padding:16px 0}
.upd{color:var(--grey);font-size:13px;margin:-6px 0 22px}
.faq summary{cursor:pointer;font-weight:500;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"＋";float:right;color:var(--grey)}
.faq details[open] summary::after{content:"－"}
.faq details p{margin:10px 0 0}
.cta{margin:56px 0 30px;padding:36px 28px;background:var(--paper);text-align:center}
.cta p{margin-bottom:20px}
.cta .qz{margin:18px 0 0;font-size:15px}.cta .qz a{text-decoration:underline;text-underline-offset:3px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 30px;border:1px solid var(--ink);text-decoration:none;font-size:14px;letter-spacing:.2em;margin:4px}
.btn.primary{background:#111;border-color:#111;color:#fff}
.more{margin:40px 0 0;font-size:14px;color:var(--grey)}
.hub{list-style:none;margin:30px 0 0;border-top:1px solid var(--rule)}.hub li{border-bottom:1px solid var(--rule)}.hub a{display:block;padding:18px 0;text-decoration:none}.hub b{display:block;font-weight:500;font-size:17px;text-wrap:balance}.hub span{display:block;font-size:14px;color:var(--grey);margin-top:4px}
.more a{margin-right:14px;display:inline-block;padding:6px 0}
footer{border-top:1px solid var(--rule);margin-top:40px;padding:34px 0 44px;font-size:12px;color:var(--grey);text-align:center}
footer a{margin:0 8px;display:inline-block;padding:6px 0}
footer .copy{margin-top:12px}
@media(max-width:600px){h1{font-size:26px;margin-top:40px}.top a.btn{padding:0 14px}}
'''

import sys, os as _os
sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from guides_extra import EXTRA
PAGES += EXTRA
from guides_boost import apply as _boost
_boost(PAGES)

import unicodedata as _ud
def short_title(t):
    """Google 約顯示 66 個半形寬度；太長時把品牌尾巴縮成「｜微糖」，關鍵字留在前面"""
    w = lambda x: sum(2 if _ud.east_asian_width(c) in 'WF' else 1 for c in x)
    return t.replace('｜微糖 1/3 Sugar', '｜微糖') if w(t) > 66 else t

def page(p, hub_items=None, hub_ld=None):
    e = html.escape
    url = f"{SITE}/{p['slug']}/"
    def blk(x):
        if isinstance(x, dict):
            return ('<div class="tw" tabindex="0" role="region" aria-label="比較表，可以左右滑動"><table><thead><tr>' + ''.join(f'<th>{e(c)}</th>' for c in x['head']) + '</tr></thead><tbody>'
                    + ''.join('<tr>' + ''.join(f'<th scope="row">{e(c)}</th>' if i == 0 else f'<td>{e(c)}</td>' for i, c in enumerate(r)) + '</tr>' for r in x['rows'])
                    + '</tbody></table></div>')
        return "<p>" + re.sub(r"\[\[(.+?)\|(/[^\]|]*)\]\]", r'<a href="\2">\1</a>', e(x)) + "</p>"
    # Bing 建議：description 太短（它用英文標準算字數）。不到 100 字的補一句平台介紹
    if len(p['desc']) < 100 and '1/3 Sugar 是台灣真人審核' not in p['desc']:
        p = dict(p, desc=p['desc'].rstrip() + ('微糖 1/3 Sugar 是台灣真人審核的甜心交友平台，女生免費加入，照片可模糊或私密，僅限 18 歲以上。' if p.get('women') else '微糖 1/3 Sugar 是台灣真人審核、重視隱私的甜心交友平台，開站期間所有功能免費，僅限 18 歲以上。'))
    sections = ''.join(f"<h2>{e(h)}</h2>" + ''.join(blk(x) for x in ps) for h, ps in p['sections'])
    faq = ''.join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in p['faq'])
    k = [o['slug'] for o in PAGES].index(p['slug']) if p['slug'] in [o['slug'] for o in PAGES] else -1
    bys = {o['slug']: o for o in PAGES}
    rel = [bys[x] for x in p.get('related', []) if x in bys] or ([PAGES[(k + i) % len(PAGES)] for i in range(1, 5)] if k >= 0 else [])
    others = ''.join(f'<a href="/{o["slug"]}/">{e(o["h1"].rstrip("？"))}</a>' for o in rel) + '<a href="/guide/">看全部指南</a>'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": url, "url": url, "name": p['title'], "description": p['desc'], "inLanguage": "zh-TW",
         "isPartOf": {"@id": f"{SITE}/#site"}, "dateModified": LASTMOD.get(p['slug'], TODAY),
         "author": {"@id": f"{SITE}/#org"}, "publisher": {"@id": f"{SITE}/#org"}},
        {"@type": "Organization", "@id": f"{SITE}/#org", "name": "微糖 1/3 Sugar", "url": f"{SITE}/",
         "logo": f"{SITE}/brand/apple-touch-icon.png", "email": "support@onethirdsugar.com", "alternateName": ["微糖", "微糖交友", "1/3 Sugar"], "description": "台灣的甜心交友網站，2026 年開站，台灣團隊經營。", "foundingDate": "2026", "areaServed": {"@type": "Country", "name": "台灣"}, "address": {"@type": "PostalAddress", "addressCountry": "TW"},
         "sameAs": ["https://www.instagram.com/onethirdsugar.tw/", "https://www.threads.com/@onethirdsugar.tw", "https://onethirdsugar.blogspot.com/", "https://sites.google.com/view/onethirdsugar"]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p['faq']]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "微糖", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": p['h1'].rstrip('？'), "item": url}]}]}
    if p.get('terms'):   # 詞彙表頁：標成 DefinedTermSet，讓 AI 當正式定義引用
        ld['@graph'].append({"@type": "DefinedTermSet", "@id": url + "#terms", "name": p['h1'].rstrip('？'), "inLanguage": "zh-TW",
            "hasDefinedTerm": [{"@type": "DefinedTerm", "name": n, "description": d, "inDefinedTermSet": url + "#terms"} for n, d in p['terms']]})
    csp = ("default-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; "
           "img-src 'self' data:; script-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'")
    return f'''<!DOCTYPE html>
<html lang="zh-Hant-TW">
<head>
<meta charset="UTF-8">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(short_title(p['title']))}</title>
<meta name="description" content="{e(p['desc'])}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="微糖 1/3 Sugar">
<meta property="og:title" content="{e(short_title(p['title']))}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/brand/og.png">
<meta property="og:locale" content="zh_TW">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/brand/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/brand/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="/guides.css">
<script src="/fonts.js" defer></script>
<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@300;400&display=optional"></noscript>
<script type="application/ld+json">{json.dumps(hub_ld or ld, ensure_ascii=False)}</script>
</head>
<body>
<header><div class="in top"><a class="logo" href="/"><img src="/brand/mark-black.svg" alt="">微糖</a><a class="btn primary" href="/#/auth">免費加入</a></div></header>
<main>
<p class="kicker">{'認識甜心交友' if p['slug'] == 'sugar-dating' else '<a href="/sugar-dating/">認識甜心交友</a>'}</p>
<h1>{e(p['h1'])}</h1>
<p class="lead">{e(p['lead'])}</p>
<p class="upd">微糖編輯部・{LASTMOD.get(p['slug'], TODAY)[:4]} 年 {int(LASTMOD.get(p['slug'], TODAY)[5:7])} 月更新</p>
{p['top_cta_html'] if p.get('top_cta_html') else ('<p class="topcta"><a class="btn primary" href="/#/auth">3 分鐘免費加入</a><a class="btn" href="/quiz/match/">先玩測驗：你適合大叔還是小狼狗？</a></p>' if p.get('top_cta') else ('<p class="wtop">女生加入免費・照片可模糊・可設定只讓你心動的人傳訊息　<a href="/#/auth">免費加入當甜心 ›</a></p>' if p.get('women') else ''))}
{sections}
{f'<ul class="hub">{hub_items}</ul>' if hub_items else ''}
{f'<section class="faq"><h2>常見問題</h2>{faq}</section>' if faq else ''}
{'<section class="cta"><p><a href="/">微糖甜心交友</a>每位會員真人審核，你決定誰可以傳訊息，照片可以模糊或私密。開站期間完全免費。</p><a class="btn primary" href="/#/auth">女生免費加入當甜心</a><a class="btn" href="/for-sugar-baby/">女生為什麼選微糖</a><p class="qz">先玩個測驗：<a href="/quiz/care/">你最需要哪一種被照顧？</a>・<a href="/quiz/animal/">你是貓系、狗系還是狐系戀人？</a></p></section>' if p.get('women') else '<section class="cta"><p>微糖是真人審核、重視隱私的<a href="/">台灣甜心交友平台</a>。開站期間全部免費。</p><a class="btn primary" href="/#/auth">免費加入微糖</a><a class="btn" href="/">看看微糖</a></section>'}
{f'<p class="more">延伸閱讀：{others}</p>' if not hub_items else ''}{('<p class="more">微糖部落格：' + ''.join(f'<a href="{u}" rel="noopener">{e(t)}</a>' for u, t in (p.get('ext') or []) + BLOG_LINKS.get(p['slug'], [])) + '</p>') if (p.get('ext') or BLOG_LINKS.get(p['slug'])) else ''}
</main>
<footer><div class="in"><a href="/">微糖・台灣甜心交友</a><a href="/about/">關於微糖</a><a href="/sugar-dating/">甜心交友是什麼</a><a href="/guide/">甜心交友指南</a><a href="/#/safety">安全須知</a><a href="/#/guidelines">社群守則</a><a href="/#/privacy">隱私政策</a><a href="/#/terms">使用條款</a>
<p class="copy">© 2026 微糖 1/3 Sugar・僅限 18 歲以上成年人使用・平台不經手會員之間的任何金錢。</p></div></footer>
</body>
</html>
'''

(ROOT / 'guides.css').write_text(CSS.strip() + '\n', encoding='utf-8')
import hashlib
_LM_FILE = ROOT / 'tools' / 'lastmod.json'
try: _LM = json.loads(_LM_FILE.read_text(encoding='utf-8'))
except Exception: _LM = {}
def _lm(key, obj):
    h = hashlib.sha1(json.dumps(obj, ensure_ascii=False, sort_keys=True, default=str).encode()).hexdigest()[:12]
    old = _LM.get(key)
    if not old or old.get('h') != h:
        _LM[key] = {'h': h, 'd': TODAY}
    return _LM[key]['d']

# 微糖 Blogger 文章：從網站相關指南頁連過去（站外文章被收錄、AI 引用時能對上網站）
B1 = ('https://onethirdsugar.blogspot.com/2026/12/blog-post.html', '甜心交友是什麼？2026 台灣甜心交友新手完整說明')
BLOG_LINKS = {
    'sugar-dating': [B1],
    'how-to-start-sugar-dating': [B1],
}

LASTMOD = {p['slug']: _lm(p['slug'], {k: v for k, v in p.items() if k != 'related'}) for p in PAGES}
for p in PAGES:
    d = ROOT / p['slug']; d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(page(p), encoding='utf-8')

def hub():
    e = html.escape
    url = f'{SITE}/guide/'
    items = ''.join(f'<li><a href="/{p["slug"]}/"><b>{e(p["h1"])}</b><span>{e(p["desc"])}</span></a></li>' for p in PAGES)
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "url": url, "name": "甜心交友指南｜微糖 1/3 Sugar", "inLanguage": "zh-TW",
          "hasPart": [{"@type": "WebPage", "url": f"{SITE}/{p['slug']}/", "name": p['title']} for p in PAGES]}
    t = page({'slug': 'guide', 'title': '甜心交友指南：Sugar Daddy、Sugar Mommy、糖寶是什麼？新手到安全一次看懂｜微糖 1/3 Sugar',
              'desc': '微糖整理的甜心交友指南：包養與甜心交友的差別、Sugar Daddy／Sugar Mommy／甜心是什麼、開場白與自介怎麼寫、各地約會與安全守則。',
              'h1': '甜心交友指南', 'lead': '第一次接觸甜心交友？從這裡開始，認識它是什麼、怎麼開始，以及怎麼保護自己。', 'sections': [], 'faq': []}, hub_items=items, hub_ld=ld)
    d = ROOT / 'guide'; d.mkdir(exist_ok=True); (d / 'index.html').write_text(t, encoding='utf-8')
hub()

urls = [(f'{SITE}/', '1.0', 'weekly'), (f'{SITE}/guide/', '0.9', 'weekly')] + [(f'{SITE}/quiz/', '0.9', 'monthly'), (f'{SITE}/quiz/match/', '0.9', 'monthly'), (f'{SITE}/quiz/care/', '0.9', 'monthly'), (f'{SITE}/quiz/animal/', '0.9', 'monthly')] + [(f"{SITE}/{p['slug']}/", '0.8', 'monthly') for p in PAGES]
import subprocess, shutil
if shutil.which('node'):
    files=[str(ROOT / p['slug'] / 'index.html') for p in PAGES]+[str(ROOT / 'guide' / 'index.html')]
    subprocess.run(['node', str(ROOT / 'tools' / 'wbr.js'), *files], check=True)
else:
    print('注意：找不到 node，介紹頁沒有加上斷行點')
(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{u}</loc><lastmod>{LASTMOD.get(u.rstrip("/").rsplit("/",1)[-1], TODAY) if u.count("/")==4 else TODAY}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>\n' for u, pr, c in urls)
    + '</urlset>\n', encoding='utf-8')
def _plain(x):
    if isinstance(x, dict):
        return '\n'.join('｜'.join(r) for r in [x['head']] + x['rows'])
    return re.sub(r"\[\[(.+?)\|(/[^\]|]*)\]\]", lambda m: f"{m.group(1)}（{SITE}{m.group(2)}）", x)
full = ['# 微糖 1/3 Sugar：甜心交友指南全文', '', f'> 來源 {SITE}/ ・{TODAY} 更新。微糖 1/3 Sugar 是台灣的甜心交友平台，僅限 18 歲以上成年人，平台不經手會員之間的任何金錢。', '']
for p in PAGES:
    full += [f"## {p['h1']}", f"網址：{SITE}/{p['slug']}/", '', p['lead'], '']
    for h, ps in p['sections']:
        full += [f"### {h}"] + [_plain(x) for x in ps] + ['']
    if p['faq']:
        full += ['### 常見問題'] + [f"問：{q}\n答：{a}" for q, a in p['faq']] + ['']
(ROOT / 'llms-full.txt').write_text('\n'.join(full), encoding='utf-8')
_LM_FILE.write_text(json.dumps(_LM, ensure_ascii=False, indent=0, sort_keys=True), encoding='utf-8')
print('寫出', len(PAGES), '頁介紹頁與 sitemap.xml')
