# ngspice guide

Use this file to write, run and debug ngspice netlists: syntax, sources, analyses, `.meas`, control blocks and batch output, convergence, switching circuits, subcircuits and libraries, vendor models written for PSpice or LTspice, the KiCad 10 hand-over, and how ngspice differs from LTspice. Every behaviour marked "(tested)" was checked with ngspice 42 in this skill's work, October 2026. Elsewhere: tolerance and worst-case method in `circuit-simulation/references/tolerance-and-worst-case.md`; the hand calculations a simulation is checked against in `electronics-fundamentals/references/passives-and-rlc.md`, `electronics-fundamentals/references/analog-and-opamps.md`, `electronics-fundamentals/references/power-and-batteries.md` and `electronics-fundamentals/references/semiconductors.md`; the KiCad project generator in `kicad-generator/SKILL.md`; bench verification in `electronics-fundamentals/references/measurement-and-debug.md`.

## Quick rules

- The first line of a netlist is the title and is never parsed as a circuit line. Start real content on line 2.
- `M` and `m` both mean milli. Mega is `meg`. `1M` on a resistor is 1 mΩ.
- Plain ngspice reads `4k7` as 4 kΩ and gives no warning (tested). Write `4.7k`, or enable LTspice compatibility, which accepts RKM codes.
- Ground is node `0`. `gnd` (any case) is accepted and converted to `0`, which is why KiCad's `GND` net works.
- In AC analysis node voltages are complex. In `.meas ac`, `v(out)` gives the real part; use `vdb()`, `vm()` or `vp()` (radians) (tested).
- In plain `ngspice -b`, a netlist whose `.meas` lines use only `vdb()`/`vm()`/`vp()` saves no data and the analysis is not run. Add `.save all` or `.save v(out)`, or run through a control block (tested).
- A batch control block must end with `quit`. Without it, `ngspice -b` runs the netlist's analyses a second time after the block (tested).
- `.meas` does not work when a rawfile is written with `-r` in batch mode. Use a control block with `wrdata` or `write`.
- `.step` does not exist in ngspice 42 ("unimplemented dot command", tested). Loop with `alterparam` / `alter` in a control block, or use `scripts/what_if.py`.
- The `DERIV` measure failed in every form tried in ngspice 42 (tested). Take slopes from two `find` measures and `param=`.
- A B source or `par()` expression can read the current of a voltage source, not of an inductor or resistor (tested). Add a 0 V source as an ammeter.
- `.options interp` thins the stored output to the `tstep` grid, and `.meas` then works on the thinned data (tested: a 1.46 mJ energy integral came out 3.5 % low). Keep it off when measuring peaks or energies.
- An operating point can be accepted that is not a solution (tested with a stiff behavioural clamp). Print the operating point of every new circuit (`spice_run.py --op`) and check it by hand before trusting AC or transient results.
- Relative `.include` paths are found relative to the netlist's folder (tested). `scripts/spice_run.py` rewrites them to absolute paths because it runs a copy elsewhere.
- Set compatibility modes (`ngbehavior`) in `.spiceinit` or `spinit`, before the netlist is read: `set ngbehavior=ltpsa` for vendor models written for PSpice or LTspice.
- LTspice extras that ngspice 42 rejects: `.step`, `Rser=` on capacitors (even in LTspice mode), and `if()` in B sources unless PSpice mode is on (tested).
- KiCad 10: `kicad-cli sch export netlist --format spice` writes a runnable netlist. A `.kicad_pro` must sit next to the schematic or relative model paths fail (tested).

## 1. Netlist essentials

A netlist is plain text. Line 1 is the title. Then come element lines, dot commands, an optional control block, and `.end`.

```spice
RC low-pass example
* line 1 above is the title; this line is a full-line comment
.param RV=10k CV=10n                     $ inline comment after $ (or ;)
V1 in 0 DC 0 AC 1
R1 in out {RV}
C1 out 0 {CV}
+ IC=0                                   $ '+' continues the previous line
.ac dec 50 10 1Meg
.save all
.meas ac fc when vdb(out)=-3.0103
.end
```

### 1.1 Element letters

| Letter | Element | Example |
|---|---|---|
| R, C, L | resistor, capacitor, inductor | `R1 a b 10k tc1=100u`, `C1 a 0 1u IC=0`, `L1 a b 22u` |
| K | coupling between inductors | `K1 L1 L2 0.99` |
| V, I | independent sources | `V1 a 0 DC 5 AC 1`, `I1 0 a DC 1m` |
| E, G, F, H | linear controlled sources (VCVS, VCCS, CCCS, CCVS) | `E1 out 0 in 0 10`, `F1 a b V1 2` |
| B | behavioural voltage or current source | `B1 out 0 V=min(V(a), 3.3)` |
| D, Q, M, J | diode, BJT, MOSFET (VDMOS for power parts), JFET | `M1 d g s NMOS_GEN_30V` |
| S, W | voltage- and current-controlled switch | `S1 a b ctl 0 SWMOD` |
| X | subcircuit instance | `XU1 inp inn vcc vee out OPAMP_1P GBW=10Meg` |
| A | XSPICE code model (digital, behavioural blocks) | `A1 ...` |

### 1.2 Values and units

| Suffix | Factor | Suffix | Factor |
|---|---|---|---|
| T | 10¹² | m (or M) | 10⁻³ |
| G | 10⁹ | u | 10⁻⁶ |
| meg | 10⁶ | n | 10⁻⁹ |
| k | 10³ | p | 10⁻¹² |
| mil | 25.4 × 10⁻⁶ | f | 10⁻¹⁵ |

Letters after a value are ignored: `10kOhm` is 10 kΩ and `22uF` is 22 µF. That same rule produces the RKM trap: `4k7` stops at `4k`. The test in `scripts/tests/test_spice_run.py::test_rkm_value_trap_and_compat` shows a divider of two "4k7" resistors drawing 125 µA from 1 V (two 4 kΩ) without compatibility mode and 106 µA (two 4.7 kΩ) with it.

### 1.3 Parameters and expressions

- `.param NAME=value` defines a global parameter; use it as `{NAME}` or `'NAME*2'` in element values. The last definition of a name wins (tested).
- `.func f(x) {expr}` defines a function.
- Statistical functions for Monte Carlo inside the netlist: `agauss(nom, avar, sigma)`, `gauss(nom, rvar, sigma)`, `aunif(nom, avar)`, `unif(nom, rvar)`, `limit(nom, avar)`. A `.param` gets one random value at start-up; the same function written in an element line draws a new value per element. `what_if.py` draws the values in Python instead, so runs can be repeated with a seed.
- Parameters may share names with elements: `.param R1=10k` and `R1 a b {R1}` work together (tested). `spice_run.py --param R1=12k` uses this to change an element that has a plain value.

## 2. Sources

### 2.1 Independent sources

```spice
V1 in 0 DC 0 AC 1                          $ DC value for .op/.tran, AC magnitude for .ac
V2 clk 0 PULSE(0 3.3 1u 10n 10n 0.49u 1u)  $ V1 V2 TD TR TF PW PER [NP]
V3 sig 0 SIN(1.65 1 1k 0 0 0)              $ VO VA FREQ TD THETA PHASE
V4 ramp 0 PWL(0 0 300u 12)                 $ time-value pairs, held at the last value
V5 seq 0 PWL(0 0 1m 1 2m 0) r=0            $ r=0 repeats the whole sequence
V6 del 0 PWL(0 0 1m 1) td=5m               $ td delays the whole sequence
ILOAD out 0 PULSE(10m 200m 100u 1u 1u 200u 1)  $ current sources take the same forms
```

- PULSE `NP` (number of pulses) omitted or 0 means unlimited.
- PWL `r=` and `td=` work for voltage sources only in ngspice 42.
- Give rise and fall times explicitly. A zero edge forces the simulator to its minimum step and is a common cause of "timestep too small".
- Use exactly one source with an `AC` value in an AC analysis; several AC sources superpose and are hard to interpret.

### 2.2 Behavioural sources

```spice
B1 out 0 V = V(in) < 0 ? 0 : (V(in) > 3.3 ? 3.3 : V(in))   $ clamp with the ternary operator
B2 0 n I = 1m*tanh(V(a,b)/0.1)                            $ current pushed into node n
B3 p 0 V = V(a)*I(VSENSE)                                 $ I() of a voltage source only
```

- Functions: trigonometric and inverse, `sinh`, `cosh`, `exp`, `ln`, `log`, `log10`, `abs`, `sqrt`, `u` (step), `u2`, `uramp`, `floor`, `ceil`, `min`, `max`, `pow`, `pwr`, `**`, `^`, and `a ? b : c` (put a space before `?`). `tanh` is not in the manual's list but works, including its derivative (tested).
- The manual says `exp` is limited to an argument of 14 and grows linearly beyond. Guard soft-limit functions with a ternary instead of relying on that.
- Current direction: `B 0 n I=+1m` pushes 1 mA into node `n` (tested), the same as an `I` source.
- `if(c, a, b)` is a PSpice/LTspice function. ngspice 42 rejects it ("no such function 'if'") unless PSpice mode (`psa` or `ltpsa`) adds it (tested).
- Smooth every corner you can. `min()`, `max()`, ternaries and `u()` have discontinuous slopes that stall Newton iterations; a smooth minimum is `(a + b - sqrt((a-b)^2 + e^2))/2` with `e` a few millivolts.

## 3. Analyses

| Line | What it does | Notes |
|---|---|---|
| `.op` | DC operating point, capacitors open, inductors shorted | Results print in batch mode; `.meas` does not apply |
| `.dc VIN 0 15 0.25` | DC sweep of a source; also `.dc TEMP -40 125 5` or a resistor | Two nested sweeps: `.dc VDS 0 10 0.5 VGS 0 5 1` |
| `.ac dec 50 10 1Meg` | small-signal AC around the operating point; `dec`, `oct` or `lin` | needs a source with `AC 1`; nonlinear parts are linearized |
| `.tran 10n 2m 0 10n` | transient: `tstep tstop [tstart [tmax]] [uic]` | `tmax` caps the internal step; default is the smaller of tstep and (tstop − tstart)/50 |
| `.noise v(out) VIN dec 20 10 100k` | noise referred to the output and to the input source | vectors `onoise_spectrum`, `inoise_spectrum` (V/√Hz), totals `onoise_total`, `inoise_total` in the second plot; `set sqrnoise` gives V²/Hz; needs the default Sparse solver, not KLU |
| `.tf v(out) VIN` | DC small-signal gain, input and output resistance | quick check of a bias network |

- A `.dc` sweep of one point (`.dc V1 1 1 1`) leaves `.meas ... at=1` "out of interval" (tested). Sweep a small range and measure inside it.
- `.tran` `tstep` is the output spacing and a hint, not a limit. Set `tmax` when edges must be resolved.
- `uic` skips the DC operating point and starts from `.ic` values or `IC=` on elements (zero where none is given). Without `uic`, `.ic` values are forced during the operating point and released at t = 0, which gives a consistent start and is preferred.
- `.ac` results are relative to the `AC` magnitude, so `AC 1` gives the transfer function directly.

## 4. Measurements with .meas

`.meas` runs after the analysis of its type (`dc`, `ac`, `tran`; `sp` only inside a control block). The result is printed as `name = value`; `spice_run.py` collects it.

| Purpose | Example |
|---|---|
| Value at a point | `.meas tran v1m find v(out) at=1m` |
| Point where a signal crosses a value | `.meas ac fc when vdb(out)=-3.0103` |
| Value of one signal when another crosses | `.meas tran vo find v(out) when v(in)=1.65 rise=2` |
| Time between two events | `.meas tran tr trig v(out) val=0.33 rise=1 targ v(out) val=2.97 rise=1` |
| Extremes, averages | `.meas tran vmax max v(d1) from=3m to=5m` (also `min`, `pp`, `avg`, `rms`, `min_at`, `max_at`) |
| Integral | `.meas tran q integ i(VS1) from=3.1m to=3.6m` |
| Slope (instead of DERIV, see below) | `.meas tran va find v(b) at=0.4m`, `.meas tran vb find v(b) at=0.6m`, `.meas tran s param='(vb-va)/0.2m'` |
| Expression of signals | `.meas tran p find par('v(d)*i(VS)') at=1m` |
| Expression of parameters and earlier measures | `.meas tran ok param='tr < 1u ? 1 : 0'` |

Points that cost time:

- `VAL=`, `AT=`, `FROM=` and `TO=` accept numbers and parameters written as `{expr}` or `'expr'`, evaluated when the netlist is read. A previous measure result is not available there: `when v(a)='g0/2'` stopped ngspice with "Undefined parameter [g0]" (tested). Compute the threshold from parameters, e.g. `.param G0DB={20*log10(1+RF/RG)}` and `when vdb(out)={G0DB-3.0103}`.
- `param='...'` can use earlier measure results; `par('...')` can use vectors.
- The documented `DERIV` measure failed in every form tried in ngspice 42 (`deriv ... at=`, `derivative ... at=`, `deriv ... when`), in DC and transient (tested). Take a slope from two `find` measures and `param=`, or in a control block `let d = deriv(v(b))` and `meas tran s find d at=0.5m` (both tested).
- In AC analysis `v(out)` in `.meas` is the real part: at the RC corner `find v(out)` gave 0.500, not the magnitude 0.707 (tested). Use `vm()`, `vdb()`, `vp()`.
- `vp()` is in radians unless a control block sets `set units=degrees`.
- A measure that cannot be evaluated prints `Error: measure name ... out of interval` and `.meas ... failed!`; a `param=` measure that depends on it prints `name = failed`. `spice_run.py` lists these under `failed_measures` and sets status `warn`.
- In plain batch mode with no control block, the warning `can't parse 'vd': ignored` comes from the automatic save list for `vdb()`; it is harmless if something else saves the vector (section 5).
- Measures interpolate between stored points. At 10 points per decade the RC corner was within 0.004 % (tested); in transients the step size limits peak and edge accuracy.

## 5. Control blocks and batch mode

### 5.1 Three ways to run

| Command | What happens | Use |
|---|---|---|
| `ngspice -b net.cir` | runs the analyses, prints `.meas`, `.print`, `.op` output | quick checks; needs `.save` lines for `vdb()`-only measures |
| `ngspice -b -r out.raw net.cir` | writes a rawfile, keeps no data in memory | very large runs; `.meas` is disabled |
| `ngspice -b net.cir` with a `.control` block | runs the block's commands; `.meas` lines still run after each `run` | scripted output, loops, `wrdata` |

A batch-friendly control block:

```spice
.control
set wr_singlescale        $ one scale column instead of one per vector
set wr_vecnames           $ header line with vector names
option numdgt=10          $ significant digits in wrdata output
run                       $ runs every analysis in the netlist
wrdata out.data vdb(out) vp(out) i(V1)
quit                      $ without it, -b runs the analyses again (tested)
.endc
```

- `wrdata` writes a plain table. A complex vector gives two columns (real, imaginary) with the same header name (tested); `spice_run.py` renames them `name.re` and `name.im`.
- `write file.raw v(out)` writes a Spice3 rawfile, binary by default; `set filetype=ascii` makes it text. Both write the current plot (the last analysis run).
- All vectors in one `wrdata` must come from the same plot.
- KiCad-style names with `/` work in `wrdata v(/out)` and in `vdb("/out")` (tested).
- `print v(out)`, `let gdb = vdb(out)`, `meas ac ...` (without the dot) and `display` are available interactively and in blocks. `param=` and `par()` do not work in the control-block `meas`; use `let`.

### 5.2 Loops instead of .step

```spice
.control
foreach rv 1k 2k 3k
  alterparam RV = $rv     $ change a .param
  reset                   $ re-evaluate the netlist with the new value
  run                     $ .meas lines print for each run (tested)
end
quit
.endc
```

`alter R1 4.7k` changes an element value and `altermod` a model parameter without `reset`. For tolerance work, `scripts/what_if.py` does the same from outside, in parallel, and collects the results into JSON and CSV.

### 5.3 Configuration files

ngspice reads `spinit` (installation) and then `.spiceinit` from the current folder, or from the home folder if there is none in the current folder. `ngspice -n` skips `.spiceinit`. Compatibility modes, `set num_threads`, `option klu` and debug flags (`set ngdebug` writes `debug-out*.txt` with the expanded netlist) belong there. `spice_run.py --compat MODE` writes a `.spiceinit` into its temporary run folder.

## 6. Convergence help

ngspice finds the DC operating point by Newton iteration, then gmin stepping, then source stepping, then optionally a transient-based operating point (`optran`). Most failures come from the circuit, not the solver: a floating node, an ideal switch, a zero-time edge, a model with a discontinuity.

| Symptom | First things to try |
|---|---|
| `singular matrix`, `no DC path to ground` | a node with only capacitors or a current source; add a large resistor (1 GΩ) to ground, or `.options rshunt=1e12` (XSPICE build) |
| inductor across a voltage source fails in AC | small series resistance (`.options rseries=1e-4` or a 1 mΩ resistor); `.options noopac` for linear circuits |
| `gmin stepping failed`, `source stepping failed` | `.nodeset v(node)=value` on bistable or high-gain nodes; check model polarity and pin order; `.options itl1=500` |
| operating point found but wrong (rail-stuck amplifier) | print it (`spice_run.py --op`); fix stiff behavioural elements; `.nodeset`; never trust an AC result built on it |
| `Timestep too small` | remove zero rise times, add series resistance to ideal L/C loops and switches, set `tmax`, `.options method=gear`, raise `itl4` |
| trapezoidal ringing (a sawtooth that alternates every step on an inductor current or capacitor voltage) | `.options method=gear` or `xmu=0.495`; it is numerical, not real |
| very slow transient | `tmax` too small for the whole run; consider an averaged model; `.options klu` for large transistor circuits |

Options worth knowing (defaults from the ngspice 42 manual):

| Option | Default | Effect |
|---|---|---|
| `reltol` | 0.001 | relative tolerance; 1e-4 for precision, 0.01 to push through a hard circuit (check the result) |
| `abstol` | 1 pA | absolute current tolerance |
| `vntol` | 1 µV | absolute voltage tolerance |
| `gmin` | 1e-12 S | minimum conductance across junctions |
| `itl1` / `itl2` | 100 / 50 | DC and DC-sweep iteration limits |
| `itl4` | 10 | iterations per transient time point |
| `method` | trapezoidal | `gear` damps numerical ringing; `maxord` 2–6 for gear |
| `trtol` | 7 | truncation error factor |
| `xmu` | 0.5 | trapezoidal damping; 0.495 suppresses trap ringing |
| `rshunt` | none | resistor from every node to ground (XSPICE) |
| `temp` / `tnom` | 27 °C | circuit and model reference temperature |

Initial conditions: `.nodeset` only helps the solver and does not change the final answer (except in multi-stable circuits). `.ic v(x)=...` forces the node during the operating point (without `uic`) or defines the start state (with `uic`). Use `uic` for oscillators and for circuits whose real start is not a DC state, and give every capacitor and inductor that matters a value.

The false operating point seen in this work: the first draft of `models/opamp_ideal.lib` clamped its integrator node with a 1 S behavioural conductance. A follower at 1 V converged to 4.98 V, the positive rail, with no warning; the transient then started there and slewed down. Lowering the clamp conductance to 0.1 S fixed it. Treat a surprising operating point as a convergence fault, not as a circuit insight, until the hand calculation agrees.

## 7. Switching circuits

- Resolve the edges you care about: `tmax` at or below one tenth of the shortest edge or ringing period you want to see. The buck example uses 10 ns at 500 kHz (2 µs period) and runs 2 ms in about 1.2 s.
- Use finite edges on drive sources (10–20 ns) and finite `RON` / `ROFF` on switches. The `S` switch is `S1 a b ctl+ ctl- SWMOD` with `.model SWMOD SW(VT=0.5 VH=0 RON=50m ROFF=1Meg)`; hysteresis (`VH`) creates two states and can make step control harder.
- Put series resistance on every inductor and capacitor (DCR, ESR). They are physical and they damp numerical problems.
- A Schottky with `TT=0` has no recovery charge; a silicon diode with `TT` creates recovery current spikes that need small steps.
- `.options interp` interpolates the stored output onto the `tstep` grid without changing the simulation. It shrinks files (the flyback example dropped from 25 055 to 501 rows) but `.meas` then reads the coarse grid: avalanche energy came out 1.40 mJ instead of 1.46 mJ and the decay time 2.6 % short (tested). Use it for long plots, not for measurement.
- `linearize` in a control block does the same as post-processing.
- Start-up: open-loop power stages with high-Q LC filters overshoot. Ramp the input (PWL) or the duty cycle, or start from `.ic` values with `uic`.
- Settle before measuring. Measure averages and ripple over whole switching periods near the end (`avg v(out) from=1.8m to=2m`) after several LC time constants.
- For loop design, start-up and load steps use an averaged model: the switch node replaced by its cycle average, `D·Vin − (1 − D)·VF`, as in `examples/buck_averaged_or_switching_tran.cir`. It agreed with the switching model within 5 mV there.

## 8. Subcircuits, .include and .lib

```spice
.subckt OPAMP_1P inp inn vcc vee out params: GBW=1Meg AOL=1e5
.param C1V={1m/(2*3.14159265359*GBW)}   $ .param inside a subcircuit is copied per instance
...
.ends OPAMP_1P

XU1 a b vcc 0 out OPAMP_1P GBW=10Meg     $ parameters by name after the subcircuit name
.include ../models/opamp_ideal.lib       $ relative to this netlist's folder (tested)
.lib /path/vendor.lib NMOS_SECTION       $ ngspice: file name AND section name
```

- Node names inside a subcircuit are local; `0` is global. `.global` makes other nodes global.
- Parameters pass through nested subcircuits under the same name (`X1 a b inner RV={RV}`) (tested).
- Pin order is positional. Many vendor op-amp models use `+in −in V+ V− out` (common practice), but check the `.subckt` line of every model; a swapped pair gives positive feedback and a rail-stuck output.
- `.lib file section` selects a `.lib section ... .endl` block. A PSpice-style `.lib file` with one argument needs `.include file` or PSpice compatibility mode, which treats every `.lib` as `.include` (and then cannot read HSPICE-style libraries with sections).
- If an included path is not found, ngspice also searches the folders in the `sourcepath` variable.

## 9. Vendor models: PSpice and LTspice syntax

Semiconductor vendors publish SPICE models mostly for PSpice and LTspice. ngspice translates much of both dialects when told to:

| `set ngbehavior=` | Effect (ngspice 42 manual, section 16.14) |
|---|---|
| `ps` | translate PSpice syntax in files read by `.include`; keep the main netlist as Spice3 |
| `psa` | translate the whole netlist from PSpice |
| `lt` / `lta` | the same for LTspice syntax, including RKM codes and the LTspice simple diode (`Ron`, `Roff`, `Vfwd` ...) as an XSPICE code model |
| `ltps` / `ltpsa` | both translations; `ltpsa` is the usual choice for mixed vendor models |
| `hs` | HSPICE: recursive `.lib` handling for PDKs |
| `ki` | KiCad: puts quotes around vector names containing `/` in plot commands |
| `s3`, `eg`, `spe`, `mc` | Spice3 only, EAGLE vector output, Spectre `nf`, `make check` |

PSpice translation, from the manual's list: `ako` models, `E ... TABLE` to B-source PWL, predefined `TEMP`, `VT`, `GMIN`, functions `limit`, `pwr`, `pwrs`, `stp`, `if`, `int`, `&` and `|` to `&&` and `||`, `T_ABS` to `temp`, diode and BJT area factors, switch models to XSPICE `aswitch`, and a linear limit on `exp()`. Models that use `vt` as their own parameter name break in PSpice mode because `vt` is reserved there.

Checklist for a vendor model:

1. Read the `.subckt` line: pin order, required parameters, and any `.include` it expects.
2. Run it alone first: a model test bench that reproduces one datasheet curve (VF vs IF, RDS(on) vs VGS, op-amp open-loop gain). This is how `models/mosfet_switch.lib` was fitted.
3. Use `--compat ltpsa` (or `.spiceinit`) if ngspice reports unknown functions or parameters, then check the output again.
4. Encrypted models (LTspice- or PSpice-protected libraries) cannot be read by ngspice (common practice); ask the vendor for an open model or use a generic one.
5. Note the model's limits from its header (temperature, which effects are modelled) in the report.

## 10. KiCad 10 integration

KiCad's schematic editor runs ngspice itself and adds symbols' simulation models through fields: `Sim.Device` (R, C, V, SUBCKT, ...), `Sim.Type` (for sources: DC, SIN, PULSE ...), `Sim.Library` (model file), `Sim.Name` (model or subcircuit name), `Sim.Pins` (symbol pin number = model pin name, e.g. `1=inp 2=inn 3=vcc 4=vee 5=out`) and `Sim.Params` (e.g. `GBW=1Meg VOS=1m`). Text items starting with a dot (`.ac dec 20 10 10meg`) are simulation directives and go into the netlist.

### 10.1 Export a netlist with kicad-cli

`kicad-cli` 10.0.6 has no simulate command; `kicad-cli sch --help` lists `erc`, `export`, `upgrade`. The netlist export (verified with `kicad-cli sch export netlist --help`, 10.0.6):

```bash
kicad-cli sch export netlist --format spice -o board.cir board.kicad_sch
# formats: kicadsexpr (default), kicadxml, cadstar, orcadpcb2, spice, spicemodel, pads, allegro
# --variant NAME selects a design variant (repeatable)
```

What the export contained (tested on two small schematics):

```spice
.title KiCad schematic
.include "/abs/path/project/models/opamp_ideal.lib"
.ac dec 20 10 10meg
XU1 /IN /FB /VCC /VEE /OUT OPAMP_1P GBW=1Meg VOS=1m
V3 GND /VEE DC 5
V1 /IN GND DC 0 SIN( 0 0.1 1k 0 0 0 ) AC 1
R1 /OUT /FB 91k
.end
```

- Net names are the label names with a leading `/` (hierarchical path); `GND` becomes ground because ngspice maps `gnd` to `0`.
- A relative `Sim.Library` path is resolved against the project folder and written as an absolute path. Without a `.kicad_pro` next to the schematic, kicad-cli 10.0.6 looked for the library under `/`, dropped the model parameters and exited with code 2 (tested). Keep the project file with the schematic.
- `--format spicemodel` writes the circuit as a `.subckt`. With only local labels the header came out as a bare `.subckt` with no name or ports (tested); complete it by hand before use.

### 10.2 Run it outside KiCad

The exported netlist has KiCad's directives but usually no measurements. Add them without editing the file:

```bash
python3 scripts/spice_run.py board.cir \
  --meas ".meas ac g100 find vdb(/out) at=100" \
  --meas ".meas ac f3db when vdb(/out)=17.077" --vec "vdb(/out)" --png board_ac.png
# no analysis directive in the schematic? add one:
python3 scripts/spice_run.py board.cir --analysis ".tran 1u 10m" --meas ".meas tran vmax max v(/out)"
```

The KiCad op-amp test above gave 20.086 dB and 98.93 kHz, the same as the hand-written example netlist. In the KiCad 10.0.6 GUI the simulator window offers "Show SPICE Netlist" for the netlist it actually runs, and its settings have a "Compatibility mode:" choice that KiCad turns into `set ngbehavior=psa`, `lta`, `ltpsa` or `hsa` (strings read from the 10.0.6 program file; menu placement not verified). Use the same mode with `spice_run.py --compat` when running a KiCad netlist outside KiCad.

## 11. ngspice and LTspice compared

| Topic | ngspice 42 (tested here) | LTspice (from the ngspice manual's compatibility notes; not tested here) |
|---|---|---|
| Licence, platforms | open source (BSD-3-Clause), Linux, macOS, Windows; library for KiCad and others | free download from Analog Devices for Windows 10/11 x64, Windows 11 ARM64 and macOS (ADI LTspice page) |
| Parameter sweeps | control-block loops (`alterparam`, `alter`, `foreach`); `.step` rejected (tested) | `.step` |
| RKM values (`4k7`) | only in `lt` modes; otherwise silently `4k` (tested) | accepted |
| `Rser=` on C, L | rejected, also in `lta` mode (tested); add a resistor | accepted (unverified: LTspice Help ships only inside the program) |
| `if()` in expressions | only with PSpice translation (`psa`, `ltpsa`) (tested) | accepted |
| `.meas` | same idea; AC `v()` reads the real part; `vdb()`-only measures need saved vectors in batch; `DERIV` fails | similar (unverified: LTspice Help ships only inside the program) |
| Power MOSFETs | `VDMOS` model, three terminals, optional thermal nodes | `VDMOS` (unverified: LTspice Help ships only inside the program) |
| Batch use | `-b`, control blocks, `wrdata`, shared library | GUI first (unverified: LTspice Help ships only inside the program) |
| Vendor models | PSpice and LTspice libraries through `ngbehavior` translation; encrypted models unreadable | LTspice libraries; ships a library of macromodels and demo circuits for select ADI products (ADI LTspice page) |

Practical rule: write new netlists in plain ngspice syntax (decimal values, `.include`, ternaries), and switch on a compatibility mode only for a vendor file that needs it.

## 12. Corrections to common advice

- "ngspice runs LTspice netlists." It translates much of LTspice and PSpice syntax only when `ngbehavior` says so, and even then `.step` and `Rser=` on capacitors fail (tested). Port such netlists by hand or with `what_if.py` for the sweeps.
- "`4k7` is 4.7 kΩ in every SPICE." Not in plain ngspice, which reads 4 kΩ and stays silent (tested).
- "`.meas ac ... find v(out)` gives the gain." It gives the real part of the complex voltage (tested); use `vm()` or `vdb()`.
- "Adding a control block makes batch mode run once." Only if the block ends with `quit`; otherwise the analyses run again after it (tested).
- "If ngspice finds an operating point, it is right." A stiff behavioural element produced a wrong, accepted operating point without a warning (tested). Check it against a hand calculation.
- "`.options interp` only makes files smaller." It also coarsens the data `.meas` reads (tested).
- "The manual lists DERIV, so it works." In ngspice 42 it failed in every form tried (tested); use two `find` measures.

## Sources

- ngspice User's Manual, version 42 (release version), HTML manual from the Ubuntu package `ngspice-doc` 42+ds-3build1; online home of the manuals: https://ngspice.sourceforge.io/docs.html. Used for syntax, sources, analyses, `.meas` forms, options and defaults, initial conditions, batch and control mode, `wrdata`/`write`, `alterparam`, `.include`/`.lib`, VDMOS, statistical functions, compatibility modes (section 16.14), debugging hints (16.16).
- ngspice User's Manual, development version 47+, section 2.1.3.5 (ground node, `gnd` converted to `0`, `set no_auto_gnd`): https://ngspice.sourceforge.io/docs/ngspice-html-manual/manual.xhtml
- Debian copyright file of ngspice 42 (licence BSD-3-Clause): package `ngspice-doc` 42+ds-3build1, Ubuntu noble.
- KiCad 10.0.6 `kicad-cli sch --help` and `kicad-cli sch export netlist --help` output (local install, October 2026): netlist formats and options.
- KiCad 10.0.6 schematic editor program file (`_eeschema.kiface`) strings: "Show SPICE Netlist", "Compatibility mode:", `set ngbehavior=psa|lta|ltpsa|hsa`, `Sim.Library`, `Sim.Name`, `Sim.Pins`, `Sim.Params`.
- KiCad 10.0 Schematic Editor documentation (table of contents of the Simulator chapter): https://docs.kicad.org/10.0/en/eeschema/eeschema.html
- KiCad's symbol library `Simulation_SPICE.kicad_sym` (Sim.* field examples for sources and the built-in op-amp symbol; read in KiCad 7.0.11's copy, not yet rechecked against KiCad 10's library).
- Analog Devices, LTspice page: https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html (free download, Windows 10/11 x64, Windows 11 ARM64 and macOS builds, library of macromodels and demo circuits for select ADI products; no online help link).
- Analog Devices EngineerZone, Getting started with LTspice: https://ez.analog.com/design-tools-and-calculators/ltspice/a/faqs-docs/c/getting-started-with-ltspice (the LTspice Help is opened from the program's Help menu; no online URL given).
- Tests run for this file: `skills/circuit-simulation/scripts/tests/` and the example netlists in `skills/circuit-simulation/examples/`, ngspice 42, October 2026.
