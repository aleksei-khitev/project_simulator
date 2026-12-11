# Simulation Results
Simulation count: **100**
## Total Profit for Year:
**Base Example**<br/>$$
83.28*R_{f/d} + 104.1*R_{df/d} + 20.82*P_{tdf/d} - 19,121,766 - C_{others}
$$<br/>**With IT Org**<br/>$$
125.33*R_{f/d} + 62.66*R_{df/d} + 20.89*P_{tdf/d} - 18,720,104 - C_{others}
$$<br/>**With Monitoring**<br/>$$
83.38*R_{f/d} + 104.22*R_{df/d} + 20.84*P_{tdf/d} - 19,123,100 - C_{others}
$$<br/>**All Improvements**<br/>$$
125.51*R_{f/d} + 62.75*R_{df/d} + 20.92*P_{tdf/d} - 18,724,934 - C_{others}
$$<br/>
### Abbreviations
$R_{{f/d}}$ - Average revenue from a day of new feature development<br/>$R_{{df/d}}$ - Average revenue from a day of fixing defects<br/>$R_{{tdf/d}}$ - Average revenue from a day of improving application by fixing tech depth<br/>C_{{others}} - Other costs<br/><br/>**Revenue from new feature development** inreases sales conversion rate, retention and feasibility of price increase<br/>**Revenue from fixing defects** decreases churn rate and reputational losses<br/>**Revenue from fixing tech depth** increases development speed, probability of occurrence of new defects 
### Cost Description
#### Total cost
| Simulation | Value |
| --- | --- |
| Base Example | 19,121,766.05 |
| With IT Org | 18,720,103.56 |
| With Monitoring | 19,123,099.86 |
| All Improvements | 18,724,933.83 |

#### Total cost contains:
| Simulation | Total salary spent on<br/>non profit activities | Down time cost | Total salary spent on<br/>profit activities |
| --- | --- |--- |--- |
| Base Example | 2,814,562.99 | 7,308.9 | 16299894.16 |
| With IT Org | 2,359,260.12 | 7,319.7 | 16353523.74 |
| With Monitoring | 2,796,791.1 | 6,980.4 | 16319328.36 |
| All Improvements | 2,341,027.67 | 6,984.72 | 16376921.44 |

#### Total salary spent on non profit activities contains:
| Simulation | Total salary spent on meetings | Total salary spent on troubleshooting | Total salary spent on release |
| --- | --- |--- |--- |
| Base Example | 2,124,891.84 | 18,477.55 | 671193.6 |
| With IT Org | 1,669,083.84 | 18,982.68 | 671193.6 |
| With Monitoring | 2,124,891.84 | 705.66 | 671193.6 |
| All Improvements | 1,669,083.84 | 750.23 | 671193.6 |

#### Down time contains:
| Simulation | Downtime because of release (hours) | Downtime because of troubles (hours) |
| --- | --- |--- |
| Base Example | 32.0 | 1.84 |
| With IT Org | 32.0 | 1.89 |
| With Monitoring | 32.0 | 0.32 |
| All Improvements | 32.0 | 0.34 |

#### Idle time due to waiting for clarification:
| Simulation | Hours |
| --- | --- |
| Base Example | 7.32 |
| With IT Org | 7.15 |
| With Monitoring | 7.06 |
| All Improvements | 7.11 |

### Troubles in the year:
| Simulation | Service errors because of lack of server's disk space | Error because of some service down in the chain of invocations |
| --- | --- | --- |
| Base Example | 1.58 | 2.19 |
| With IT Org | 1.38 | 2.22 |
| With Monitoring | 0 | 2.38 |
| All Improvements | 0 | 2.3 |

### Time Spent for Year:
| Simuation | Spent on<br/>working with feature | Spent on<br/>working with defects | Spent on<br/>technical depth fixing | Spent on meetings | Spent on troubleshooting | Spent on release |
| --- | --- | --- | --- | --- | --- | --- |
| Base Example | 39,973.5 |49,966.88 |9,993.38 |7,152.0 |110.25 |3,840.0 |
| With IT Org | 60,157.53 |30,078.76 |10,026.26 |6,912.0 |113.25 |3,840.0 |
| With Monitoring | 40,021.16 |50,026.45 |10,005.29 |7,152.0 |19.0 |3,840.0 |
| All Improvements | 60,243.6 |30,121.8 |10,040.6 |6,912.0 |20.2 |3,840.0 |
