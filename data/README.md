# Data Layout

このディレクトリにはデモ用データを配置する。

## Dataset

- Dataset: MVTec AD
- Selected category: `hazelnut`
- Source: official MVTec AD category download

## Expected Structure

```text
data/
  raw/
    hazelnut.tar.xz
  mvtec_ad/
    hazelnut/
      train/
      test/
      ground_truth/
```

## Notes

- データ本体は `.gitignore` 対象
- 後続フェーズでは `data/mvtec_ad/hazelnut` を参照する
- MVTec AD は非商用ライセンスのため、デモ時にその旨を明示する
