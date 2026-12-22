import argparse


def points(value: str) -> int:
    try:
        result = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("нужно целое число") from error
    if not 0 <= result <= 100:
        raise argparse.ArgumentTypeError("балл должен быть от 0 до 100")
    return result


def grade(score: int) -> str:
    for threshold, label in [(9000, "S"), (8000, "A"), (7000, "B"), (6000, "C")]:
        if score >= threshold:
            return label
    return "D"


def print_score(hundredths: int) -> str:
    return f"{hundredths // 100},{hundredths % 100:02d}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Моя геройская академия — учебный экзамен Юэй.")
    parser.add_argument("--rescue", required=True, type=points, help="спасение, 40%%")
    parser.add_argument("--control", required=True, type=points, help="контроль причуды, 30%%")
    parser.add_argument("--teamwork", required=True, type=points, help="работа в команде, 20%%")
    parser.add_argument("--endurance", required=True, type=points, help="выносливость, 10%%")
    parser.add_argument("--penalty", type=points, default=0, help="штраф вычитается из итогового балла")
    parser.add_argument("--target", type=points, default=70, help="проходной балл")
    args = parser.parse_args()

    rescue_weight = 40
    other = 30 * args.control + 20 * args.teamwork + 10 * args.endurance
    penalty = 100 * args.penalty
    raw = rescue_weight * args.rescue + other
    score = max(0, raw - penalty)
    target = 100 * args.target
    print(f"Баллы до штрафа — {print_score(raw)}.")
    print(f"Итог — {print_score(score)} из 100. Ранг {grade(score)}.")

    if score >= target:
        print(f"Цель достигнута. Запас над порогом — {print_score(score - target)}.")
    else:
        print(f"До цели не хватает {print_score(target - score)}.")
        missing = target + penalty - other
        required = (missing + rescue_weight - 1) // rescue_weight
        if required <= 100:
            print(f"При прочих равных балл за спасение должен быть не ниже {required}.")
        else:
            best = max(0, 100 * rescue_weight + other - penalty)
            print(f"Даже при 100 за спасение итог составит {print_score(best)}. "
                  "Нужно улучшить другие оценки или снизить штраф.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
