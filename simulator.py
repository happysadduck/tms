class TuringMachine:
    def __init__(self, tape, rules, start_state="q0"):
        self.tape = list(tape) if tape else ["_"]
        self.head = 0
        self.state = start_state
        self.history = []
        self.rules = {}
        for rule in rules:
            current_state, read_char, write_char, direction, next_state = rule
            self.rules[(current_state, read_char)] = (write_char, direction, next_state)

    def get_tape_display(self, window_size=15):
        half = window_size // 2
        start = max(0, self.head - half)
        end = min(len(self.tape), self.head + half + 1)
        parts = []
        if start > 0:
            parts.append("...")
        for i in range(start, end):
            char = self.tape[i]
            if i == self.head:
                parts.append(f"▸{char}◂")
            else:
                parts.append(f" {char} ")
        if end < len(self.tape):
            parts.append("...")
        return "".join(parts)

    def step(self, verbose=False):
        if self.head < 0:
            self.tape.insert(0, "_")
            self.head = 0
        elif self.head >= len(self.tape):
            self.tape.append("_")

        current_char = self.tape[self.head]
        key = (self.state, current_char)

        if key not in self.rules:
            has_any = any(k[0] == self.state for k in self.rules.keys())
            if not has_any:
                return False
            else:
                available = [k[1] for k in self.rules.keys() if k[0] == self.state]
                raise RuntimeError(
                    f"卡住！状态'{self.state}'读到'{current_char}'，"
                    f"但该状态只有针对{available}的规则"
                )

        write_char, direction, next_state = self.rules[key]

        self.history.append(
            {
                "step": len(self.history) + 1,
                "state": self.state,
                "head": self.head,
                "read": current_char,
                "write": write_char,
                "move": direction,
                "next": next_state,
            }
        )

        self.tape[self.head] = write_char
        self.state = next_state

        if direction == "L":
            self.head -= 1
        elif direction == "R":
            self.head += 1

        return True

    def run(self, max_steps=1000, verbose=False):
        steps = 0
        if verbose:
            print(f"初始: 状态={self.state}, 纸带={self.get_tape_display()}")

        while steps < max_steps:
            try:
                if not self.step(verbose=verbose):
                    if verbose:
                        print(f"停机于状态 '{self.state}'")
                    break
            except RuntimeError as e:
                if verbose:
                    print(f"错误: {e}")
                    print(f"纸带: {self.get_tape_display()}")
                raise

            steps += 1
            if verbose:
                print(f"步骤{steps}: {self.get_tape_display()} 状态={self.state}")

        if steps >= max_steps:
            raise RuntimeError(f"超过最大步数 {max_steps}")

        result = "".join(self.tape).strip("_")
        return result, steps, self.state


inputs = ""  # 填入实际的输入内容
rules = [
    # 写入若干五元操作规则, 顺序随意
]
init_state = ""  # 填入实际的初始状态
tm = TuringMachine(inputs, rules, init_state)
out, steps, finla_state = tm.run(verbose=False)
print(f"结果纸带: '{out}'")
print(f"执行步数: {steps}")
print(f"最终状态: {finla_state}")
