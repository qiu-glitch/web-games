# Web Games

ブラウザーで遊べるゲーム集。スマホでもパソコンでも、登録なしで遊べる。

**https://qiu-glitch.github.io/web-games/**

| | |
|---|---|
| **[漢字深海](https://qiu-glitch.github.io/web-games/deep/)** | 漢字クイズ。3,146問。小学校の漢字から、漢検1級、その先の極難まで。2〜4人でも遊べる |
| **[百鬼漢字夜行](https://qiu-glitch.github.io/web-games/yokai/)** | 漢字クイズ。28の妖怪が、それぞれちがう問題を出す。2〜4人でも遊べる |

## みんなで遊ぶ（2〜4人）

1. それぞれの端末で同じゲームを開き、「みんなで…」のボタンを押す
2. 一人が「部屋をつくる」を押す
3. ほかの人は QR コードを読みとるか、4けたの番号を入れる

部屋の番号の照合には [PeerJS](https://peerjs.com/) の公開サーバーを使い、ゲームのデータは端末どうしで直接やりとりする。直接つながらないネットワークでは、公開の中継サーバー（[EMQX](https://www.emqx.com/en/mqtt/public-mqtt5-broker) と [HiveMQ](https://www.hivemq.com/mqtt/public-mqtt-broker/)）を通る。送るのは、入力した名前と答えの成績だけ。

### インターネットなしで遊ぶ

このフォルダーをダウンロードして `python3 server.py` を実行すると、同じ Wi-Fi の端末どうしで遊べる。

## ホーム画面に置く

iPhone は Safari の共有ボタンから「ホーム画面に追加」、Android は Chrome のメニューから「ホーム画面に追加」。

## 使っているもの

- 漢字の読みの確認: [JMdict / KANJIDIC2](https://www.edrdg.org/)（© EDRDG、CC BY-SA 4.0）
- 筆順: [KanjiVG](https://kanjivg.tagaini.net/)（© Ulrich Apel、CC BY-SA 3.0）
- 書体: LINE Seed JP、佑字 朴、ポッタ One、しっぽり明朝 B1、Noto Sans / Serif CJK（SIL Open Font License 1.1）
- 通信: [PeerJS](https://peerjs.com/)、QRコード: qrcode-generator（MIT License）

ライセンスの全文は [LICENSES.txt](LICENSES.txt)。漢検の級の表示は目安で、日本漢字能力検定協会とは関係がない。
