class TuringMachine:
    def __init__(self, tape, rules, start_state="q0"):
        # 纸带用列表表示，支持动态扩展
        self.tape = list(tape) if tape else ["_"]
        self.head = 0  # 指针位置
        self.state = start_state  # 当前状态

        # 解析五元组规则: (当前状态, 当前数值, 写入数值, 移动方向, 下一状态)
        self.rules = {}
        for rule in rules:
            if len(rule) != 5:
                raise ValueError(f"规则格式错误: {rule}，必须是五元组")
            current_state, read_char, write_char, direction, next_state = rule
            if direction not in ["L", "R", "N"]:
                raise ValueError(f"移动方向必须是 L, R 或 N，得到: {direction}")
            # 用 (当前状态, 读取字符) 作为键
            self.rules[(current_state, read_char)] = (write_char, direction, next_state)

    def step(self):
        """执行一步操作，返回是否继续运行"""
        # 确保指针位置有效，如果超出范围用 '_' 填充（空白符号）
        if self.head < 0:
            self.tape.insert(0, "_")
            self.head = 0
        elif self.head >= len(self.tape):
            self.tape.append("_")

        current_char = self.tape[self.head]
        key = (self.state, current_char)

        # 检查是否有对应的规则
        if key not in self.rules:
            # 检查这个状态是否有任何规则
            has_any_rule = any(k[0] == self.state for k in self.rules.keys())
            if not has_any_rule:
                # 没有任何状态跳转命令，停机
                return False
            else:
                # 卡住了：有这个状态的其他规则，但没有匹配当前符号的规则
                raise RuntimeError(
                    f"图灵机卡住！状态 '{self.state}' 下遇到未定义符号 '{current_char}'\n"
                    f"纸带位置: {self.head}, 纸带内容: {''.join(self.tape)}"
                )

        # 执行规则
        write_char, direction, next_state = self.rules[key]
        self.tape[self.head] = write_char
        self.state = next_state

        # 移动指针
        if direction == "L":
            self.head -= 1
        elif direction == "R":
            self.head += 1
        # 'N' 表示不移动

        return True

    def run(self, max_steps=10000, verbose=False):
        """运行图灵机直到停机或卡住"""
        steps = 0
        if verbose:
            print(f"初始: 状态={self.state}, 纸带={self.get_tape_display()}")

        while steps < max_steps:
            if not self.step():
                if verbose:
                    print(f"停机: 状态 '{self.state}' 没有可执行规则")
                break
            steps += 1
            if verbose:
                print(f"步骤{steps}: 状态={self.state}, 纸带={self.get_tape_display()}")

        if steps >= max_steps:
            raise RuntimeError(f"达到最大步数限制 {max_steps}，可能进入无限循环")

        # 清理纸带两端的空白符号
        tape_str = "".join(self.tape).strip("_")
        return tape_str, steps, self.state

    def get_tape_display(self):
        """获取可视化的纸带状态"""
        result = []
        for i, char in enumerate(self.tape):
            if i == self.head:
                result.append(f"[{char}]")
            else:
                result.append(f" {char} ")
        return "".join(result)


def parse_rules(rule_strings):
    """从字符串列表解析规则"""
    rules = []
    for s in rule_strings:
        # 移除括号并按逗号分割
        s = s.strip()
        if s.startswith("(") and s.endswith(")"):
            s = s[1:-1]
        parts = [p.strip() for p in s.split(",")]
        if len(parts) == 5:
            rules.append(tuple(parts))
        else:
            raise ValueError(f"无法解析规则: {rule_strings}")
    return rules


if __name__ == "main":
    intput = ""  # 填入实际的输入内容
    rules = [
        # 写入若干五元操作规则, 顺序随意
    ]
    init_state = ""  # 填入实际的初始状态
    tm = TuringMachine(input, rules, init_state)
    out, steps, finla_state = tm.run()
    print(f"结果纸带: '{out}'")
    print(f"执行步数: {steps}")
    print(f"最终状态: {finla_state}")
