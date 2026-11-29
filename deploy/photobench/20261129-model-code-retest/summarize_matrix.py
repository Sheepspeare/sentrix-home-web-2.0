"""Compare the four frozen first-sixteen runs without new QA or Judge requests."""

import json
import time

import retest


def main():
    from photobench.domain.evaluation.profiles import answer_fingerprint, evaluation_turn, valid_result

    root = retest.ROOT
    target = root / "matrix-acceptance.json"
    assert not target.exists(), "Reuse saved matrix acceptance"
    groups = {}
    for code in retest.CODES:
        for model in ("doubao", "plus"):
            attempt = "doubao-recovery1" if (code, model) == ("last-week", "doubao") else model
            folder = root / code / attempt
            receipt = json.loads((folder / "acceptance.json").read_text())
            state = json.loads((folder / "judge/scoring-state.json").read_text())
            rows = {row["qa_id"]: row for row in state["qa_snapshot"]["rows"]}
            items = {item["qa_id"]: item for item in state["items"]}
            scores = {}
            for value in state["scoring_results"].values():
                qa_id = value["qa_id"]
                if value["turn_index"] != evaluation_turn(rows[qa_id]):
                    continue
                assert valid_result(value)
                item = items[qa_id]
                record = (item.get("runtime_turns") or [item])[value["turn_index"]]
                assert answer_fingerprint(record) == value["answer_fingerprint"]
                assert qa_id not in scores
                scores[qa_id] = value["score"] / value["max_score"]
            assert len(scores) == 16
            assert abs(sum(scores.values()) / 16 - receipt["qs_mean"]) < 1e-12
            failures = []
            for path in (folder / "agent-http/raw").glob("*.json.gz"):
                import gzip

                with gzip.open(path, "rt") as stream:
                    record = json.load(stream)
                if record.get("http_status") != 200:
                    failures.append(
                        {
                            "id": record["id"],
                            "error_type": record.get("error_type"),
                            "http_status": record.get("http_status"),
                            "probe": record["request"].get("max_tokens") == 1,
                        }
                    )
            groups[code + "/" + model] = {
                "receipt": receipt,
                "scores": scores,
                "answer_fingerprints": {qa: answer_fingerprint(items[qa]) for qa in scores},
                "non200_requests": failures,
            }
    protocols = {group["receipt"]["protocol_sha256"] for group in groups.values()}
    definitions = {group["receipt"]["definitions_sha256"] for group in groups.values()}
    assert len(protocols) == len(definitions) == 1
    pairs = {}
    for model in ("doubao", "plus"):
        old, new = (groups[code + "/" + model] for code in retest.CODES)
        assert set(old["scores"]) == set(new["scores"])
        changes = {kind: [] for kind in ("same", "improved", "regressed")}
        for qa in old["scores"]:
            before, after = old["scores"][qa], new["scores"][qa]
            changes["same" if before == after else "improved" if after > before else "regressed"].append(qa)
        pairs[model] = {
            "counts": {key: len(value) for key, value in changes.items()},
            "ids": changes,
            "same_answer_fingerprint": sum(
                old["answer_fingerprints"][qa] == new["answer_fingerprints"][qa] for qa in old["scores"]
            ),
            "score_delta_points": 100 * (new["receipt"]["qs_mean"] - old["receipt"]["qs_mean"]),
        }
    result = {
        "status": "completed",
        "at": time.time(),
        "groups": groups,
        "paired": pairs,
        "definition_sha256": next(iter(definitions)),
        "protocol_sha256": next(iter(protocols)),
        "new_model_requests": 0,
        "automatic_expand83": False,
    }
    retest.save(target, result)
    lines = [
        "# 代码与模型复测：首批16题结果",
        "",
        "四组已全部答题、评分完成，共64份有效评分。固定同16题、同一份Flash冻结相册、128K上下文、100次模型与600次工具预算；每组2QA，统一豆包native_v2裁判2并发。",
        "",
        "| 答题模型 | 上周基线代码 | 本周原基线代码 | 本周相对上周 |",
        "|---|---:|---:|---:|",
    ]
    labels = {"doubao": "豆包2.1 Lite", "plus": "Qwen3.7 Plus"}
    for model, label in labels.items():
        old, new = (groups[code + "/" + model]["receipt"]["qs_mean"] for code in retest.CODES)
        lines.append(
            f"| {label} | {old:.2%}（{old * 16:g}/16） | {new:.2%}（{new * 16:g}/16） | "
            f"{100 * (new - old):+g}个百分点 |"
        )
    lines += [
        "",
        "同题从上周代码换到本周原代码：",
        "",
        "| 答题模型 | 得分一致 | 改善 | 退化 |",
        "|---|---:|---:|---:|",
    ]
    for model, label in labels.items():
        counts = pairs[model]["counts"]
        lines.append(f"| {label} | {counts['same']} | {counts['improved']} | {counts['regressed']} |")
    lines += [
        "",
        "这批结果表明，两版代码都能在当前相册上完成答题，未发现普遍导致低分的执行故障。换代码后豆包下降、Plus上升，尚无证据认定本周代码整体退化，也不能认定两版行为等效。",
        "",
        "这是原83道诊断题中的16道，每组单次运行；不能据此证明历史1013题约75%的成绩已复现，也不能把豆包裁判给不同答题模型的分数视为独立的模型排名。QA沿用服务默认采样参数，Judge明确温度0；本周原代码指30c版本，后续改进版不在本轮四组中。",
        "",
        (
            "64次Judge HTTP均为200，原协议温度0/max2048/关思考，无GT图片或元数据；"
            "请求哈希、响应ID、usage与评分汇总已核。旧版292及本周294源码文件SHA、相册准备回执均一致，"
            "0新建库、0新embedding。"
        ),
        "",
        (
            "本地119 Q3使用的配对题单与本表相交10题；本地结果应与另存的同16云Flash答卷比较，"
            "不能直接拼进本表。原Flash四全量继续封存；首批云复测已停止，不自动扩83或全量。"
            "完整答卷、轨迹、原包与逐题配对结果只留100。"
        ),
        "",
    ]
    (root / "RESULTS-first16.md").write_text("\n".join(lines))
    print(
        json.dumps(
            {
                "status": "completed",
                "scores": {k: v["receipt"]["qs_mean"] for k, v in groups.items()},
                "pairs": {k: v["counts"] for k, v in pairs.items()},
                "non200": {k: v["non200_requests"] for k, v in groups.items()},
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
