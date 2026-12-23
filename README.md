# 漢字深海・百鬼漢字夜行

ブラウザーで遊べる漢字ゲームが二つ。スマホでもパソコンでも、登録なしで遊べる。

| | |
|---|---|
| **[漢字深海](https://qiu-glitch.github.io/kanji-games/deep/)** | 海面から水深 10,920 m まで、漢字の問題に答えながら潜っていく |
| **[百鬼漢字夜行](https://qiu-glitch.github.io/kanji-games/yokai/)** | 夜道で出会う28の妖怪を、漢字の御札で封じていく |

どちらも 3,146 問を収録。小学校の漢字から、漢検1級、その先の極難まで、進むほど難しくなる。

## みんなで遊ぶ（2〜4人）

1. それぞれの端末で同じゲームを開き、「みんなで潜る」または「みんなで祓う」を押す
2. 一人が「部屋をつくる」を押す
3. ほかの人は QR コードを読みとるか、4けたの番号を入れる

協力と競争が選べる。

### インターネットなしで遊ぶ

このフォルダーをダウンロードして `python3 server.py` を実行すると、同じ Wi-Fi の端末どうしで遊べる。

## ホーム画面に置く

iPhone は Safari の共有ボタンから「ホーム画面に追加」、Android は Chrome のメニューから「ホーム画面に追加」。

## 使っているもの

- 読みの確認: [JMdict / KANJIDIC2](https://www.edrdg.org/)（© EDRDG、CC BY-SA 4.0）
- 筆順: [KanjiVG](https://kanjivg.tagaini.net/)（© Ulrich Apel、CC BY-SA 3.0）
- 書体: しっぽり明朝 B1、佑字 朴、ポッタ One、Noto Serif CJK、Barlow Condensed（SIL Open Font License 1.1）
- 通信: [PeerJS](https://peerjs.com/)、QRコード: qrcode-generator（MIT License）

ライセンスの全文は [LICENSES.txt](LICENSES.txt)。級の表示は目安で、日本漢字能力検定協会とは関係がない。
