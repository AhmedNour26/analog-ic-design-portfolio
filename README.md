# CMOS analog design | Eleven simulation labs

[Browse all 11 reports](#lab-index) · [Folded-cascode OTA report](labs/11-folded-cascode-ota/report.pdf) · [Settling calculation](settling.py)

![Closed-loop transient analysis](labs/11-folded-cascode-ota/figure.jpg)

## Why did an amplifier with 70.52° phase margin miss its settling target?

In Lab 11, I simulated a fully differential folded-cascode operational transconductance amplifier (OTA). The differential loop met its phase margin goal. A separate transient simulation showed the output needed **165.28 ns** to settle within 1% after a 100 mV differential step. The specification allowed **100 ns**.

The first thing I would check is the closed-loop bandwidth. Even a simple one-pole model predicts a miss.

### Nominal simulation conditions

GF180MCU, typical corner, 2.5 V supply. The capacitive feedback network used 2 pF at the input and 1 pF in feedback, with 500 fF of load on each output. Values below come from the saved Lab 11 report. They describe circuit simulations at nominal bias.

| Check | Result | Interpretation |
| --- | ---: | --- |
| Closed-loop gain magnitude | 1.998 V/V | Within 0.1% of the ideal capacitor ratio of 2, to reported precision |
| Differential loop gain | 65.45 dB | Met the nominal gain target |
| Differential phase margin | 70.52° | Met the nominal phase margin target |
| Common-mode feedback phase margin | 88.39° | Evaluated separately from the differential loop |
| Closed-loop bandwidth | 5.399 MHz | Below the one-pole estimate of 7.329 MHz for 100 ns |
| 1% settling | 165.28 ns | Missed by 65.28 ns |
| Differential swing at 100 kHz | 1.198 V peak-to-peak | Slightly below the 1.2 V target |

### A quick check on the transient result

For a single real pole, the normalized error falls as exp(−2πft). Setting the error to 0.01 gives a settling time of ln(100)/(2πf). At 5.399 MHz that predicts **135.75 ns**, already longer than the specification. The remaining **29.53 ns** between this estimate and the simulation needs investigation.

Run `python settling.py` to reproduce the calculation with the Python standard library. The [script](settling.py) uses the reported bandwidth and step response. It does not rerun the transistor simulation.

To separate possible causes, I would repeat the test with a 10 mV step at the same load and compare the normalized error curves. If the smaller step settles faster, I would inspect the large-signal slew rate. If both curves have similar tails, I would examine higher-order poles and the common-mode response. Both tests are proposed follow-ups.

### What changed with transistor-level common-mode feedback?

Replacing the behavioral feedback block reduced differential open-loop DC gain from 70.53 to 70.04 dB and unity-gain frequency from 47.38 to 45.04 MHz. These values describe the open-loop response. The settling estimate uses the closed-loop bandwidth.

Full input common-mode range, supply current, area and performance across process, voltage and temperature remain unverified.

## Lab index

| Lab | Circuit or method | Design question |
| --- | --- | --- |
| 01 | [RC low-pass filter and MOS DC curves](labs/01-rc-mos/) · [PDF](labs/01-rc-mos/report.pdf) | How do frequency and bias change the response? |
| 02 | [Common-source amplifier](labs/02-common-source/) · [PDF](labs/02-common-source/report.pdf) | How does the bias point affect voltage gain? |
| 03 | [Cascode amplifier](labs/03-cascode/) · [PDF](labs/03-cascode/report.pdf) | How much headroom does higher output resistance cost? |
| 04 | [Common-drain stage](labs/04-common-drain/) · [PDF](labs/04-common-drain/report.pdf) | How does frequency affect the follower response? |
| 05 | [Simple and low-compliance cascode mirrors](labs/05-current-mirrors/) · [PDF](labs/05-current-mirrors/report.pdf) | How low can the output voltage go while maintaining current? |
| 06 | [Differential amplifier](labs/06-differential-pair/) · [PDF](labs/06-differential-pair/report.pdf) | How does the pair respond to differential excitation? |
| 07 | [Five-transistor OTA](labs/07-five-transistor-ota/) · [PDF](labs/07-five-transistor-ota/report.pdf) | How can gm/ID guide device sizing? |
| 08 | [Capacitive feedback](labs/08-feedback/) · [PDF](labs/08-feedback/report.pdf) | How do feedback and loop stability affect closed-loop gain? |
| 09 | [Two-stage OTA](labs/09-miller-ota/) · [PDF](labs/09-miller-ota/report.pdf) | How does Miller compensation shape the frequency response? |
| 10 | [RC filter and OTA noise](labs/10-noise/) · [PDF](labs/10-noise/report.pdf) | How does the noise spectrum contribute to integrated noise? |
| 11 | [Fully differential folded-cascode OTA](labs/11-folded-cascode-ota/) · [PDF](labs/11-folded-cascode-ota/report.pdf) | Can the circuit meet stability and settling requirements together? |

## Attribution

Reports by Ahmed Nour. The MIT license covers original work in this repository. Third-party tool interfaces, marks and process technology remain with their respective owners.
