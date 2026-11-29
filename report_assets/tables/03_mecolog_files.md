# T03. Chức năng các file MeCoLog

Chương 3; label `tab:mecolog-files`.

| File | Chức năng | Hàm/lớp | Nguồn |
| --- | --- | --- | --- |
| Drain.py | Drain: prefix tree, matching template, wildcard merge | Logcluster, Node, LogParser, __init__, hasNumbers, treeSearch, addSeqToPrefixTree, seqDist, fastMatch, getTemplate, outputResult, printTree, parse, load_data, preprocess, log_to_dataframe, generate_logformat_regex, get_parameter_list | tuanmartin-MeCoLog-8c446ac/Drain.py |
| config.py | Cấu hình mặc định train/test; khác cấu hình checkpoint thực chạy | get_params | tuanmartin-MeCoLog-8c446ac/config.py |
| dataloader.py | Dataset/loader tensor cho training | DataGenerator, __init__, __len__, __getitem__ | tuanmartin-MeCoLog-8c446ac/dataloader.py |
| model.py | ParamEncoder, GKI, RoPE, Transformer, CLS | _rotate_half, apply_rotary_pos_emb, RotaryEmbedding, ParamEncoder, ParamAwareEncoderLayer, Model, __init__, _build_cache, forward, encode | tuanmartin-MeCoLog-8c446ac/model.py |
| losses.py | APCL, prototypical contrastive và SupCon | prototypical_contrastive_loss, supervised_contrastive_loss, asymmetric_prototype_contrastive_loss | tuanmartin-MeCoLog-8c446ac/losses.py |
| meta_train.py | Episode sampling, encode, objective, Adam, checkpoint | sample_episode, _pad_seq_2d, _pad_seq_3d, build_episode_embeddings, encode_batches, sample_query_indices, plot_normal_abnormal_embeddings, run_embedding_viz, main | tuanmartin-MeCoLog-8c446ac/meta_train.py |
| meta_test.py | Prototype inference tổng quát; I/O ở top-level | ensure_experiment_csv_schema, encode_batches, balance_query_by_anomaly_ratio, sample_query_indices, _load_attack_label_map, _fine_class_colors, plot_embeddings, compute_prototypes, prototype_scores, _pad_seq_2d, _pad_seq_3d, scatter_group | tuanmartin-MeCoLog-8c446ac/meta_test.py |
| parse_log.py | Cấu hình parser dataset gốc |  | tuanmartin-MeCoLog-8c446ac/parse_log.py |
| parse_thunderbird.py | Parser Thunderbird; chưa có kết quả benchmark trong workspace |  | tuanmartin-MeCoLog-8c446ac/parse_thunderbird.py |
| preprocess/datasets.py | Đọc subset BGL/HDFS; labels/lineage/split | Line, Sequence, read_bgl, sample_block_labels, read_hdfs, class_counts, validate_split | tuanmartin-MeCoLog-8c446ac/preprocess/datasets.py |
| preprocess/parsing.py | DrainAdapter fit/freeze/transform | Event, DrainAdapter, __init__, content, tokens, unique_lines, fit, transform, mask_assignment, mask_typed_token | tuanmartin-MeCoLog-8c446ac/preprocess/parsing.py |
| preprocess/parameters.py | Typed parameters, vocab, signed log1p, P=8/C=16 | Parameter, parameter_type, normalize_number, normalize_path, extract_parameters, Vocabulary, character_value, encode_parameters, fit | tuanmartin-MeCoLog-8c446ac/preprocess/parameters.py |
| preprocess/embeddings.py | Frozen local SBERT 768D | embed_templates | tuanmartin-MeCoLog-8c446ac/preprocess/embeddings.py |
| preprocess/npz_io.py | Xuất/kiểm tra NPZ và metadata | vocabulary_manifest, build_arrays, validate_arrays, write_split | tuanmartin-MeCoLog-8c446ac/preprocess/npz_io.py |
| preprocess/__main__.py | Orchestrate preprocessing tái lập | peak_working_set_mib, arguments, run, main, MemoryCounters | tuanmartin-MeCoLog-8c446ac/preprocess/__main__.py |
| real_smoke_cpu/pre_final_audit.py | Locked scorer và pre-final development audit | seed_support, anomaly_partition, unit_mean, score, final_metadata, matching_rows, main, lineage | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/pre_final_audit.py |
| real_smoke_cpu/final_recovery.py | Serialization recovery; không thay scorer/model | python_value, save_json, save_csv, fixture_test, validate, main, save_with_preflight | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/final_recovery.py |
| real_smoke_cpu/prototype_experiments.py | Development sweep support/grouping/method | diverse_groups, anomaly_groups, scores, main | tuanmartin-MeCoLog-8c446ac/real_smoke_cpu/prototype_experiments.py |

Danh mục đầy đủ 191 file Python và 1.383 symbol nằm trong evidence/source_symbols.json; bảng này chọn các file liên quan thuật toán.

Nguồn: tuanmartin-MeCoLog-8c446ac/README.md; thesis-log-anomaly/docs/MECOLOG_HANDOFF.md
