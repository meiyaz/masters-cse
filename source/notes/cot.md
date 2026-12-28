@unit INTRODUCTION
@topic Language processors and the structure of a compiler
A **compiler** reads a program in one language (source) and writes the same program in another (target), and reports errors on the way. An **interpreter** runs the source directly, line by line.

| Point | Compiler | Interpreter |
|---|---|---|
| Output | target program | results at once |
| Speed of running | fast | slow, translates again each time |
| Error messages | after the whole program is read | at the line that fails |
| Example | C, C++ | Python (byte code), shell |

Java uses both: compiled to **byte code**, then interpreted or compiled again by a **just-in-time (JIT)** compiler.

**A language processing system.**

```dot
rankdir=LR; a[label="Source"];b[label="Preprocessor\nmacros, #include"];c[label="Compiler",fillcolor="#fff3cd"];d[label="Assembler"];e[label="Linker / loader\nadds libraries"];f[label="Running\nprogram",fillcolor="#d4edda"]; a->b->c->d->e->f;
```

**Structure.** **Analysis (front end)** breaks the source up and builds an intermediate form. **Synthesis (back end)** makes the target. The **symbol table** keeps every name with its type and place, and is used by all phases.

**Phases with the statement** `position = initial + rate * 60`

| Phase | Output |
|---|---|
| 1. Lexical analysis | tokens: id1 = id2 + id3 * 60 |
| 2. Syntax analysis | tree: = (id1, + (id2, * (id3, 60))) |
| 3. Semantic analysis | types checked, 60 becomes inttofloat(60) |
| 4. Intermediate code | t1 = inttofloat(60); t2 = id3 * t1; t3 = id2 + t2; id1 = t3 |
| 5. Code optimization | t1 = id3 * 60.0; id1 = id2 + t1 |
| 6. Code generation | LDF R2, id3; MULF R2, R2, #60.0; LDF R1, id2; ADDF R1, R1, R2; STF id1, R1 |

```dot
rankdir=TB; a[label="="];b[label="id1"];c[label="+"];d[label="id2"];e[label="*"];f[label="id3"];g[label="inttofloat"];h[label="60"]; a->b;a->c;c->d;c->e;e->f;e->g;g->h;
```

**Phases and passes.** A phase is a logical step. A pass reads the whole input once. Several phases can be in one pass.

**Compiler construction tools.** Scanner generators (Lex), parser generators (Yacc), syntax-directed translation engines, code generator generators, data-flow analysis engines, toolkits.

**Exam tip.** Draw the phases with the symbol table and carry one statement through all six.

@topic Evolution of languages, building a compiler, applications of compiler technology
**Evolution of programming languages.**

| Generation | Examples | Idea |
|---|---|---|
| First | machine language | 0 and 1 |
| Second | assembly | short names for instructions |
| Third | Fortran, Cobol, C, Java | portable, close to human thinking |
| Fourth | SQL, report tools | say what, not how |
| Fifth | Prolog | logic and constraints |

Another way to divide: **imperative** (how: C, Java) and **declarative** (what: SQL, Haskell). Also object-oriented and scripting languages.

*Effect on compilers*: each new language feature and each new machine feature needs new compiler methods. The success of a machine depends on how well compilers can use it.

**The science of building a compiler.** A real problem is described by a mathematical model, and the model is solved.

- *Finite automata and regular expressions* for tokens, *context-free grammars* for syntax, *graphs and matrices* for optimization.
- **An optimization must**: (1) be **correct**, keep the meaning; (2) make many programs better; (3) keep compile time reasonable; (4) need manageable engineering effort.
- Perfect optimization is undecidable, so "optimization" really means improvement. Correctness comes first.

**Applications of compiler technology.**

1. **Implementing high-level languages.** Optimizations remove the cost of abstraction. Object orientation needs procedure inlining and fast virtual calls. Java needs array bound checks removed.
2. **Optimizing for computer architectures.** *Parallelism*: instruction level and processor level. *Memory hierarchy*: change the order of work and the layout of data so that the cache is used well.
3. **Design of new computer architectures.** Compilers are written before the chip, and the design is judged by compiled code. RISC succeeded because compilers use simple instructions well.
4. **Program translations.** Binary translation (x86 to another processor), hardware synthesis from Verilog, database query compilers, compiled simulation.
5. **Software productivity tools.** Type checking, bounds checking, finding memory leaks (Purify), all using data-flow analysis.

**Exam tip.** Generations in a table, the four requirements of an optimization, and the five application areas.

@topic Programming language basics
**1. Static and dynamic.** A policy is **static** if the compiler can decide it, **dynamic** if it is decided while running. *Static scope* (C, Java): the use of x refers to the declaration found by reading the text. *Dynamic scope*: the most recently called procedure that declared x.

**2. Environment and state.** *Environment*: name → location. *State*: location → value. An assignment changes the state. A new declaration changes the environment.

```dot
rankdir=LR; a[label="Names\nx, y"];b[label="Locations\n1000, 1004",fillcolor="#fff3cd"];c[label="Values\n5, 9"]; a->b[label="environment"];b->c[label="state"];
```

**3. Static scope and blocks.** The declaration in the closest enclosing block is used.

```c
main() {
  int a = 1, b = 1;          /* B1 */
  { int b = 2;               /* B2 */
    { int a = 3; print(a, b); }   /* B3 prints 3 2 */
    { int b = 4; print(a, b); }   /* B4 prints 1 4 */
    print(a, b);                  /* prints 1 2 */
  }
  print(a, b);                    /* prints 1 1 */
}
```

**4. Explicit access control.** public, private and protected decide which names can be used outside a class.

**5. Dynamic scope example.** Macros in C, and method call through a parent reference: which *m()* runs is known only at run time.

**6. Parameter passing.** Take `swap(a, b)` with a = 1, b = 2.

| Method | What is passed | After swap |
|---|---|---|
| Call by value (C, Java) | a copy of the value | a = 1, b = 2, no change |
| Call by reference (C++ &) | the address | a = 2, b = 1 |
| Call by name (Algol 60) | the text itself, put in place of the parameter | old, used by macros |

In Java an object variable holds a reference, and this reference is copied. So the object can be changed inside, but the caller's variable still points to the same object.

**7. Aliasing.** Two names for one location, for example after q(a, a) with call by reference. Aliases matter to optimization: after `x = 5; *p = 6;` the compiler may use 5 for x only if p surely does not point to x.

**Exam tip.** Explain environment and state with a picture, work the block scope program, and compare the parameter methods with swap.

@topic Lexical analyzer generator (Lex)
**Lexical analysis** groups the characters into **tokens** and drops spaces and comments.

- **Token**: a class, such as id, number, relop.
- **Pattern**: the rule, a regular expression.
- **Lexeme**: the actual text, such as *count*.

**Lex (now Flex)** builds the lexical analyser from patterns.

```dot
rankdir=LR; a[label="scan.l\n(patterns)"];b[label="Lex",fillcolor="#fff3cd"];c[label="lex.yy.c"];d[label="C compiler",fillcolor="#fff3cd"];e[label="a.out"];i[label="Input\ncharacters"];t[label="Tokens",fillcolor="#d4edda"]; a->b->c->d->e;i->e;e->t;
```

**Structure of a Lex program.** Three parts separated by `%%`: declarations, rules, auxiliary functions.

```text
%{
#include <stdio.h>
%}
digit   [0-9]
letter  [A-Za-z]
%%
[ \t\n]+                      { /* skip spaces */ }
if|else|while                 { printf("KEYWORD %s\n", yytext); }
{letter}({letter}|{digit})*   { printf("ID %s\n", yytext); }
{digit}+(\.{digit}+)?         { printf("NUM %s\n", yytext); }
"<="|">="|"=="|"<"|">"        { printf("RELOP %s\n", yytext); }
.                             { printf("OTHER %s\n", yytext); }
%%
int yywrap(void) { return 1; }
int main(void) { yylex(); return 0; }
```

Input `if x1 <= 25` gives: KEYWORD if, ID x1, RELOP <=, NUM 25.

*yytext* is the lexeme, *yyleng* its length, *yylval* carries a value to the parser.

**Two rules to settle a conflict.**

1. Take the **longest** match: `<=` and not `<`; `iffy` is an id.
2. If the lengths are equal, take the rule written **first**: *if* is a keyword because that rule is above id.

**How Lex works inside.** Each pattern becomes an **NFA** (Thompson's construction). All are joined with a new start state. This is changed to a **DFA** (subset construction) and minimised. The analyser runs the DFA, remembers the last accepting state, and goes back to it when no move is possible.

**Example**: for `a`, `abb`, `a*b+` and input *aaba*, the longest match is *aab* by the third pattern.

**Exam tip.** Draw how Lex is used, write a small program with the three parts, and state the two conflict rules.

@topic Parser generator (Yacc)
A **parser** checks that the tokens follow the grammar and builds the tree. **Yacc ("yet another compiler-compiler")**, now Bison, makes a parser from a grammar. It produces an **LALR(1)** bottom-up parser.

```dot
rankdir=LR; a[label="calc.y\n(grammar)"];b[label="Yacc",fillcolor="#fff3cd"];c[label="y.tab.c"];d[label="C compiler",fillcolor="#fff3cd"];e[label="Parser",fillcolor="#d4edda"];l[label="lex.yy.c\n(yylex)"]; a->b->c->d->e;l->d;
```

**A desk calculator.**

```text
%{
#include <stdio.h>
#include <ctype.h>
int yylex(void);
void yyerror(const char *s) { puts(s); }
%}
%token NUMBER
%left '+' '-'
%left '*' '/'
%%
lines : lines expr '\n'   { printf("= %d\n", $2); }
      |                   /* empty */
      ;
expr  : expr '+' expr     { $$ = $1 + $3; }
      | expr '-' expr     { $$ = $1 - $3; }
      | expr '*' expr     { $$ = $1 * $3; }
      | expr '/' expr     { $$ = $1 / $3; }
      | '(' expr ')'      { $$ = $2; }
      | NUMBER
      ;
%%
int yylex(void) {
  int c;
  while ((c = getchar()) == ' ') ;
  if (isdigit(c)) { yylval = c - '0';
    while (isdigit(c = getchar())) yylval = yylval * 10 + c - '0';
    ungetc(c, stdin); return NUMBER; }
  return c == EOF ? 0 : c;
}
int main(void) { return yyparse(); }
```

Input `2 + 3 * 4` prints `= 14`.

**$$** is the value of the left side; **$1, $2, $3** are the values of the right side parts.

**Bottom-up steps for 2 + 3 * 4.**

| Stack | Input left | Action |
|---|---|---|
| | 2 + 3 * 4 | shift, reduce to E (2) |
| E + | 3 * 4 | shift, reduce 3 to E |
| E + E | * 4 | * is stronger than +, so **shift** |
| E + E * E | end | reduce E * E = 12 |
| E + E | end | reduce E + E = 14 |

**Conflicts.**

- *Shift-reduce*: both are possible, as in dangling else. Yacc **shifts** by default.
- *Reduce-reduce*: two rules fit. Yacc uses the **first** one written.
- *%left, %right, %nonassoc* settle conflicts in expressions. Lower lines are stronger.

**Error recovery.** A rule with the word **error**, such as `stmt : error ';'`, makes the parser skip input up to the semicolon and go on.

**Exam tip.** Show how Lex and Yacc join, write the calculator grammar with actions, and explain precedence and the two conflicts.

@topic Basic blocks and flow graphs
**Basic block.** A run of three-address instructions with **one way in (the top) and one way out (the bottom)**. If the first one runs, all of them run in order.

**Finding basic blocks.** First find the **leaders**:

1. The first instruction of the program.
2. Any instruction that is the **target** of a jump.
3. Any instruction just **after** a jump.

A block goes from one leader up to, but not including, the next leader.

**Worked example.** Set a 10 × 10 matrix to 0.

```text
1) i = 1
2) j = 1
3) t1 = 10 * i
4) t2 = t1 + j
5) t3 = 8 * t2
6) t4 = t3 - 88
7) a[t4] = 0.0
8) j = j + 1
9) if j <= 10 goto (3)
10) i = i + 1
11) if i <= 10 goto (2)
```

Leaders: 1 (first), 2 (target of 11), 3 (target of 9), 10 (after 9). Blocks: B1 = {1}, B2 = {2}, B3 = {3 to 9}, B4 = {10, 11}.

**Flow graph.** Blocks are nodes. Edge B → C if C can run right after B: by a jump, or by falling through.

```dot
rankdir=TB; e[label="ENTRY",shape=ellipse];b1[label="B1:  i = 1"];b2[label="B2:  j = 1"];b3[label="B3:  t1 = 10*i ... a[t4] = 0\nj = j + 1\nif j <= 10 goto B3"];b4[label="B4:  i = i + 1\nif i <= 10 goto B2"];x[label="EXIT",shape=ellipse]; e->b1->b2->b3->b4->x;b3->b3[label="inner loop",color="#0a7a4b"];b4->b2[label="outer loop",color="#c2560a"];
```

**Loop.** A set of nodes L with one **loop entry** (header): the only node with an edge from outside, and every node in L can reach the header by a path inside L. Here {B3} and {B2, B3, B4} are loops. Loops matter most because programs spend most of their time in them.

**Next-use and liveness in a block.** Go backwards. For x = y + z at line i: note the present information of x, y, z; then mark x *not live, no next use*; then mark y and z *live, next use i*. The code generator uses this to decide which registers can be reused.

**Exam tip.** State the three leader rules, mark the leaders on a given code, and draw the flow graph with its loops.

@topic Optimization of basic blocks
Improving one block alone is **local optimization**. It is done with a **DAG (directed acyclic graph)**.

**Building the DAG.**

1. A leaf for the starting value of each variable, written a₀.
2. For each statement x = y op z, a node *op* with children for the present y and z. If the same node already exists, use it again.
3. Label the node with x and remove x from its old node.

**Worked example.**

```text
a = b + c
b = a - d
c = b + c
d = a - d
```

- b = a - d uses the same a and d as d = a - d, so they are **one** node, labelled b, d.
- c = b + c uses the *new* b, so it is not the same as the first b + c.

```dot
rankdir=TB; b0[label="b0"];c0[label="c0"];d0[label="d0"];p[label="+   (a)"];m[label="-   (b, d)",fillcolor="#fff3cd"];q[label="+   (c)"]; p->b0;p->c0;m->p;m->d0;q->m;q->c0;
```

New code, one operation fewer:

```text
a = b + c
d = a - d
b = d          (only if b is needed later)
c = d + c
```

**What the DAG gives.**

| Optimization | How it is seen |
|---|---|
| Common subexpression | two statements share one node |
| Dead code | a root with no live label can be removed, then its children may become roots |
| Reordering | any order that keeps children before parents |

**Algebraic identities.**

- *Simplify*: x + 0 = x, x * 1 = x, x / 1 = x, x - 0 = x.
- *Reduction in strength*: x² = x * x, 2 * x = x + x, x / 2 = x * 0.5.
- *Constant folding*: 2 * 3.14 = 6.28 at compile time.
- *Commutative and associative laws*: a = b + c; e = c + d + b becomes a = b + c; e = a + d. Care: with real numbers or overflow this may change the answer.

**Arrays and pointers.** In `x = a[i]; a[j] = y; z = a[i]`, z is **not** the same as x, since i may be equal to j. An assignment to a[j] **kills** all nodes made from a. In the same way, `*p = x` kills every node that p might point to, and a procedure call kills all it may change.

**Peephole optimization** looks at a few neighbouring target instructions: remove a load just after a store of the same value, remove unreachable code, shorten a jump to a jump, use INC for add 1.

**Exam tip.** Draw the DAG for a four-line block, write the improved code, and explain why array assignments kill nodes.

@topic Principal sources of optimization
Most improvement comes from removing work that is repeated or useless, above all inside loops. All must be **semantics-preserving** (same result).

| Source | Before | After |
|---|---|---|
| Common subexpression | t6 = 4*i ... t7 = 4*i | t7 = t6 |
| Copy propagation | x = t3; a[t2] = x | a[t2] = t3 |
| Dead code elimination | x = t3, x never used | removed |
| Constant folding | n = 60 * 24 | n = 1440 |
| Code motion | while (i <= limit - 2) | t = limit - 2; while (i <= t) |
| Induction variable, strength reduction | t4 = 4 * j, j goes down by 1 | t4 = t4 - 4 |

**Running example: quicksort's inner loop.** B2 in the book:

```text
i = i + 1
t2 = 4 * i
t3 = a[t2]
if t3 < v goto B2
```

i and t2 are **induction variables**: each time i grows by 1, t2 grows by 4. Replace the multiplication:

```text
t2 = t2 + 4          (t2 = 4 * i set once before the loop)
t3 = a[t2]
if t3 < v goto B2
```

If i is used only in the test i >= j, that test can be written as t2 >= t4, and i disappears completely. This is **induction variable elimination**.

**Code motion.** An expression whose value does not change in the loop (**loop invariant**) is moved to a **preheader**, a new block just before the loop.

```dot
rankdir=LR; p[label="Preheader\nt = limit - 2",fillcolor="#d4edda"];h[label="while i <= t"];b[label="body"]; p->h->b;b->h;
```

**Global common subexpression.** b + c in block B4 can be reused from B1 only if it is **available**: computed on **every** path to B4, and b and c not changed after that. This is found by **data-flow analysis**.

| Data-flow problem | Direction | Meet | Used for |
|---|---|---|---|
| Reaching definitions | forward | union | constants, loop invariants |
| Available expressions | forward | intersection | common subexpressions |
| Live variables | backward | union | dead code, registers |

General equations, forward: OUT[B] = gen_B ∪ (IN[B] - kill_B), IN[B] = meet of OUT[P] over predecessors P.

**Partial redundancy elimination** joins common subexpression removal and code motion: compute the value on the path where it is missing, so that it is available everywhere.

**Exam tip.** Give each source with a before and after, work the 4 * i strength reduction, and add the data-flow table.
@unit INSTRUCTION-LEVEL PARALLELISM
@topic Processor architectures
**Instruction-level parallelism (ILP)** means running several instructions of one program at the same time. The hardware offers the chance, and the compiler arranges the code to use it.

**1. Instruction pipelines.** An instruction passes through stages, and a new one starts each clock.

| Clock | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| i | IF | ID | EX | MEM | WB | | |
| i+1 | | IF | ID | EX | MEM | WB | |
| i+2 | | | IF | ID | EX | MEM | WB |

With n instructions and k stages: n + k - 1 clocks instead of n × k. Here 3 + 5 - 1 = 7 instead of 15.

**Branches** break the flow: the next instruction is known only after the test. Answers: branch prediction, and the **delay slot** (an instruction after the branch that always runs).

**2. Pipelined execution.** Long operations, such as floating-point multiply, are themselves pipelined: a new one can start each clock although each takes several.

*Interlocks*: the hardware checks and waits if a result is not ready. Without them the compiler must insert no-ops.

**3. Multiple instruction issue.** Start several instructions in one clock.

| Point | VLIW | Superscalar |
|---|---|---|
| Who finds parallelism | the compiler | the hardware |
| Instruction form | one very long word with several operations | normal instructions |
| Hardware | simple | complex |
| Old programs | must be compiled again | run as they are |
| Example | Itanium, signal processors | Intel Core, ARM Cortex-A |

```dot
rankdir=LR; c[label="Compiler\npacks operations",fillcolor="#fff3cd"];w[label="{ LD | ADD | MUL }\none long word"];a[label="Load unit"];b[label="Add unit"];d[label="Multiply unit"]; c->w;w->a;w->b;w->d;
```

**In-order and out-of-order.** A simple superscalar issues in program order. An advanced one has a **dynamic scheduler** that lets later instructions go ahead if their operands are ready.

**Exam tip.** Draw the pipeline table, give n + k - 1, and compare VLIW with superscalar.

@topic Code-scheduling constraints
**Code scheduling** changes the order of instructions to use the machine better. Three kinds of constraint must be obeyed.

**1. Control-dependence constraints.** All operations of the original program must still be done.

**2. Data-dependence constraints.** The result must be the same.

| Dependence | Pattern | Example | Can renaming remove it? |
|---|---|---|---|
| True (flow) | write then read | a = 1; b = a | no |
| Anti | read then write | b = a; a = 2 | yes |
| Output | write then write | a = 1; a = 2 | yes |

**3. Resource constraints.** No more operations at a time than there are units.

**Finding dependences among memory accesses.** `*p = 1; x = *q`: may p and q point to the same place? If the compiler cannot prove they differ, it must keep the order. Three kinds of analysis help: *array dependence* (a[2i] and a[2i+1] never meet), *pointer alias analysis*, and *interprocedural analysis*.

**Registers against parallelism.** Using few registers makes the code reuse them, and this creates false (anti and output) dependences.

*Example*: (a + b) + c + (d + e).

- With 2 registers: the operations must go one after another.
- With more registers: a + b and d + e can be done together.

So **register allocation** and **scheduling** pull in opposite directions. Usual answer: schedule first with unlimited registers, allocate, then schedule again.

**Control dependence.** An instruction is control-dependent on a test if the test decides whether it runs. In `if (a > t) b = a * a;` the multiplication may be done early if it does no harm, since its result is simply not used.

**Speculative execution support.** Moving a load above a test is risky because the address may be bad.

- **Prefetch**: ask for the data early; an illegal address is ignored.
- **Poison bits**: a bad speculative load marks the register, and the error is raised only if the value is really used.
- **Predicated execution**: `CMOVZ R2, R3, R1` moves R3 to R2 only if R1 is zero, so a short branch disappears.

**Basic machine model.** M = (R, T): T is the set of operation types and R the vector of resources. Each operation has a **latency** and a **resource-reservation table** showing which unit it uses in which clock.

**Exam tip.** Three constraints, the dependence table, the register trade-off, then the three hardware supports for speculation.

@topic Basic-block scheduling
**Aim**: put the instructions of one block in an order that takes the fewest clocks. The exact problem is NP-complete, so a greedy method called **list scheduling** is used.

**Data-dependence graph G = (N, E).** Nodes are operations. An edge n1 → n2 with **delay d** means that n2 may start only d clocks or more after n1.

**List scheduling.**

1. Take the nodes in **prioritised topological order** (all predecessors first).
2. For each node n, the earliest time s = max over predecessors p of (S(p) + delay).
3. While the needed unit is busy at s, s = s + 1.
4. Place n at s and mark its unit as used.

**Priority**: usually the length of the **critical path** from n to the end (its **height**). Longest first.

**Worked example.** One memory unit and one ALU. A load (LD) takes 2 clocks, others 1. An operation can start on each unit every clock.

```text
i1: LD  R1, a
i2: LD  R2, b
i3: ADD R3, R1, R2
i4: LD  R4, c
i5: ADD R5, R3, R4
i6: ST  d, R5
```

```dot
rankdir=TB; i1[label="i1 LD a"];i2[label="i2 LD b"];i4[label="i4 LD c"];i3[label="i3 ADD"];i5[label="i5 ADD"];i6[label="i6 ST d"]; i1->i3[label="2"];i2->i3[label="2"];i3->i5[label="1"];i4->i5[label="2"];i5->i6[label="1"];
```

| Node | Height (clocks to the end) |
|---|---|
| i1, i2 | 2 + 1 + 1 = 4 |
| i4 | 2 + 1 = 3 |
| i3 | 1 + 1 = 2 |
| i5 | 1 |
| i6 | 0 |

| Clock | Memory unit | ALU |
|---|---|---|
| 0 | i1 | |
| 1 | i2 | |
| 2 | i4 | |
| 3 | | i3 |
| 4 | | i5 |
| 5 | i6 | |

i3 needs i2 (1 + 2 = 3). i5 needs i3 (3 + 1 = 4) and i4 (2 + 2 = 4). All done in **6 clocks**. In the original order i4 comes after i3, so it would start at clock 3 at the earliest if issued strictly in order, i5 at 5 and i6 at 6: 7 clocks.

**Exam tip.** Draw the dependence graph with delays, compute heights, and fill the reservation table clock by clock.

@topic Global code scheduling
Blocks are short, often 4 to 5 instructions, so little parallelism is found inside one. **Global scheduling** moves instructions from one block to another.

**Primitive motions.** Suppose an instruction moves from block *src* to block *dst*.

- **B dominates B'**: every path from entry to B' passes through B.
- **B postdominates B'**: every path from B' to exit passes through B.
- **Control equivalent**: dst dominates src and src postdominates dst. If one runs, so does the other, so motion between them is always safe.

**Upward code motion** (src to an earlier dst).

| Case | Problem | Remedy |
|---|---|---|
| src does not postdominate dst | the instruction runs when it was not needed: **speculative** | allowed only if it cannot cause an error or overwrite a live value |
| dst does not dominate src | some path reaches src without passing dst | put a copy on that path: **compensation code** |

**Downward code motion** (src to a later dst) has the mirror problems: the instruction may run too often, or be missed on another path, again needing copies or predicates.

```dot
rankdir=TB; b1[label="B1: if a == 0"];b2[label="B2: c = b"];b3[label="B3: e = d + d",fillcolor="#fff3cd"]; b1->b2[label="no"];b1->b3[label="yes"];b2->b3;
```

Here B1 and B3 are **control equivalent**: whatever path is taken, both run. So `e = d + d` can be moved up from B3 to B1 freely. `c = b` in B2 can move to B1 only as speculation, and only if the old c is not needed in B3.

**Before and after for a 2-issue machine.**

| Clock | Local scheduling | Global scheduling |
|---|---|---|
| 1 | LD a | LD a, LD d (from B3) |
| 2 | wait | LD b (from B2, speculative) |
| 3 | test a | test a, ADD e |
| ... | B2: LD b, wait, ST c | B2: ST c |
| ... | B3: LD d, wait, ADD, ST e | B3: ST e |

**Region-based scheduling.** A **region** is a part of the flow graph with one entry. Handle regions from inner loops outward. For each instruction try the control-equivalent blocks first, then speculation over **one** branch, choosing the longest critical path.

**Loop unrolling** gives bigger blocks before scheduling: four copies of the body in one, with one test instead of four.

**Exam tip.** Define dominate, postdominate and control equivalent, give the upward motion table, and show one safe and one speculative motion.

@topic Advanced code motion techniques
**1. Adding new basic blocks on edges.** If block src has several successors and an instruction must be on only one of the paths, make a new block on that edge to hold it. An edge from a block with many successors to a block with many predecessors is a **critical edge**, and splitting it gives a place for compensation code.

**2. Code duplication.** Copy a join block for each path, so each copy can be scheduled with its own path.

**3. Trace scheduling (Fisher).** Used first for VLIW machines.

1. **Trace selection**: use profiles to choose the most likely path through the blocks.
2. **Trace compaction**: schedule the whole path as if it were one basic block.
3. **Bookkeeping**: add compensation code at the *splits* (side exits) and *joins* (side entries), so that the other paths stay correct.
4. Repeat for the next most likely path.

```dot
rankdir=TB; a[label="B1",fillcolor="#d4edda"];b[label="B2 (90%)",fillcolor="#d4edda"];c[label="B3 (10%)"];d[label="B4",fillcolor="#d4edda"]; a->b[penwidth=3];a->c;b->d[penwidth=3];c->d;
```

The green path B1, B2, B4 is the trace.

**4. Superblock.** A trace with **no side entries**, made by copying the tail (**tail duplication**). There is no bookkeeping for joins, and it is simpler.

**5. Hyperblock.** Both sides of a branch are put in one block using **predicates**: `if (p) x = 1 else x = 2` becomes `(p) x = 1; (!p) x = 2`. Good when both sides are short and the branch is hard to predict.

| Technique | Main idea | Cost |
|---|---|---|
| Trace scheduling | likely path as one block | compensation code |
| Superblock | no side entry | code size grows |
| Hyperblock | predicates in place of branches | work of both sides is done |
| Unrolling | many iterations as one | code size, registers |

**How much to duplicate?** Copies fill the instruction cache. So do it only on hot paths found by profiling.

**Exam tip.** Write the three steps of trace scheduling with a figure, and separate superblock from hyperblock.

@topic Interaction with dynamic schedulers
A **dynamic scheduler** (Tomasulo, scoreboard) in the hardware changes the order while the program runs. Then what is left for the compiler?

**What each side does best.**

| Point | Compiler (static) | Hardware (dynamic) |
|---|---|---|
| View | whole program, loops | a window of about 100 to 500 instructions |
| Knows cache misses, branch results | no, guesses | yes |
| Cost | compile time | chip area and power |
| False dependences | rename by using more registers | register renaming |
| Memory addresses | unknown aliases | known at run time |

**So the compiler should:**

1. **Bring the right instructions into the window.** Hardware cannot move an instruction from far away. If a long cache miss is likely, the compiler puts independent work close behind the load.
2. **Order by critical path**, because hardware usually picks the oldest ready instruction.
3. **Place prefetches** early enough. *Example*: a miss costs 100 clocks and one iteration takes 10, so prefetch a[i + 10] in iteration i.
4. **Not schedule too tightly** for exact latencies. The hardware will adjust small gaps.
5. **Keep the code small**, since the instruction cache and decoder feed the window.

**Prefetching example.**

```c
for (i = 0; i < n; i++) {
    prefetch(&a[i + 10]);
    s = s + a[i];
}
```

With 64-byte lines and 8-byte numbers, one prefetch in every 8 iterations is enough, so the loop is also unrolled 8 times.

**Machines without dynamic scheduling** (VLIW, many embedded and signal processors) depend fully on the compiler. There, exact latencies and full packing matter most.

**Exam tip.** Compare the two schedulers in a table, then list the compiler's tasks with the prefetch distance example.

@topic Software pipelining
In a loop, one iteration need not finish before the next begins. **Software pipelining** starts a new iteration every few clocks, so that operations of different iterations run together. It uses the units well without the code growth of unrolling.

**Terms.**

- **Initiation interval (II, or T)**: clocks between the starts of two iterations.
- **Kernel**: the part that repeats, with length T.
- **Prolog** fills the pipeline; **epilog** empties it.

**Example.** D[i] = A[i] * B[i] + c. Machine: each clock it can start two loads, one multiply, one add and one store. Load takes 1 clock, multiply 2 and add 2, and all units are pipelined.

One iteration: LD, LD (clock 1), MUL (2), ADD (4), ST (6). Alone: 6 clocks each.

| Clock | Iter 1 | Iter 2 | Iter 3 | Iter 4 | Iter 5 | Iter 6 |
|---|---|---|---|---|---|---|
| 1 | LD LD | | | | | |
| 2 | MUL | LD LD | | | | |
| 3 | | MUL | LD LD | | | |
| 4 | ADD | | MUL | LD LD | | |
| 5 | | ADD | | MUL | LD LD | |
| 6 | **ST** | | **ADD** | | **MUL** | **LD LD** |

From clock 6 every row looks the same: ST, ADD, MUL, LD LD of four different iterations. This row is the **kernel** with T = 1. So one result per clock instead of one in six.

For n iterations: n - 1 + 6 = n + 5 clocks. For n = 100: 105 instead of 600.

**Lower bound of T.** T ≥ max of

1. **Resource bound**: for each unit, (uses in one iteration) / (units available), rounded up.
2. **Recurrence bound**: for each dependence cycle, (total delay) / (total iteration distance), rounded up.

*Example*: s = s + a[i] with add delay 2. The cycle has delay 2 and distance 1, so T ≥ 2, whatever the number of adders.

**Do-all loops** have no dependence between iterations, so only resources limit T. **Do-across loops** have cycles.

**Modulo scheduling (algorithm).**

1. Start with T = the lower bound.
2. Place each operation at the earliest time; its unit is checked in a **modulo reservation table** at time mod T.
3. If some operation cannot be placed, T = T + 1 and try again.

**Modulo variable expansion.** If a value lives longer than T clocks, the next iteration would overwrite its register. So unroll the kernel a little and use different registers (q copies, where q = ⌈lifetime / T⌉).

**Exam tip.** Draw the overlapping table and mark prolog, kernel and epilog, give both lower bounds with an example, and write the modulo scheduling steps.
@unit OPTIMIZING FOR PARALLELISM AND LOCALITY: THEORY
@topic Basic concepts of parallelism and locality
**Aim.** Take a normal (sequential) program that works on arrays in loops, and let the compiler make it (1) run on many processors and (2) use the cache well.

**Multiprocessors.** **SMP**: all share one memory. **NUMA**: nearer memory is faster. **Message passing**: separate memories. In all of them, communication and synchronization cost far more than arithmetic.

**Kinds of parallelism.**

- *Task level*: different functions run together.
- *Loop level*: different iterations of a loop run together. The most useful for numeric programs, because the work grows with the data.
- **Data parallel** (do-all): no iteration depends on another.

```c
for (i = 0; i < n; i++) {        // do-all: each i can go to any processor
    Z[i] = X[i] - Y[i];
    Z[i] = Z[i] * Z[i];
}
```

For M processors, processor p runs i from ⌈n/M⌉ × p to min(⌈n/M⌉ × (p + 1), n) - 1. This is **SPMD**: single program, multiple data.

**Measuring success.**

- **Coverage**: the share f of the work that runs in parallel. **Amdahl's law**: speed-up = 1 / ((1 - f) + f/p). With f = 0.9 and p = 10: 1 / (0.1 + 0.09) = 5.26. With endless processors: at most 10.
- **Granularity**: work done between two synchronizations. It should be **coarse**, so prefer to make the *outer* loop parallel.

**Data locality.**

- **Temporal**: the same data is used again soon.
- **Spatial**: data next to it is used soon. A cache line brings several neighbours together.

*Example of locality.* Do both statements for one i together (as above) and Z[i] is still in the cache. With two separate loops, Z may have left the cache by the time of the second loop.

*Example of spatial locality (C keeps rows together).*

| Loop order | Access | Misses for an n × n array, line of c elements |
|---|---|---|
| for i, for j: X[i][j] | along the row | n² / c |
| for j, for i: X[i][j] | down the column | n² |

**Affine transform theory.** If loop bounds and array indexes are **affine** (linear + constant) in the loop variables, all iterations, data and processors can be treated as points in spaces joined by matrices. Three spaces: **iteration space**, **data space**, **processor space**.

**Exam tip.** Define do-all, coverage, granularity and the two localities, and work Amdahl's law and the row-column misses.

@topic Matrix multiply: an in-depth example
**The basic program**, Z = X × Y, all n × n.

```c
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++) {
        Z[i][j] = 0.0;
        for (k = 0; k < n; k++)
            Z[i][j] = Z[i][j] + X[i][k] * Y[k][j];
    }
```

It does n³ multiply-adds. For n = 1000: 10⁹.

**How the cache sees it.** Row-major storage, c elements in a cache line, and a cache that holds many lines but not a whole matrix.

- X[i][k]: moves along a row. n/c misses per row, and the same row is used for all j: n²/c in total.
- Z[i][j]: n²/c.
- Y[k][j]: moves **down a column**, so each access is on a new line. When the next j comes, the old lines are gone: up to **n³** misses.

For n = 1000 and c = 8: Y alone gives 10⁹ misses, X and Z only 125 000 each.

**Improvement 1: change the loop order to i, k, j.** Then Y[k][j] moves along a row and its misses fall to n³/c.

**Improvement 2: blocking (tiling).** Cut the matrices into B × B blocks and multiply block by block, so that the blocks in use stay in the cache.

```c
for (ii = 0; ii < n; ii += B)
  for (jj = 0; jj < n; jj += B)
    for (kk = 0; kk < n; kk += B)
      for (i = ii; i < min(ii + B, n); i++)
        for (j = jj; j < min(jj + B, n); j++)
          for (k = kk; k < min(kk + B, n); k++)
            Z[i][j] += X[i][k] * Y[k][j];
```

```dot
rankdir=LR; z[label="Z block\nB × B",fillcolor="#d4edda"];x[label="X block\nB × B",fillcolor="#fff3cd"];y[label="Y block\nB × B",fillcolor="#fff3cd"]; x->z;y->z;
```

**Counting.** Choose B so that three blocks fit in the cache: 3B² ≤ cache size in elements. One block multiplication touches 3 blocks = 3B²/c lines, and there are (n/B)³ of them. Total misses = (n/B)³ × 3B²/c = **3n³ / (B c)**.

For n = 1000, B = 50, c = 8: 3 × 10⁹ / 400 = 7.5 × 10⁶, against 10⁹ before: over 130 times fewer.

**Parallel version.** Each Z[i][j] can be computed alone, so the outer i loop is do-all. With p processors each takes n/p rows.

**Point to remember.** The number of additions and multiplications never changed. Only the **order** changed.

**Exam tip.** Write the simple program, count the misses of Y, then the blocked program and the formula 3n³/(Bc) with numbers.

@topic Iteration spaces
The **iteration space** of a loop nest is the set of all values its loop variables take. Each iteration is a point (i, j, ...), and they run in **lexicographic order**.

**Example.**

```c
for (i = 0; i <= 5; i++)
    for (j = i; j <= 7; j++)
        Z[j][i] = 0;
```

```plot
P=[(i,j) for i in range(6) for j in range(i,8)]
ax.scatter([p[1] for p in P],[p[0] for p in P],s=28,color='#2b6cb0');ax.plot([0,7],[0,0],color='#c2560a',lw=1);ax.plot([7,7],[0,5],color='#c2560a',lw=1);ax.plot([0,5],[0,5],color='#c2560a',lw=1);ax.plot([5,7],[5,5],color='#c2560a',lw=1)
ax.set_xlabel('j');ax.set_ylabel('i');ax.set_xlim(-.5,8);ax.set_ylim(5.6,-.6)
```

Number of points: 8 + 7 + 6 + 5 + 4 + 3 = 33.

**As a matrix.** The space is a **convex polyhedron** written {**i** in Zᵈ | B **i** + **b** ≥ 0}. The conditions are i ≥ 0, -i + 5 ≥ 0, -i + j ≥ 0, -j + 7 ≥ 0:

| B: i | B: j | b |
|---|---|---|
| 1 | 0 | 0 |
| -1 | 0 | 5 |
| -1 | 1 | 0 |
| 0 | -1 | 7 |

**Symbolic constants** such as n are added in the same way.

**Execution order** is one choice among many. (0,0), (0,1), ..., (0,7), (1,1), ... If there are no dependences, any order gives the same result, and different orders have different locality and parallelism.

**Changing the axes.** Suppose we want j outside and i inside. We need the limits of j that do not mention i, and then the limits of i for each j. The tool is **Fourier-Motzkin elimination**.

*To remove variable x*: write each condition as a lower bound L ≤ c₁x or an upper bound c₂x ≤ U. For every pair, make a new condition c₂L ≤ c₁U. Drop x.

*Here, remove i*: lower bound 0 ≤ i; upper bounds i ≤ 5 and i ≤ j. Pairs: 0 ≤ 5 (always true) and 0 ≤ j. With j ≤ 7: so **0 ≤ j ≤ 7** outside and **0 ≤ i ≤ min(5, j)** inside.

```c
for (j = 0; j <= 7; j++)
    for (i = 0; i <= min(5, j); i++)
        Z[j][i] = 0;
```

Now Z[j][i] moves along a row: better spatial locality, with the same 33 points.

**Exam tip.** Draw the space, write the inequalities as a matrix, and swap the loops with Fourier-Motzkin.

@topic Affine array indexes
An array access is **affine** if

1. the loop bounds are linear expressions of outer loop variables and constants, and
2. each index is also a linear expression of them.

Affine: Z[i], Z[i + j + 1], Z[0], Z[2 * i + 1][3 * j - 10]. **Not** affine: Z[i * j], Z[n * j] when n changes in the loop, Z[Y[i]] (used in sparse matrices).

**Matrix form.** An access is ℱ = (F, f, B, b): iteration **i** touches element **F i + f**, where B **i** + **b** ≥ 0 gives the limits.

| Access in loop (i, j) | F | f |
|---|---|---|
| X[i - 1] | [1 0] | -1 |
| Y[i][j] | [1 0; 0 1] | (0, 0) |
| Y[j][j + 1] | [0 1; 0 1] | (0, 1) |
| Y[1][2] | [0 0; 0 0] | (1, 2) |
| Z[1][i][2 * i + j] | [0 0; 1 0; 2 1] | (1, 0, 0) |

*Example.* For Z[1][i][2i + j] and iteration (3, 4): F **i** + f = (0, 3, 10) + (1, 0, 0) = Z[1][3][10].

**What the matrix tells.**

- **Rank of F** = number of independent directions in which the elements spread. If the rank is less than the loop depth, several iterations touch the **same** element, so there is reuse.
- The number of elements touched is about n^rank, while the number of accesses is n^depth.

*Example.* Y[j][j+1] in a 2-deep loop: rows (0 1) and (0 1) are equal, so the rank is 1. Only about n elements are used by n² iterations, each n times.

**Why affine is the limit.** For linear indexes the questions "do these two accesses meet?" and "which processor needs what?" can be solved exactly by integer linear methods. For Z[Y[i]] the values are known only at run time. There the compiler can use an **inspector-executor**: first look at the indexes, then plan the loop.

**Linear storage.** With M columns, A[i][j] is at base + (i × M + j) × size. If written by hand as A[i * M + j] it looks non-affine when M is a variable, so compilers try to recover the two-dimensional form (**delinearization**).

**Exam tip.** Define affine, give F and f for three accesses, and use the rank to say how much reuse there is.

@topic Data reuse
**Reuse** is a property of the program: the same data, or the same cache line, is used again. **Locality** is reuse that really hits in the cache. The compiler first finds reuse and then orders the loops to turn it into locality.

**Four kinds.**

| Reuse | Meaning |
|---|---|
| Self-temporal | one access touches the same element in different iterations |
| Self-spatial | one access touches the same line in different iterations |
| Group-temporal | two different accesses touch the same element |
| Group-spatial | two different accesses touch the same line |

**Example.**

```c
for (i = 0; i <= n; i++)
    for (j = 0; j <= n; j++)
        Z[j] = (Z[j] + Z[j + 1] + Z[j + 2]) / 3;
```

- *Self-temporal*: Z[j] is used again for each i.
- *Self-spatial*: Z[0], Z[1], Z[2], ... share a line.
- *Group-temporal*: Z[j + 2] in iteration j is Z[j + 1] in the next and Z[j] in the one after.
- *Group-spatial*: Z[j] and Z[j + 1] are neighbours.

4(n+1)² accesses, but only n + 3 different elements, in about n/c lines.

**Self-temporal reuse with matrices.** Iterations **i** and **i'** touch the same element if F(**i** - **i'**) = 0. So the reuse directions are the **null space** of F.

*Example*: X[i] in a loop (i, j): F = [1 0]. F · (0, 1) = 0. So the reuse direction is (0, 1): the same X[i] for all j. Null space dimension = depth - rank = 2 - 1 = 1. The number of different elements is n instead of n².

**Self-spatial reuse.** In C the last index moves inside a line. So drop the **last row** of F and take the null space of the rest. *Example*: Y[i][j]: F without its last row is [1 0], null space (0, 1). So the j loop should be the **innermost**. For Y[j][i] the direction is (1, 0): i should be innermost.

**Group reuse.** Two accesses with the **same F** but different constants, F **i** + f1 = F **i'** + f2. *Example*: Z[i][j] and Z[i - 1][j]: the difference is (1, 0), so what one uses is used again one i later.

```dot
rankdir=LR; a[label="Find reuse\n(null spaces)"];b[label="Put the loop with the\nmost reuse innermost",fillcolor="#fff3cd"];c[label="Block when two loops\ncarry reuse"];d[label="Locality",fillcolor="#d4edda"]; a->b->d;a->c->d;
```

**Choosing the inner loop.** For matrix multiply, with loops i, j, k and accesses Z[i][j], X[i][k], Y[k][j]:

| Innermost | Z | X | Y | Misses per iteration |
|---|---|---|---|---|
| k | temporal (0) | spatial (1/c) | none (1) | 1 + 1/c |
| j | spatial (1/c) | temporal (0) | spatial (1/c) | **2/c** |
| i | none (1) | none (1) | temporal (0) | 2 |

So j is the best innermost loop.

**Exam tip.** Name the four kinds on one loop, find a null space for self-temporal reuse, and use the table for the best inner loop.

@topic Array data dependence analysis
Two accesses are **data dependent** if they can touch the same element, at least one is a write, and there is a path from one to the other. If not dependent, the iterations can be run in any order or in parallel.

**The question.** Accesses Z[F **i** + f] and Z[F' **i'** + f']. Are there **integers i, i'** inside the loop limits with F **i** + f = F' **i'** + f'? This is **integer linear programming**, NP-complete in general, but the real cases are small and easy tests settle most of them.

**Test 1: GCD test.** The equation a₁x₁ + a₂x₂ + ... = c has an integer solution **if and only if** gcd(a₁, a₂, ...) divides c.

*Example.*

```c
for (i = 1; i < 10; i++) {
    Z[2 * i] = ...;
    ... = Z[2 * j + 1];
}
```

2i = 2j + 1, so 2i - 2j = 1. gcd(2, 2) = 2 does not divide 1. **No dependence**: even and odd places never meet.

*But*: Z[i] and Z[i + 100] in a loop to 10: i - i' = 100, gcd = 1 divides 100, so the test says "maybe". The limits must also be used, and they show there is no solution. So passing the GCD test does not prove dependence.

**Test 2: independent variables test.** If each condition has only one variable, find the range of each. If some range is empty, no dependence.

**Test 3: acyclic test.** Remove variables that are bounded only from one side by setting them to their bound.

**Test 4: loop residue test.** Conditions of the form i - j ≤ c are drawn as a weighted graph. A **negative cycle** means no solution.

**Test 5: Fourier-Motzkin elimination with branch and bound**, the general and costliest method.

**Worked example with limits.** Z[i] written and Z[i - 1] read, for i from 1 to 9. i = i' - 1, so i' = i + 1. With i = 1, i' = 2: inside the limits. **Dependent**: true dependence with **distance 1**.

**Direction and distance vectors.** Distance = later iteration minus earlier iteration.

| Statement in loop (i, j) | Distance | Meaning |
|---|---|---|
| A[i][j] = A[i - 1][j] | (1, 0) | carried by i; the j loop is parallel |
| A[i][j] = A[i][j - 1] | (0, 1) | carried by j; the i loop is parallel |
| A[i][j] = A[i - 1][j + 1] | (1, -1) | the loops may **not** be interchanged |

A loop change is legal only if every distance vector stays **lexicographically positive** (its first non-zero number is positive). Interchange turns (1, -1) into (-1, 1), which is negative, so it is not allowed.

**Exam tip.** State the integer problem, do the GCD test on a "no" and a "maybe" example, and use distance vectors to judge parallel loops and interchange.
@unit OPTIMIZING FOR PARALLELISM AND LOCALITY: APPLICATION
@topic Finding synchronization-free parallelism
**Aim.** Divide the iterations among processors so that **no two processors ever need to talk**. Then the program scales perfectly.

**Example.**

```c
for (i = 1; i <= 100; i++)
    for (j = 1; j <= 100; j++) {
        X[i][j] = X[i][j] + Y[i - 1][j];   /* s1 */
        Y[i][j] = Y[i][j] + X[i][j - 1];   /* s2 */
    }
```

- s1 at (i, j) uses Y[i-1][j], which s2 wrote at (i - 1, j).
- s2 at (i, j) uses X[i][j-1], which s1 wrote at (i, j - 1).

So the chain is s1(i, j) → s2(i, j + 1) → s1(i + 1, j + 1) → ... It goes along **diagonals**. Each diagonal can go to its own processor.

**Affine space partition.** For each statement s find a rule p = C **i** + c giving the processor. Here:

- s1: p = i - j - 1
- s2: p = i - j

*Check*: s1(i, j) → s2(i, j + 1): i - j - 1 = i - (j + 1). Same. s2(i, j) → s1(i + 1, j): i - j = (i + 1) - j - 1. Same. So all dependent work stays on one processor.

```dot
rankdir=LR; a[label="s1(1,1)"];b[label="s2(1,2)"];c[label="s1(2,2)"];d[label="s2(2,3)"];e[label="s1(3,3)"]; a->b->c->d->e;
```

**Space-partition constraint.** For every pair of dependent accesses, F₁ **i**₁ + f₁ = F₂ **i**₂ + f₂ must imply C₁ **i**₁ + c₁ = C₂ **i**₂ + c₂.

**Algorithm.**

1. Write the constraint for each pair of dependent accesses.
2. Remove the iteration variables, leaving equations in the unknown C and c.
3. The **rank** of the solutions is the number of dimensions of parallelism. Rank 0: everything on one processor, no synchronization-free parallelism.
4. Choose a solution and generate code.

**Code generation.** First a simple form: *for each p, for each iteration: if (p == rule) do it*. Then tighten the limits with Fourier-Motzkin and remove the tests.

**Primitive affine transforms.** Every partition can be made from these seven:

| Transform | What it does |
|---|---|
| Fusion | join two loops |
| Fission | split a loop |
| Re-indexing | shift a statement: i → i + 1 |
| Scaling | i → 2i |
| Reversal | i → -i |
| Permutation | swap loops |
| Skewing | j → j + i |

**Exam tip.** Show the diagonal chains in the example, prove the two partition rules, and list the seven transforms.

@topic Synchronization between parallel loops
Many programs have no completely synchronization-free form, but need only a **fixed number** of synchronizations.

**Example.**

```c
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++) A[i][j] = B[i][j] + 1;      /* any order */
for (j = 0; j < n; j++)
    for (i = 1; i < n; i++) A[i][j] = A[i - 1][j] * 2;  /* chain down a column */
for (i = 0; i < n; i++)
    for (j = 1; j < n; j++) A[i][j] = A[i][j] + A[i][j - 1];  /* chain along a row */
```

Loop 2 is parallel over j (columns). Loop 3 is parallel over i (rows). Together they have no common partition. But with **one barrier** between them, each is fully parallel.

A **barrier** is a point where every processor waits until all have arrived.

```dot
rankdir=TB; a[label="Loops 1 and 2: each processor takes some columns"];b[label="BARRIER",fillcolor="#fff3cd"];c[label="Loop 3: each processor takes some rows"]; a->b->c;
```

**Program-dependence graph (PDG).** Nodes are statements. Edge s1 → s2 if some instance of s2 depends on an instance of s1 that comes before.

**Strongly connected components (SCC).** Statements in one SCC depend on each other in a cycle and must stay in the same loop. Different SCCs can be separated.

**Algorithm: parallelism with O(1) synchronizations.**

1. Build the PDG and find its SCCs.
2. Put them in topological order. Each SCC gets its own loop (**fission**).
3. For each, look for synchronization-free parallelism by the earlier method.
4. Put a barrier between two that need different partitions.

**Fission or fusion?** Fission gives more parallelism. Fusion gives better locality and fewer barriers. So after finding the parallelism, join neighbours that have the **same** partition.

**Cost.** A barrier costs about as much as several thousand arithmetic operations, so a constant number outside the loops is fine, but a barrier inside the inner loop is not.

**Exam tip.** Use the two loops with opposite directions, show why one barrier is enough, and write the SCC algorithm.

@topic Pipelining as a form of loop parallelism
In **pipelining**, the work of one item passes through processors in turn, like an assembly line. Each processor starts a little after the one before.

**Example.**

```c
for (i = 1; i <= m; i++)
    for (j = 1; j <= n; j++)
        X[i] = X[i] + Y[i][j];
```

This is do-all over i, so easy. But look at **successive over-relaxation (SOR)**:

```c
for (i = 1; i < m; i++)
    for (j = 1; j < n; j++)
        X[j] = (X[j - 1] + X[j] + X[j + 1]) / 3;
```

It has dependence vectors (0, 1), (1, 0) and (1, -1). Neither loop is do-all. Still, there is parallelism.

**Wavefront.** After **skewing** (j' = j + i), the dependences become (0, 1), (1, 1) and (1, 0), all non-negative. All points on the line i + j' = constant can run together.

```plot
for i in range(5):
    for j in range(5):
        w=i+j;ax.scatter(j,i,s=190,color=plt.cm.Blues(.25+.08*w));ax.text(j,i,str(w+1),ha='center',va='center',fontsize=9,color='black' if w<4 else 'white')
ax.set_xlabel("j'");ax.set_ylabel('i');ax.set_ylim(4.6,-.6);ax.set_xticks(range(5));ax.set_yticks(range(5));ax.set_title('number = time step; same number runs together',fontsize=9.5)
```

**Pipelined version.** Processor p does row i = p and waits for its neighbour before each step:

```text
processor p:
   for j = 1 to n
       if p > 1  wait(p-1)        -- X[j+1] of the row above is ready
       compute point (p, j)
       if p < m  signal(p+1)
```

**Pipelining compared with wavefront using barriers.**

| Point | Wavefront + barrier | Pipelining |
|---|---|---|
| Synchronization | all processors after each step | only with the neighbour |
| Waiting | everyone waits for the slowest | relaxed |
| Data of one row | moves among processors | stays with one processor |

**When is pipelining possible? Fully permutable loops.** A loop nest is fully permutable if every dependence vector has **no negative component**. A nest of k such loops gives **k - 1 degrees** of pipelined parallelism, and the loops can be put in any order and also **blocked**.

**Blocking the pipeline.** Synchronizing at each point is too fine. Do B points between signals: messages fall by B, and the start is delayed by a factor B. A medium B is best.

*Example*: 4 processors, each row of 100 points, block 10. Processor p starts after (p - 1) × 10 steps. Finish: 100 + 3 × 10 = 130 steps instead of 400. Speed-up 3.1.

**Exam tip.** Show the dependence vectors before and after skewing, the wavefront, and why neighbour signals beat barriers.

@topic Locality optimizations
**Aim**: bring the uses of the same data closer in time, on one processor or on many.

**1. Temporal locality of computed data.** If a statement makes a value and another uses it, put them near. Sometimes the array can then become a small temporary: **array contraction**.

*Before*

```c
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++) T[i][j] = A[i][j] + B[i][j];
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++) C[i][j] = T[i][j] * D[i][j];
```

*After fusion and contraction*: T needs one number instead of n².

```c
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++) { t = A[i][j] + B[i][j];  C[i][j] = t * D[i][j]; }
```

**2. Partition interleaving.** If several independent partitions run on one processor, how should they be mixed?

- **Interleaving outer loops (blocking or stripmining).** Take a block of partitions together, so what one brings to the cache is used by the others.
- **Interleaving inner loops.** Run the same step of several partitions together to use whole cache lines.

*Example.* `for j, for i: X[i] = X[i] + A[i][j]`: with i innermost, A moves down a column. Interchange gives A along a row.

**3. Loop interchange**: put the loop with the most reuse innermost.

**4. Blocking (tiling)**: used when more than one loop carries reuse, as in matrix multiply.

```c
for (jj = 0; jj < n; jj += B)
  for (i = 0; i < n; i++)
    for (j = jj; j < min(jj + B, n); j++)
      y[i] = y[i] + A[i][j] * x[j];
```

Here a block of x with B elements stays in the cache for all i.

**5. Data layout changes.** Array of structures to structure of arrays, padding to avoid two arrays falling on the same cache set, and copying a block to continuous memory.

**On a multiprocessor**: also give each processor **continuous** pieces, so that two processors do not write in the same cache line (**false sharing**).

| Goal | Transform |
|---|---|
| Use a value soon after making it | fusion, contraction |
| Move along the cache line | interchange |
| Reuse across an outer loop | blocking |
| No false sharing | continuous blocks, padding |

**Exam tip.** Give a before and after for contraction and for blocking, and say which reuse each one captures.

@topic Other uses of affine transforms
The same method (iteration, data and processor spaces joined by matrices) solves other problems too.

**1. Distributed-memory machines.** There is no shared memory, so the compiler must decide where the **data** also lives.

- **Data decomposition**: which processor owns which part of an array. *Block*: neighbouring rows together. *Cyclic*: row i to processor i mod p, good for balance in triangular work. *Block-cyclic*: a mix.
- **Owner-computes rule**: the processor that owns the left side does the work.
- **Messages**: from the partition of work and data the compiler finds exactly who needs what, and sends whole blocks at a time.

```dot
rankdir=TB; subgraph cluster_a{label="Block";color="#9bb8d3";a[label="rows 0-3: P0\nrows 4-7: P1"]} subgraph cluster_b{label="Cyclic";color="#9bb8d3";b[label="rows 0,2,4,6: P0\nrows 1,3,5,7: P1"]} subgraph cluster_c{label="Block-cyclic (2)";color="#9bb8d3";c[label="rows 0,1,4,5: P0\nrows 2,3,6,7: P1"]}
```

**2. Multi-instruction-issue processors.** For VLIW and superscalar, the innermost loop should be do-all, so that software pipelining is limited only by units. Affine transforms can move the parallel loop inside.

**3. Vector and SIMD instructions.** One instruction works on 4, 8 or 16 numbers. *Needs*: an innermost parallel loop, data in continuous places, and aligned addresses. **Stripmining** cuts the loop to the vector length:

```c
for (i = 0; i < n; i += 8)
    Z[i : i+7] = X[i : i+7] + Y[i : i+7];   /* one vector operation */
```

**4. Prefetching.** The analysis tells which accesses will miss. *Example*: for spatial reuse with c elements in a line, only every c-th access misses, so prefetch once in c iterations, d iterations ahead, where d = ⌈miss time / time of one iteration⌉. With a miss of 100 clocks and 12 clocks per iteration, d = 9.

**5. Accelerators such as GPUs.** Outer parallel loops go to groups, inner ones to threads, and blocks are sized for the fast local memory.

| Machine | Wants parallelism at | Wants data |
|---|---|---|
| Multiprocessor | outermost loop | in blocks per processor |
| Distributed memory | outermost loop | owned and sent in bulk |
| Vector, SIMD | innermost loop | continuous |
| VLIW | innermost loop | in registers |

**Exam tip.** Explain distributed memory with owner-computes and the three decompositions, then SIMD and prefetching with numbers.
@unit INTERPROCEDURAL ANALYSIS
@topic Basic concepts of interprocedural analysis
Analysis inside one procedure (**intraprocedural**) must assume the worst at each call: the called procedure may change every global variable and anything reached by pointers. **Interprocedural analysis** looks across the calls and gets better facts.

**Example.** After `x = 3; f(); y = x + 1;` with x global, the compiler can write y = 4 only if it knows that f does not change x.

**Call graph.** One node for each procedure and one for each **call site**. An edge goes from the call site to each procedure it may call.

```c
int f(int i) { return i + 1; }            int g(int i) { return i + 2; }
int (*pf)(int);
main() { pf = &f;  t1 = (*pf)(1);         /* c1 */
         if (t1 > 5) pf = &g;
         t2 = (*pf)(2); }                  /* c2 */
```

```dot
rankdir=LR; m[label="main"];c1[label="c1",shape=ellipse,fillcolor="#fff3cd"];c2[label="c2",shape=ellipse,fillcolor="#fff3cd"];f[label="f"];g[label="g"]; m->c1;m->c2;c1->f;c2->f;c2->g;
```

*Direct calls* are easy. *Calls through pointers and virtual methods* need pointer or class analysis to know the targets.

**Context sensitivity.** What a procedure does depends on who calls it.

```c
a = add(2, 3);    /* site c1 */
b = add(10, 20);  /* site c2 */
int add(int x, int y) { return x + y; }
```

- **Context-insensitive**: all calls are mixed. x is 2 or 10, so "not a constant". Results a and b are unknown.
- **Context-sensitive**: each call is looked at separately. x = 2, y = 3 gives a = 5, and x = 10, y = 20 gives b = 30.

**Call string.** The context is the list of call sites on the stack, such as (c1, c4). With recursion this may be endless, so only the last k are kept: **k-limiting**.

**Two ways to be context-sensitive.**

| | Cloning-based | Summary-based |
|---|---|---|
| Idea | make a copy of the procedure for every context | describe each procedure by a short summary (transfer function) and use it at each call |
| Cost | number of contexts can be exponential | summary must be small |
| Good for | small programs, BDD methods | many data-flow problems |

**Exam tip.** Draw the call graph, show context-insensitive and context-sensitive on the add example, and compare cloning with summaries.

@topic Need for interprocedural analysis
**1. Virtual method invocation.** In Java and C++, `x.m()` may call one of many methods. If analysis finds that x can only be of class B, then the call becomes a direct call and can be **inlined** (its body is put in place). Methods are often tiny, so this matters much. In Java, classes can be loaded later, so the compiler adds a quick check of the type.

**2. Pointer alias analysis.** To know whether `*p` and `*q` can be the same place, one must know what callers and callees did to them. Needed for reaching definitions, constant propagation, and reordering of memory instructions.

**3. Parallelization.** Coarse parallelism means loops whose bodies contain calls. The compiler must know which arrays the called procedures read and write.

**4. Detection of software errors and vulnerabilities.** Many bugs spread over several procedures:

- a lock is taken in one and never released in another
- memory is freed in one and used in another
- a null pointer is returned and used without a test

**5. SQL injection.** Text from a web form reaches a query in another procedure.

```java
void doGet(req)  { String name = req.getParameter("user");  find(name); }
void find(String s) { stmt.executeQuery("SELECT * FROM u WHERE n = '" + s + "'"); }
```

**Taint analysis**: mark user input as *tainted*, follow it through calls and assignments, and warn if it reaches a query without being cleaned.

```dot
rankdir=LR; a[label="Source\ngetParameter()",fillcolor="#f8d7da"];b[label="find(name)"];c[label="string joining"];d[label="Sink\nexecuteQuery()",fillcolor="#f8d7da"]; a->b->c->d;
```

**6. Buffer overflow.** A string of unknown length is copied into a fixed array. The length must be followed from its source, across calls, to the copy.

| Use | What must be known |
|---|---|
| Inlining virtual calls | possible classes of an object |
| Alias analysis | what each pointer can point to |
| Parallel loops | memory read and written by a call |
| Security | does user input reach a dangerous call? |

**Exam tip.** Give five needs with one line of code or an example each, and draw the taint path.

@topic A logical representation of data flow (Datalog)
Instead of writing a special program for every analysis, we can state it as **logic rules** in **Datalog** and let one general solver find the answer.

**Datalog.** *Atoms* such as in(B, D). *Rules*: H :- B1 & B2 & ... & Bn, meaning H is true if all of B1 to Bn are true. *Facts* are rules with no body.

- **EDB** predicates: facts taken from the program text.
- **IDB** predicates: worked out by rules.

**Example: reaching definitions.** A definition D = (B, N, X) means: statement N of block B defines variable X.

*EDB*

- def(B, N, X): the N-th statement of block B may define X.
- succ(B, N, C): block C follows B, and B has N statements.

*IDB*: rd(B, N, C, M, X): the definition of X at statement M of block C reaches the point just after statement N of block B.

```text
1)  rd(B, N, B, N, X) :- def(B, N, X)
2)  rd(B, N, C, M, X) :- rd(B, N-1, C, M, X) & def(B, N, Y) & X != Y
3)  rd(B, 0, C, M, X) :- rd(D, N, C, M, X) & succ(D, N, B)
```

Rule 1: a definition reaches the point after itself. Rule 2: it passes a statement that defines another variable. Rule 3: it passes from the end of a block to the start of the next.

**Small run.** Block B1: 1) x = 5, 2) y = 7. B1 is followed by B2: 1) x = 9.

| Rule | New fact |
|---|---|
| 1 | rd(B1,1,B1,1,x), rd(B1,2,B1,2,y), rd(B2,1,B2,1,x) |
| 2 | rd(B1,2,B1,1,x) since y ≠ x |
| 3 | rd(B2,0,B1,1,x), rd(B2,0,B1,2,y) |
| 2 | rd(B2,1,B1,2,y) since x ≠ y |

x = 5 does not reach the end of B2, because x is defined again there. Correct.

**Running Datalog programs.** Apply all rules again and again until nothing new appears (**naive**). **Semi-naive**: at least one body atom must be a new fact of the last round, so old work is not repeated.

**Negation.** "A path with no kill" needs NOT. It is safe if the program is **stratified**: a predicate is complete before its negation is used.

**Why it is useful.** The rules are short (three lines against pages of code), easy to change, and correct if the logic is correct. The solver can be improved separately, for example with BDDs.

**Exam tip.** Write the three rules for reaching definitions, explain each, and run them on two small blocks.

@topic A simple pointer-analysis algorithm
**Question**: what can each pointer variable point to? The answer is a **may** analysis: it may list too much, never too little.

**Why it is hard.** C allows pointer arithmetic, pointers to pointers and function pointers. We take a simple form, as in Java: variables point to heap objects, and objects have fields.

**A simple model.** Heap objects are named by the **statement that creates them**. It is **flow-insensitive**: the order of the statements is ignored, only which statements exist matters.

**Four kinds of statement.**

| Statement | Name |
|---|---|
| h: v = new T() | object creation |
| v = w | copy |
| v.f = w | field store |
| v = w.f | field load |

**Relations.** pts(V, H): variable V can point to object H. hpts(H, F, G): field F of object H can point to G.

```text
1)  pts(V, H)     :- "H: V = new"
2)  pts(V, H)     :- "V = W" & pts(W, H)
3)  hpts(H, F, G) :- "V.F = W" & pts(W, G) & pts(V, H)
4)  pts(V, H)     :- "V = W.F" & pts(W, G) & hpts(G, F, H)
```

**Worked example.**

```text
h: a = new T();
i: b = new T();
j: c = new T();
   a = b;
   b = c;
   c = a;
```

Rule 1: pts(a,h), pts(b,i), pts(c,j).
Rule 2 until nothing changes: a = b gives a → i. b = c gives b → j. c = a gives c → h, i. Then a = b gives a → j, and b = c gives b → h.

Result: **a, b and c can each point to h, i, j.** In the real program a can never point to j after these six lines. The loss comes from ignoring the order.

**With fields.** `h: p = new; i: q = new; p.f = q; r = p.f;` Rule 3: hpts(h, f, i). Rule 4: pts(r, i).

```dot
rankdir=LR; p[label="p",shape=ellipse];q[label="q",shape=ellipse];r[label="r",shape=ellipse];h[label="object h",fillcolor="#fff3cd"];i[label="object i",fillcolor="#fff3cd"]; p->h;q->i;h->i[label="f"];r->i[style=dashed];
```

**Using type information.** In Java, a variable of type T can point only to objects of T or its subclasses. Add the condition assignable(T, S) to each rule. This removes many false pairs.

**Accuracy choices.**

| Choice | Less exact, faster | More exact, slower |
|---|---|---|
| Order of statements | flow-insensitive | flow-sensitive |
| Calling place | context-insensitive | context-sensitive |
| Objects | one per type | one per creation site |

**Exam tip.** Write the four Datalog rules beside the four statements and work the a, b, c example to the end.

@topic Context-insensitive interprocedural pointer analysis
Now we add **calls**. All calls of a method are mixed together: a method has one single result for all its callers.

**What happens at a call** `x = y.m(z)`.

1. Find the method m from the class of the object that y points to.
2. The object becomes **this** inside m.
3. z is copied to the formal parameter.
4. The return value is copied to x.

**Methods as facts.**

- actual(S, I, V): V is the I-th actual parameter at call site S.
- formal(M, I, V): V is the I-th formal parameter of method M.
- cha(T, N, M): in class T, name N means method M (**class hierarchy analysis**).
- invokes(S, M): call site S may call M.

**Rules.**

```text
1)  invokes(S, M) :- "S: V.N(...)" & pts(V, H) & hType(H, T) & cha(T, N, M)
2)  pts(V, H)     :- invokes(S, M) & formal(M, I, V) & actual(S, I, W) & pts(W, H)
```

Together with the four rules of the simple analysis.

**Call graph on the fly.** To know the call graph we need pts. To know pts we need the call graph. So both are found **together**: start with little, and let each new pts fact add new calls, and each new call add new pts facts, until nothing changes.

```dot
rankdir=LR; a[label="pts facts"];b[label="call graph\n(invokes)",fillcolor="#fff3cd"]; a->b[label="new types,\nnew targets"];b->a[label="new parameter\ncopies"];
```

**Example.**

```java
class t      { t n() { return new r(); } }   // g
class s extends t { t n() { return new s(); } }   // h
class r extends s { t n() { return new r(); } }   // i
main() { t a = new t();   // j
         a = a.n(); }
```

1. pts(a, j), type t. So a.n() can call t.n: invokes(c, t.n).
2. t.n returns g (type r): pts(a, g).
3. Now a can also be type r: invokes(c, r.n). It returns i (type r): pts(a, i).
4. Type r again, nothing new. Stop.

Result: a → {j, g, i}, and the call may go to **t.n and r.n, but never s.n**. With only the declared type t, all three would have been possible.

**Dynamic loading and reflection.** Java can load classes by name at run time. The analysis then uses the known strings, the casts that follow, or watches some runs.

**Loss of accuracy.** `id(x) { return x; }  a = id(p);  b = id(q);`. Mixed calls say that both a and b may point to what p **and** q point to. Context sensitivity repairs this.

**Exam tip.** Give the two rules, explain why the call graph and points-to facts grow together, and work the class example.

@topic Context-sensitive pointer analysis
Now each call is treated separately, so the facts of one call do not leak into another.

**Method: cloning.** Make a copy of each method for every **context** (call string), then do the context-insensitive analysis on the larger program.

```dot
rankdir=TB; subgraph cluster_a{label="Before";color="#9bb8d3";m[label="main"];p[label="p"];q[label="q"];r[label="r"];m->p[label="s1"];m->p[label="s2"];p->q[label="s3"];p->q[label="s4"];q->r[label="s5"]} subgraph cluster_b{label="After cloning";color="#8fbf9f";m2[label="main "];p1[label="p1"];p2[label="p2"];q1[label="q1..q4: 4 copies"];r1[label="r1..r4: 4 copies"];m2->p1;m2->p2;p1->q1;p2->q1;q1->r1}
```

p has 2 contexts, q has 2 × 2 = 4, r has 4. A chain of n methods, each calling the next twice, has **2ⁿ** contexts. A real Java program can have 10¹⁴.

**Recursion.** Endless call strings are cut: all methods in one cycle of the call graph (a strongly connected component) are treated as one, without separate contexts inside.

**Adding context to the rules.** Each variable gets a context C. CSinvokes(S, C, M, D): call site S in context C calls the D copy of M.

```text
1)  pts(V, C, H)  :- "H: V = new" & CSinvokes(H, C, _, _)
2)  pts(V, C, H)  :- "V = W" & pts(W, C, H)
3)  hpts(H, F, G) :- "V.F = W" & pts(W, C, G) & pts(V, C, H)
4)  pts(V, C, H)  :- "V = W.F" & pts(W, C, G) & hpts(G, F, H)
5)  pts(V, D, H)  :- CSinvokes(S, C, M, D) & formal(M, I, V) & actual(S, I, W) & pts(W, C, H)
```

*(In rule 1, the context C is any context of the method that has the statement.)*

**The id example again.** `id(x) { return x; }  a = id(p);  b = id(q);  p → h, q → i`.

| | Context-insensitive | Context-sensitive |
|---|---|---|
| x | h, i | context c1: h; context c2: i |
| a | h, i | **h** |
| b | h, i | **i** |

**Steps.** (1) Do the context-insensitive analysis to get a call graph. (2) Number the contexts. (3) Run the rules above.

**Object sensitivity.** Another idea for contexts in object-oriented programs: use the **object on which the method is called** instead of the call site. Good for libraries such as Java collections.

**How can 10¹⁴ contexts be stored?** Many contexts have the same facts. **Binary decision diagrams (BDDs)** store such regular sets in a very small space.

**Exam tip.** Show cloning with the count of contexts, write the rules with C added, and compare the two analyses on the id example.

@topic Datalog implementation by binary decision diagrams
A **binary decision diagram (BDD)** is a compact graph for a Boolean function. A relation is written as a Boolean function, so huge relations can be stored and joined quickly.

**What it looks like.** Each inner node tests one variable. The left (low, dashed) edge is for 0 and the right (high, solid) edge for 1. The leaves are 0 and 1. In an **ordered** BDD (OBDD), the variables come in the same order on every path.

**Example**: f = x · y (x and y).

```dot
rankdir=TB; x[label="x",shape=circle];y[label="y",shape=circle];z[label="0",shape=box,fillcolor="#f8d7da"];o[label="1",shape=box,fillcolor="#d4edda"]; x->z[style=dashed,label="0"];x->y[label="1"];y->z[style=dashed,label="0"];y->o[label="1"];
```

**Two reductions make it small (ROBDD).**

1. **Short-circuit**: a node whose two edges go to the same place is removed.
2. **Merge**: two equal nodes become one.

For a fixed order of variables, the reduced form is **unique**. So two functions are equal exactly when their diagrams are the same.

**A relation as a BDD.** Number the elements in binary. Relation r(A, B) over {0, 1, 2, 3} uses bits a1 a2 for A and b1 b2 for B. The function is 1 for exactly the pairs in r. *Example*: r = {(0,0), (0,1), (0,2), (0,3)} is the function a1' a2', because B does not matter: only 2 test nodes instead of 4 rows. This is why regular sets are small.

**Operations of relational algebra on BDDs.**

| Datalog step | Relational operation | BDD operation |
|---|---|---|
| start | constant | build a path |
| several rules for one head | union | OR |
| common variables in the body | natural join | AND |
| variables only in the body | projection | existential quantification: f(x=0) OR f(x=1) |
| renaming | rename | change variable names |

*Example rule*: pts(V, H) :- copy(V, W) & pts(W, H). Join on W by AND, remove W by "exists W", then OR the result to pts.

**Relational product**: AND followed by exists is done together in one step, since it is used so often.

**The apply algorithm (union).** Go down both diagrams together from the roots. If both test the same variable, combine low with low and high with high. If not, move only in the one whose variable comes first. At the leaves use OR. Remember pairs already done, so the time is at most the product of the two sizes.

**Order matters.** f = x1·x2 + x3·x4 + x5·x6 has 6 nodes with the order x1, x2, x3, x4, x5, x6, but 14 with x1, x3, x5, x2, x4, x6. Finding the best order is NP-hard, so rules of thumb are used, such as keeping related bits near each other.

**Use**: the tool **bddbddb** takes Datalog rules and makes a BDD program, and has done context-sensitive pointer analysis with more than 10¹⁴ contexts.

**Exam tip.** Draw a small BDD, state the two reductions, show a relation in bits, and give the table from Datalog to BDD operations.
