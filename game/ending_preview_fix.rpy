label ending_preview_result:
    python:
        affection_map = [
            ("止水", affection_zhishui),
            ("小葵", affection_xiaokui),
            ("种芒", affection_zhongmang),
            ("茶汤泡饭", affection_ctpf),
            ("别凑", affection_bc),
        ]
        highest_affection = max(score for _, score in affection_map)
        top_characters = [name for name, score in affection_map if score == highest_affection]

    if len(top_characters) == 1:
        n "当前倾向角色：[top_characters[0]]。"
    else:
        n "当前倾向角色未定（并列：[', '.join(top_characters)]）。"

    return
