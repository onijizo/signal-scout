# Hugging Face Lineage

Model Cardは手掛かりであり、weightsや実測の代替ではない。次を分離して比較する。

- base / continued pretraining / fine-tune / instruction tune
- adapter / LoRA / merged model
- distillation
- quantization
- format conversion such as GGUF
- serving/runtime wrapper

## Record

repo ID、revision/commit、files、format、parameter size、architecture、base models、adapters、merge recipe、quantizer、quantization method、dataset、training purpose、license、intended use、limitations、runtime、memory、context length、prompt template、evaluation conditions、download/update metadata、security signalsを記録する。

## Comparison

同一prompt、runtime、context、quantization、hardware、sampling、benchmark版、dataset contamination条件を揃えられない場合は差を明示する。download数やtrendingを品質証明にしない。

複数親mergeは全親とrecipeをedge化する。license継承、dataset由来、adapter/baseの互換性、unsafe serialization、remote code、pickle、custom loaderを安全性欄へ出す。明示承認なしにweights、code、loaderを実行しない。

量子化・GGUFはサイズ低下だけでなく、目的上重要な能力、runtime互換、metadata欠損、context、tokenizer、chat templateの劣化を確認する。
