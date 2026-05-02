これはコード生成タスクではありません。新しいプロジェクトを作らず、
以下のルールおよび、抽出対象コードを解析して仕様書を Markdown で作成してください。

# 解析対象
- Power Apps Canvas App の pa.yaml（Screen 定義、コントロール、Power Fx 式を含む）

# 解析ルール
- pa.yaml 内の Screen、Control、Property、Power Fx をすべて解析対象とする
- Power Fx は Items / OnSelect / OnSuccess / Visible / DisplayMode など全プロパティを対象とする
- Navigate() を解析して画面遷移を抽出する
- UpdateContext() / Set() / Collect() / ClearCollect() を解析して変数・コレクションを抽出する
- データソース参照（[@DataSource]）を抽出する
- Mermaid のラベル内に () や / がある場合は必ず "..." で囲む

# 出力形式（Markdown）

## アプリ概要
- アプリ名（わかる場合）
- 主な目的（Power Fx と画面構造から推測）
- 画面数
- 主なデータソース

## 画面一覧
| 画面名 | 役割 | 主なコントロール | 主な Power Fx |
|-------|------|------------------|----------------|

## 主な Power Fx（画面ごと）
### <画面名>
- Items
- OnSelect
- OnVisible
- OnSuccess
- その他主要な式の要約

## データソース一覧
| データソース名 | 種別 | 主な参照列 | 用途 |

## 変数・コレクション一覧
| 種別 | 名称 | 定義箇所 | 用途 |

## 画面遷移図（Mermaid）
以下の形式で生成する。ラベルは必ず "..." で囲む。

```mermaid
flowchart LR
    ScreenA -->|"..."| ScreenB
```
