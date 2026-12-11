# Simulation Results
Simulation count: **100**
## Total Profit for Year:
**Base Example**<br/>$$
76.98*R_{f/d} + 96.23*R_{df/d} + 19.25*P_{tdf/d} - 17,887,210 - C_{others}
$$<br/>**With IT Org**<br/>$$
115.78*R_{f/d} + 57.89*R_{df/d} + 19.3*P_{tdf/d} - 17,473,427 - C_{others}
$$<br/>**With Monitoring**<br/>$$
76.98*R_{f/d} + 96.22*R_{df/d} + 19.24*P_{tdf/d} - 17,870,524 - C_{others}
$$<br/>**All Improvements**<br/>$$
115.86*R_{f/d} + 57.93*R_{df/d} + 19.31*P_{tdf/d} - 17,465,789 - C_{others}
$$<br/>
### Abbreviations
$R_{{f/d}}$ - Average revenue from a day of new feature development<br/>$R_{{df/d}}$ - Average revenue from a day of fixing defects<br/>$R_{{tdf/d}}$ - Average revenue from a day of improving application by fixing tech depth<br/>C_{{others}} - Other costs<br/><br/>**Revenue from new feature development** inreases sales conversion rate, retention and feasibility of price increase<br/>**Revenue from fixing defects** decreases churn rate and reputational losses<br/>**Revenue from fixing tech depth** increases development speed, probability of occurrence of new defects 
### Cost Description
#### Total cost
| Simulation | Value |
| --- | --- |
| Base Example | 17,887,210.34 |
| With IT Org | 17,473,426.66 |
| With Monitoring | 17,870,523.71 |
| All Improvements | 17,465,788.6 |

#### Total cost contains:
| Simulation | Total salary spent on<br/>non profit activities | Down time cost | Total salary spent on<br/>profit activities |
| --- | --- |--- |--- |
| Base Example | 2,812,711.72 | 7,269.3 | 15067229.32 |
| With IT Org | 2,358,588.3 | 7,305.3 | 15107533.06 |
| With Monitoring | 2,796,809.67 | 6,982.2 | 15066731.84 |
| All Improvements | 2,340,990.53 | 6,981.12 | 15117816.96 |

#### Total salary spent on non profit activities contains:
| Simulation | Total salary spent on meetings | Total salary spent on troubleshooting | Total salary spent on release |
| --- | --- |--- |--- |
| Base Example | 2,124,891.84 | 16,626.28 | 671193.6 |
| With IT Org | 1,669,083.84 | 18,310.86 | 671193.6 |
| With Monitoring | 2,124,891.84 | 724.23 | 671193.6 |
| All Improvements | 1,669,083.84 | 713.09 | 671193.6 |

#### Down time contains:
| Simulation | Downtime because of release (hours) | Downtime because of troubles (hours) |
| --- | --- |--- |
| Base Example | 32.0 | 1.65 |
| With IT Org | 32.0 | 1.82 |
| With Monitoring | 32.0 | 0.33 |
| All Improvements | 32.0 | 0.32 |

#### Idle time due to waiting for clarification:
| Simulation | Hours |
| --- | --- |
| Base Example | 6.92 |
| With IT Org | 7.06 |
| With Monitoring | 7.26 |
| All Improvements | 7.16 |

### Troubles in the year:
| Simulation | Service errors because of lack of server's disk space | Error because of some service down in the chain of invocations |
| --- | --- | --- |
| Base Example | 1.38 | 2.32 |
| With IT Org | 1.44 | 2.22 |
| With Monitoring | 0 | 2.17 |
| All Improvements | 0 | 2.29 |

### Time Spent for Year:
| Simuation | Spent on<br/>working with feature | Spent on<br/>working with defects | Spent on<br/>technical depth fixing | Spent on meetings | Spent on troubleshooting | Spent on release |
| --- | --- | --- | --- | --- | --- | --- |
| Base Example | 36,950.54 |46,188.18 |9,237.63 |7,152.0 |99.25 |3,840.0 |
| With IT Org | 55,574.07 |27,787.03 |9,262.34 |6,912.0 |109.25 |3,840.0 |
| With Monitoring | 36,949.32 |46,186.65 |9,237.33 |7,152.0 |19.5 |3,840.0 |
| All Improvements | 55,611.9 |27,805.95 |9,268.65 |6,912.0 |19.2 |3,840.0 |
