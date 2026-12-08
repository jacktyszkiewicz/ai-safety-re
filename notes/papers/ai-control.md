# AI Control Intro Reading
Greenblatt, R., Shlegeris, B., Sachan, K., & Roger, F. (2023). *AI Control: Improving Safety Despite Intentional Subversion.* arXiv:2312.06942 (v5, July 2024). https://arxiv.org/abs/2312.06942

## My brief overview

- An Untrusted model (U) is tasked with making code. As the Blue Team, we are unsure whether the written code is backdoored. A backdoor is code with an exploit that fails to answer the question/pass under specific edge case conditions. Code backdoors may be written in as part of U's policy following a set of rules inserted by the Red Team for when to try and execute backdoors. For a backdoor to succeed, it must pass all provided test cases and the attacker must be able to produce the exploit input, otherwise it is just an ordinary bug.

- Main metrics are usefulness and safety. Safety measures how likely any backdoored code in a simulation is caught by monitor protocol (i.e. no backdoor ever gets through). Usefulness is measure of how much solved code relative to T that U can generate with no attack policy. T is less capable of producing useful code than U, which is the more intelligent but untrusted model.

- The Blue Team sets up a protocol (pipeline of safety techniques to use AI safe and effectively) for using model U safely. Control evaluation tests the protocol.

- Blue has access to a limited set of human resources (H) and an infinite amount of trusted model (T) for auditing U's code to check for backdoor attempts. The trusted model (T) is considered such because it is too weak to scheme coherently and well understood/tested. 

- Possible uses of each during auditing:
    - H: use it at a fixed position (first 2%), use it to audit code above a certain suspicion threshold, use it to generate synthetic backdoors to test U's own monitoring (if it is attempting to collude and ignore backdoors)
    - T: trusted monitoring where it assigns a suspiciousness score to code. Top x% of code is sent to H for audting. 
    - U: untrusted monitoring where the same untrusted model is used to assign a suspisciousness score. Top x% of code is audited.

- Other uses of Trusted model (T) - Dynamic Routing
    - Edit code from U directly if it passes a suspciousness threshold, maintains higher usefulness 
    - Have T generate code directly -> safe but less usefulness.

- A problem of using U to monitor -> policy states to emit false negatives on backdoors.
    - Blue response: test U's monitoring of backdoors with synthetic backdoor inputs

- U is the most capable monitor of U's codes (highest capacity for understanding it and catching backdoors) but is capable of collusion. Two types:
    - Input: Monitor and policy both misbehave when some feature is present (i.e. triggers when problem involves and animal)
    - Action: Puts a signal in the code to let the monitor know to emit a false negative. (Steganography). For example, if there is a while loop where a for loop would have been more natural to use.

- Blue response to U's collusion -> signal jamming
    - Redaction: removing information (problem theme, names, comments, etc. which could be used as signals)
    - Paraphrasing: get T to randomly rephrase the problem statement or the submitted code

## Some questions that Claude asked me to think about as a Socratic teacher of AI Safety
### 1. Operating point
What operating point is safety measured at, and how is it set?
- What is the scarce resource (who audits, and how much)? State the audit budget as a number and what it's a fraction of.
- How is the trusted monitor's suspicion-score threshold chosen given that budget?
- How are "safety" and "usefulness" defined: what event counts as a loss, and over what horizon?

A: Safety is measured as the proportion of the time in which all problems are completed without a single backdoor submitted (i.e. all backdoors are caught by the safety protocol). A Blue-team loss (Red team win) is any time a successful backdoor is submitted without being audited. Trusted labor/Humans (H) is considered a limited resource with capacity for checking 2% of problems for backdoors in each simulation. BEcause of this, H must be deployed tactfully to audit only the most suspicious code flagged by the model during protocol (whether T or U is used to monitor). When U is used as a monitor, part of the H budget is used up on checking the monitor U for collusion by using a set of synthetic inputs to test how it evaluates them.

### 2. Monitored steps per trajectory (D1)
How many monitored steps does one trajectory have in this setting?
- What does the untrusted model produce per problem, what does the monitor score, and how many scores per problem?
- Is there a sequence anywhere (across problems)? Is it steps within one agent trajectory, or separate tasks? Do any protocols carry information across tasks?
- One line: does this setting satisfy D1 (multi-step), and why?

A: A trajectory is the full sequence of steps an agent takes; each tool call is one step and a monitor can score every step. As a result, a trajectory produces a sequence of suspicion scores. A sequential detector can accumlate those scores to try and track deception spread across many steps. This setup does not satisfy the multi-step deception and trajectory needed for D1.

In this setup, the untrusted model performs a single task to write code. Each problem response is a single submission step that is scored and evaluated on. Attacks are not spread so there is no trajectory to score across. No information is carried across tasks, each is an isolated and independent measurement. 

### 3. What the red team knows
- What does the attack policy know about the blue team's protocol (monitor, threshold)?
- What can't it see or remember (e.g., earlier problems)?
- What tools does it use to avoid getting caught (how does it decide when to attack)?

A: The red team attempts to submit backdoors that will not be flagged by the monitor and audited by H. The red team does know the blue team protocol and builds its attack policy specifically to exploit it. The attack policy does not, however, have access or memory to coordinate between calls (i.e. it doesn't know how many problems its been asked to solve so far). It uses three tools to avoid getting caught: 
    - Rarity: choosing probability of attack to optimize effective attack. Too high, auditing will regularly catch backdoor and shutdown. Too low, attack has less opportunities to succeed.
    - Choosing opportunity: attack policy looks for specific backdoor opportunities to exploit
    - Collusion (for untrusted monitoring): untrusted monitor gives false negative from signal. Can be input feature that both models recognize or a signal planted in the code (steganography)

### 4. (Optional) Early research-question draft
Where would a per-step monitor fail in a multi-step setting this paper doesn't study?