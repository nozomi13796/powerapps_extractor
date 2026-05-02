# PowerAppsExtractor — Power Apps 仕様書生成の前処理ツール

Power Apps のアプリパッケージ（ZIP）から
Canvas App の YAML を自動抽出し、
Copilot に渡しやすい Markdown 形式に変換するツールです。

GUI で ZIP を選ぶだけで、
`[zipname]_src` フォルダに YAML → md が自動生成されます。

---

## ## 📦 使い方（ユーザー手順）

### 1. ZIP を展開する
pakage.zip を展開すると以下のファイルが入っています：

```
PowerAppsExtractor.exe
PROMPT.md
```

- `PowerAppsExtractor.exe` … ツール本体
- `PROMPT.md` … 仕様書生成用プロンプト（自由に編集可）

---

### 2. PROMPT.md を必要に応じて編集する
仕様書テンプレートをプロジェクトに合わせて変更できます。

---

### 3. PowerAppsExtractor.exe を起動する
ダブルクリックで起動します（GUI アプリなので黒い画面は出ません）。

---

### 4. Power Apps の ZIP ファイルを選択する
Power Apps からエクスポートした ZIP を選びます。

例：

```
取引先企業アプリ.zip
```

---

### 5. `[zipname]_src` フォルダが自動生成される
例：

```
取引先企業アプリ_src/
    ├─ App.md
    ├─ BrowseScreen.md
    ├─ DetailScreen.md
    ├─ EditScreen.md
    ├─ _EditorState.md
    └─ PROMPT.md
```

- YAML → md に変換済み
- PROMPT.md も自動コピー済み

---

### 6. Copilot に PROMPT.md → 各 md を順に貼り付ける
これで仕様書が自動生成できます。

---

## ## 🛠 対応している処理

- Power Apps パッケージ ZIP の解析
- 内部の `.msapp` の自動検出
- YAML（*.yaml）の抽出
- Markdown（*.md）への変換
- 出力フォルダ `[zipname]_src` の自動生成
- PROMPT.md の自動コピー

---

## ## ⚠ 注意点

- `.msapp` が含まれていない ZIP は処理できません
- 大規模アプリは抽出に数秒かかる場合があります
- PROMPT.md は自由に編集できます（exe の再ビルド不要）
