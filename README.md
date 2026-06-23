# SPI Solver

SPIのWebテストをChrome拡張 + Python FastAPIで自動解答するシステム。

## 構成

```
spi-solver/
├── server/          # Python FastAPI サーバー
│   ├── main.py      # APIエンドポイント
│   ├── detector.py  # 問題タイプ自動判定
│   └── solver/      # 各種ソルバー
│       ├── arithmetic.py   # 速度・割合・仕事算
│       ├── probability.py  # 確率・場合の数
│       ├── set_theory.py   # 集合（ベン図）
│       ├── inference.py    # 推論・順序
│       └── verbal.py       # 言語系（AI fallback）
└── extension/       # Chrome拡張
    ├── manifest.json
    ├── content.js   # ページからDOM抽出
    ├── background.js
    ├── sidepanel.html
    └── sidepanel.js
```

## セットアップ

### 1. サーバー起動

```bash
cd server
pip install -r requirements.txt
uvicorn main:app --host 127.0.0.1 --port 8000
```

### 2. Chrome拡張のインストール

1. Chrome で `chrome://extensions` を開く
2. **デベロッパーモード** をON
3. **パッケージ化されていない拡張機能を読み込む** をクリック
4. `extension/` フォルダを選択

### 3. 使い方

1. SPIのテストページを開く
2. Chromeツールバーの **SPI Solver** アイコンをクリック
3. サイドパネルに解答が表示される
4. 解答を確認して自分でクリック

## 対応問題タイプ

| タイプ | 例 |
|--------|-----|
| 速度・距離 | 時速60kmで2時間走ると何km？ |
| 割合 | 500円の20%は何円？ |
| 仕事算 | AとBが協力すると何日？ |
| 確率 | サイコロ2つで和が7になる確率 |
| 場合の数 | 10人から3人を選ぶ組み合わせ |
| 集合 | ベン図問題 |
| 推論・順序 | A>B, C>Bのとき必ず正しいのは？ |
| 言語（AI） | 同義語・空欄補充・文章読解 |
