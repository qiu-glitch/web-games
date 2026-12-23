# Web Games

ブラウザーで遊べるゲーム集。スマホでもパソコンでも、登録なしで遊べる。

**https://qiu-glitch.github.io/web-games/**

| | |
|---|---|
| **[カテ室のトリセツ](https://qiu-glitch.github.io/web-games/cath/)** | 学習ゲーム。医療の知識がない人が、PCI、EVT、TAVI、アブレーション、CTOを、2分のレッスンでまなんでから、人体の3Dモデルの上で手を動かして覚える。放送の画面を選ぶ中継ゲームつき |
| **[漢字深海](https://qiu-glitch.github.io/web-games/deep/)** | 漢字クイズ。3,146問。小学校の漢字から、漢検1級、その先の極難まで。2〜4人でも遊べる |
| **[百鬼漢字夜行](https://qiu-glitch.github.io/web-games/yokai/)** | 漢字クイズ。28の妖怪が、それぞれちがう問題を出す。2〜4人でも遊べる |

## みんなで遊ぶ（漢字の2作、2〜4人）

1. それぞれの端末で同じゲームを開き、「みんなで…」のボタンを押す
2. 一人が「部屋をつくる」を押す
3. ほかの人は QR コードを読みとるか、4けたの番号を入れる

部屋の番号の照合には [PeerJS](https://peerjs.com/) の公開サーバーを使い、ゲームのデータは端末どうしで直接やりとりする。直接つながらないネットワークでは、公開の中継サーバー（[EMQX](https://www.emqx.com/en/mqtt/public-mqtt5-broker) と [HiveMQ](https://www.hivemq.com/mqtt/public-mqtt-broker/)）を通る。送るのは、入力した名前と答えの成績だけ。

### インターネットなしで遊ぶ

このフォルダーをダウンロードして `python3 server.py` を実行すると、同じ Wi-Fi の端末どうしで遊べる。

## ホーム画面に置く

iPhone は Safari の共有ボタンから「ホーム画面に追加」、Android は Chrome のメニューから「ホーム画面に追加」。

## カテ室のトリセツについて

医療の知識がない人が、心臓カテーテル治療の流れと言葉を知るための学習ゲーム。手順や数字は、わかりやすくするために簡単にしている。実際の診断、治療、機器の使用の判断には使えない。症例は架空のもの。医療機器の情報は2026年12月24日に確認したもので、参考にしたページはゲームの「設定」→「このゲームについて・出典」にある。

## 使っているもの

- 人体の3Dデータ: [BodyParts3D 4.0](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/desc.html)（© ライフサイエンス統合データベースセンター、[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja)）。形を簡単にし、位置を変えて使っている
- カテ室のトリセツの音楽: Gemini で生成
- カテ室のトリセツの写真と動画（切り取って縮小。それぞれ元と同じライセンス）:
  - [冠動脈造影とPCIの動画（CAG+PTCA 67Yrs Male 10FPS）](https://commons.wikimedia.org/wiki/File:CAG%2BPTCA_67Yrs_Male_10FPS_%289%29.webm)（Suyash Dwivedi、CC BY-SA 4.0）
  - [IVUSの動画](https://commons.wikimedia.org/wiki/File:The-role-of-Intravascular-Ultrasound-in-the-management-of-spontaneous-coronary-artery-dissection-1476-7120-6-24-S4.ogv)（J. Arnold ほか, Cardiovascular Ultrasound 2008、CC BY 2.0）
  - [心腔内エコーの動画](https://commons.wikimedia.org/wiki/File:Preventing-complicated-transseptal-puncture-with-intracardiac-echocardiography-case-report-1476-7120-3-5-S1.ogv)（T. Shalganov ほか, Cardiovascular Ultrasound 2005、CC BY 2.0）
  - [大動脈弁狭窄症のエコー](https://commons.wikimedia.org/wiki/File:Stenosis_of_aortic_valve_E00862_%28CardioNetworks_ECHOpedia%29.webm)（CardioNetworks ECHOpedia、CC BY-SA 3.0）
  - [心房細動の心電図](https://commons.wikimedia.org/wiki/File:Afib_ecg_%28CardioNetworks_ECGpedia%29.jpg)（CardioNetworks ECGpedia、CC BY-SA 3.0）
  - [シースの写真](https://commons.wikimedia.org/wiki/File:Introducer_sheaths.jpg)（Maryam seyfikar、CC BY-SA 4.0）
  - [止血バンドの写真](https://commons.wikimedia.org/wiki/File:RACDband2025.jpg)（Vysotsky、CC BY-SA 4.0）
  - [ステントの写真](https://commons.wikimedia.org/wiki/File:Taxus_stent_FDA.jpg)（U.S. Food and Drug Administration、パブリックドメイン）
  - [カテーテル室の写真](https://commons.wikimedia.org/wiki/File:Herzkatheterlabor_modern.jpeg)（Neoflash、CC BY-SA 3.0）
  - [OCTの画像](https://doi.org/10.3390/jcdd12120497)（A. R. Papapanagiotou ほか, Journal of Cardiovascular Development and Disease、CC BY 4.0）
  - [足の動脈の造影](https://doi.org/10.7759/cureus.109305)（S. S. N. Zafar Ahmed, B. Ali, Cureus、CC BY 4.0）
  - [TAVIの透視](https://doi.org/10.1093/ehjcr/ytae040)（M. E. Diaz Nuila ほか, European Heart Journal: Case Reports、CC BY 4.0）
  - [心房の3Dマップ、PFA](https://doi.org/10.1093/ehjcr/ytag751)（K. Z. Thant ほか, European Heart Journal. Case Reports、CC BY 4.0）
  - [CTOの造影](https://doi.org/10.1002/ccr3.9504)（D. Wang ほか, Clinical Case Reports、CC BY 4.0）
- 漢字の読みの確認: [JMdict / KANJIDIC2](https://www.edrdg.org/)（© EDRDG、CC BY-SA 4.0）
- 筆順: [KanjiVG](https://kanjivg.tagaini.net/)（© Ulrich Apel、CC BY-SA 3.0）
- 書体: LINE Seed JP、佑字 朴、ポッタ One、しっぽり明朝 B1、Noto Sans / Serif CJK（SIL Open Font License 1.1）
- 通信: [PeerJS](https://peerjs.com/)、QRコード: qrcode-generator（MIT License）

ライセンスの全文は [LICENSES.txt](LICENSES.txt)。漢検の級の表示は目安で、日本漢字能力検定協会とは関係がない。
