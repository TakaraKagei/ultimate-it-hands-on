"""Terraform の plan と apply の考え方を、小さく再現するプログラム。

IaC では「あるべき姿（desired）」をコードに書きます。ツールは「今の状態（current）」と比べて、
足りないものは作り（+）、違うものは変え（~）、いらないものは消す（-）計画を立ててから、実行します。
"""
import json
import sys
from pathlib import Path


def plan(desired, current):
    """計画を (記号, 名前) のリストで返す。名前の順に並べる。"""
    actions = []
    for name in sorted(set(desired) | set(current)):
        # TODO 1: desired にだけあれば "+"（作る）、current にだけあれば "-"（消す）、
        #         両方にあって中身が違えば "~"（変える）。同じなら何もしない
        if name not in current:
            actions.append(("+", name))
        elif name not in desired:
            actions.append(("-", name))
        elif desired[name] != current[name]:
            actions.append(("~", name))
    return actions


def apply(desired, current, actions):
    """計画どおりに今の状態を変え、新しい状態を返す。"""
    state = dict(current)
    for sign, name in actions:
        # TODO 2: "+" と "~" なら state[name] を desired[name] にし、"-" なら state から消そう
        if sign == "-":
            del state[name]
        else:
            state[name] = desired[name]
    return state


if __name__ == "__main__":
    folder = Path("10-devops/03-iac")
    desired = json.loads((folder / "desired.json").read_text(encoding="utf-8"))
    # 今の状態：一度 apply したら state.json（Terraform の terraform.tfstate にあたる）、まだなら current.json
    state_file = folder / "state.json"
    current_file = folder / "current.json"
    if state_file.exists():
        current_file = state_file
    current = json.loads(current_file.read_text(encoding="utf-8"))
    actions = plan(desired, current)
    print(f"今の状態：{current_file.name}")
    print("計画（plan）：")
    for sign, name in actions:
        print(f"  {sign} {name}")
    counts = {"+": 0, "~": 0, "-": 0}
    for sign, name in actions:
        counts[sign] += 1
    print(f"作る {counts['+']}、変える {counts['~']}、消す {counts['-']}")
    if "--apply" in sys.argv:
        new_state = apply(desired, current, actions)
        state_file.write_text(json.dumps(new_state, ensure_ascii=False, indent=2), encoding="utf-8")
        print("実行（apply）して、新しい状態を state.json に保存しました。")
