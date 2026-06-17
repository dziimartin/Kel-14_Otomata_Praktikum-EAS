class PDA:

    def process(self, string):

        stack = []
        state = "q0"
        log = ""

        push_count = 0
        pop_count = 0

        for char in string:

            log += f"\nRead : {char}\n"

            if state == "q0":

                if char == "a":

                    stack.append("a")
                    push_count += 1

                    log += "PUSH\n"
                    log += f"Stack : {stack}\n"

                elif char == "b":

                    if len(stack) == 0:
                        return False, log, stack, push_count, pop_count

                    state = "q1"

                    stack.pop()
                    pop_count += 1

                    log += "POP\n"
                    log += f"State : {state}\n"
                    log += f"Stack : {stack}\n"

                else:
                    return False, log, stack, push_count, pop_count

            elif state == "q1":

                if char == "b":

                    if len(stack) == 0:
                        return False, log, stack, push_count, pop_count

                    stack.pop()
                    pop_count += 1

                    log += "POP\n"
                    log += f"Stack : {stack}\n"

                else:
                    return False, log, stack, push_count, pop_count

        if state == "q1" and len(stack) == 0:
            return True, log, stack, push_count, pop_count

        return False, log, stack, push_count, pop_count