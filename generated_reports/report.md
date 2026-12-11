# Simulation Results
Simulation count: **100**
## Total Profit for Year:
**Base Example**<br/>$$
72.05*R_{f/d} + 90.06*R_{df/d} + 18.01*P_{tdf/d} - 16,922,839.17 - C_{others}
$$<br/>**IT-Org: KPI-1**<br/>$$
72.28*R_{f/d} + 90.36*R_{df/d} + 18.07*P_{tdf/d} - 16,515,521.9 - C_{others}
$$<br/>**IT-Org: KPI-2**<br/>$$
77.81*R_{f/d} + 97.26*R_{df/d} + 19.45*P_{tdf/d} - 18,049,421.7 - C_{others}
$$<br/>**IT-Org: KPI-3**<br/>$$
73.08*R_{f/d} + 91.35*R_{df/d} + 18.27*P_{tdf/d} - 17,126,374.15 - C_{others}
$$<br/>**IT-Org: KPI-4**<br/>$$
76.19*R_{f/d} + 95.23*R_{df/d} + 19.05*P_{tdf/d} - 17,734,006.59 - C_{others}
$$<br/>**IT-Org: All Together**<br/>$$
82.79*R_{f/d} + 103.48*R_{df/d} + 20.7*P_{tdf/d} - 18,570,401.78 - C_{others}
$$<br/>
### Calculated Profit (with conditional values)
При условных значениях: R<sub>f/d</sub> = 150,000₽, R<sub>df/d</sub> = 100,000₽, R<sub>tdf/d</sub> = 50,000₽, C<sub>others</sub> = 2,000,000₽

| Simulation | Profit | Change vs Base |
| --- | --- | --- |
| Base Example | 1,790,242₽ | — |
| IT-Org: KPI-1 | 2,266,128₽ | +475,886₽ (+26.6%) |
| IT-Org: KPI-2 | 2,320,798₽ | +530,556₽ (+29.6%) |
| IT-Org: KPI-3 | 1,883,348₽ | +93,106₽ (+5.2%) |
| IT-Org: KPI-4 | 2,169,564₽ | +379,322₽ (+21.2%) |
| IT-Org: All Together | 3,230,765₽ | +1,440,523₽ (+80.5%) |

### Abbreviations
$R_{{f/d}}$ - Average revenue from a day of new feature development<br/>$R_{{df/d}}$ - Average revenue from a day of fixing defects<br/>$R_{{tdf/d}}$ - Average revenue from a day of improving application by fixing tech depth<br/>C_{{others}} - Other costs<br/><br/>**Revenue from new feature development** inreases sales conversion rate, retention and feasibility of price increase<br/>**Revenue from fixing defects** decreases churn rate and reputational losses<br/>**Revenue from fixing tech depth** increases development speed, probability of occurrence of new defects 
### Cost Description
#### Total cost
| Simulation | Value |
| --- | --- |
| Base Example | 16,922,839.17 |
| IT-Org: KPI-1 | 16,515,521.9 |
| IT-Org: KPI-2 | 18,049,421.7 |
| IT-Org: KPI-3 | 17,126,374.15 |
| IT-Org: KPI-4 | 17,734,006.59 |
| IT-Org: All Together | 18,570,401.78 |

#### Total cost contains:
| Simulation | Total salary spent on<br/>non profit activities | Down time cost | Total salary spent on<br/>profit activities |
| --- | --- |--- |--- |
| Base Example | 2,814,187.93 | 7,300.8 | 14101350.44 |
| IT-Org: KPI-1 | 2,360,151.64 | 7,338.6 | 14148031.67 |
| IT-Org: KPI-2 | 2,812,633.41 | 7,267.5 | 15229520.78 |
| IT-Org: KPI-3 | 2,815,738.67 | 7,334.1 | 14303301.37 |
| IT-Org: KPI-4 | 2,814,862.27 | 7,315.2 | 14911829.13 |
| IT-Org: All Together | 2,359,377.58 | 7,322.4 | 16203701.81 |

#### Total salary spent on non profit activities contains:
| Simulation | Total salary spent on meetings | Total salary spent on troubleshooting | Total salary spent on release |
| --- | --- |--- |--- |
| Base Example | 2,124,891.84 | 18,102.49 | 671193.6 |
| IT-Org: KPI-1 | 1,669,083.84 | 19,874.2 | 671193.6 |
| IT-Org: KPI-2 | 2,124,891.84 | 16,547.97 | 671193.6 |
| IT-Org: KPI-3 | 2,124,891.84 | 19,653.23 | 671193.6 |
| IT-Org: KPI-4 | 2,124,891.84 | 18,776.83 | 671193.6 |
| IT-Org: All Together | 1,669,083.84 | 19,100.14 | 671193.6 |

#### Down time contains:
| Simulation | Downtime because of release (hours) | Downtime because of troubles (hours) |
| --- | --- |--- |
| Base Example | 32.0 | 1.8 |
| IT-Org: KPI-1 | 32.0 | 1.98 |
| IT-Org: KPI-2 | 32.0 | 1.65 |
| IT-Org: KPI-3 | 32.0 | 1.95 |
| IT-Org: KPI-4 | 32.0 | 1.87 |
| IT-Org: All Together | 32.0 | 1.9 |

#### Idle time due to waiting for clarification:
| Simulation | Hours |
| --- | --- |
| Base Example | 10.61 |
| IT-Org: KPI-1 | 10.78 |
| IT-Org: KPI-2 | 10.54 |
| IT-Org: KPI-3 | 5.56 |
| IT-Org: KPI-4 | 10.6 |
| IT-Org: All Together | 5.64 |

### Troubles in the year:
| Simulation | Service errors because of lack of server's disk space | Error because of some service down in the chain of invocations |
| --- | --- | --- |
| Base Example | 1.46 | 2.19 |
| IT-Org: KPI-1 | 1.43 | 2.14 |
| IT-Org: KPI-2 | 1.41 | 2.14 |
| IT-Org: KPI-3 | 1.46 | 2.6 |
| IT-Org: KPI-4 | 1.49 | 2.3 |
| IT-Org: All Together | 1.48 | 2.39 |

### Time Spent for Year:
| Simuation | Spent on<br/>working with feature | Spent on<br/>working with defects | Spent on<br/>technical depth fixing | Spent on meetings | Spent on troubleshooting | Spent on release |
| --- | --- | --- | --- | --- | --- | --- |
| Base Example | 34,581.84 |43,227.3 |8,645.46 |7,152.0 |108.0 |3,840.0 |
| IT-Org: KPI-1 | 34,696.32 |43,370.4 |8,674.08 |6,912.0 |118.5 |3,840.0 |
| IT-Org: KPI-2 | 37,348.54 |46,685.68 |9,337.13 |7,152.0 |98.75 |3,840.0 |
| IT-Org: KPI-3 | 35,077.1 |43,846.38 |8,769.27 |7,152.0 |117.25 |3,840.0 |
| IT-Org: KPI-4 | 36,569.44 |45,711.8 |9,142.36 |7,152.0 |112.0 |3,840.0 |
| IT-Org: All Together | 39,737.6 |49,672.0 |9,934.4 |6,912.0 |114.0 |3,840.0 |
