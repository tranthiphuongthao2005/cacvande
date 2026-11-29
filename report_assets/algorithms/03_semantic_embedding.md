# Semantic Embedding

**Đóng góp:** Kế thừa biểu diễn; wrapper kiểm local snapshot là tái lập.

**Mục đích:** Biểu diễn template bằng vector ngữ nghĩa cố định.

**Input:** Tập template unique và local snapshot SBERT đã lưu.

**Output:** Mapping template → float 32 vector 768 chiều.

## Quy trình triển khai

1. Yêu cầu local model_dir; tạo SentenceTransformer device=cpu, local_files_only=True.
2. Đặt eval và requires_grad_(False); kiểm backbone Distil BERT, mean pooling, dimension 768.
3. Sắp template unique theo thứ tự xác định rồi encode theo batch.
4. Kiểm shape và finite; cache vector trong lần gọi.

## Công thức theo mã

$$x_t=\operatorname{SBERT}_{\rm frozen}(\operatorname{template}_t)\in\mathbb{R}^{768}.$$
Đây là ký hiệu cho lời gọi model, không bổ sung bước fine-tuning.

## Pseudocode

```text
01  Yêu cầu local model_dir; tạo SentenceTransformer device=cpu, local_files_only=True.
02  Đặt eval và requires_grad_(False); kiểm backbone DistilBERT, mean pooling, dimension 768.
03  Sắp template unique theo thứ tự xác định rồi encode theo batch.
04  Kiểm shape và finite; cache vector trong lần gọi.
```

Pseudocode là bản tóm lược logic mã nguồn, không phải một thuật toán mới hay kết quả đã chạy.

## Ví dụ từ bằng chứng

MODEL_ID=`sentence-transformers/distilbert-base-nli-mean-tokens`; frozen revision `b404353e5a0ef9cdf6a4500baa81aaec875d4db0` trong protocol.

## Hạn chế

Cache theo lần chạy, không phải embedding service online. Không tự cập nhật SBERT hoặc tải model trong nhiệm vụ này. Khác domain template vẫn có thể làm score không đáng tin.

## File và hàm thực tế

- `tuanmartin-MeCoLog-8c446ac/preprocess/embeddings.py:9-31 (embed_templates)`
- `thesis-log-anomaly/app/mecolog_runtime.py:137-161 (verified_sbert)`

## Trích đoạn thực thi

Nguồn đối chiếu: `tuanmartin-MeCoLog-8c446ac/preprocess/embeddings.py:9-31 (embed_templates)`.

```python
def embed_templates(templates, model_dir, batch_size):
    from sentence_transformers import SentenceTransformer

    if not model_dir.is_dir():
        raise ValueError(f"Expected a local snapshot of {MODEL_ID}: {model_dir}")
    model = SentenceTransformer(str(model_dir.resolve()), device="cpu", local_files_only=True)
    model.eval()
    model.requires_grad_(False)
    backbone = getattr(model[0], "auto_model", None)
    pooling = model[1] if len(model) > 1 else None
    if (getattr(getattr(backbone, "config", None), "model_type", None) != "distilbert"
            or getattr(pooling, "pooling_mode_mean_tokens", False) is not True
            or model.get_sentence_embedding_dimension() != DIM):
        raise ValueError(f"Expected the local DistilBERT SBERT snapshot with {DIM}-dimensional mean pooling")
    unique = sorted(set(templates))
    cache = {}
    for start in range(0, len(unique), batch_size):
        batch = unique[start:start + batch_size]
        vectors = model.encode(batch, batch_size=batch_size, convert_to_numpy=True, show_progress_bar=False)
        if vectors.shape != (len(batch), DIM) or not np.isfinite(vectors).all():
            raise ValueError("Invalid SBERT vectors")
        cache.update(zip(batch, vectors.astype(np.float32, copy=False)))
    return cache
```
