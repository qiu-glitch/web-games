# 漢字深海

海面から水深 10,920 m まで、漢字の問題に答えながら潜っていくゲーム。
やさしい小学校の漢字から、漢検1級、幽霊文字まで。スマホでもパソコンでも、ブラウザーで遊べる。

**遊ぶ → https://qiu-glitch.github.io/kanji-games/deep/**

## みんなで遊ぶ（2〜4人）

1. それぞれの端末で上のページを開き、「みんなで潜る」を押す
2. 一人が「部屋をつくる」を押す
3. ほかの人は QR コードを読みとるか、4けたの番号を入れる

協力（酸素を分けあう）と競争（2分間の深さくらべ）が選べる。登録やログインはいらない。

### インターネットなしで遊ぶ

このフォルダーをダウンロードして `python3 server.py` を実行すると、同じ Wi-Fi の端末どうしで遊べる。

## 使っているもの

- 読みの確認: [JMdict / KANJIDIC2](https://www.edrdg.org/)（© EDRDG、CC BY-SA 4.0）
- 筆順: [KanjiVG](https://kanjivg.tagaini.net/)（© Ulrich Apel、CC BY-SA 3.0）
- 書体: しっぽり明朝 B1、Noto Serif CJK、Barlow Condensed（SIL Open Font License 1.1）
- 通信: [PeerJS](https://peerjs.com/)、QRコード: qrcode-generator（MIT License）

ライセンスの全文は [LICENSES.txt](LICENSES.txt)。級の表示は目安で、日本漢字能力検定協会とは関係がない。
