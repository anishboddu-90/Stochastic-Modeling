# Signal Detection in Weakly Biased Stochastic Processes

  

## Problem

Weak signals are often indistingushable from random fluctuations due to the market being dominated by noise. Using a naive approach to trade these signals—such as constant exposure—leads to "volatility drag" and poor returns. The challenge here is to identify when the bias is "active" without being wiped out by the surrounding noise.

  

## Model: Regime-Switching Random Walk

This engine simulates a non-stationary environment where the market is primarily a fair random walk (50/50). However, a bias starts at random intervals:

-  **Transition Probability:** 1% chance per step to enter a biased state.

-  **Bias Strength:** A 52/48 probability, favoring the +1.

-  **Persistence:** Once the biased state is active, it remains active for 50 steps, creating temporary autocorrelation.

  

## Strategies

### 1. Constant Exposure (Benchmark)

- A passive strategy that maintains a fixed bet size (0.4% of bankroll) at every step.

- It captures the bias when it exists but suffers from constant exposure to noise.

  

### 2. Adaptive Regime Detection (Proposed)

- Uses a **Momentum Filter** (10-step lookback) to estimate the current market state.

- Implements **Tiered Position Sizing** based on signal confidence:

-  **Weak Signal (Sum > 1):** Small bet (0.5%) to maintain presence.

-  **Strong Signal (Sum > 4):** Big bet (1.5%) to capitalize on high-probability regimes.

-  **No Signal:** Minimal baseline bet (0.1%) to preserve capital.

  

## Metrics & Performance

The simulation was conducted over 500 independent iterations, each consisting of 10,000 steps.

  

| Metric | Adaptive Strategy | Constant Strategy |
| :--- | :--- | :--- |
| **Final Average Bankroll** | **~165** | ~141. |
| **Final Median** | **~145** | ~139 |
| **Signal Precision** | **~39%** | N/A |
| **Win Rate** | ~74% | **~79%** |
| **Annualized Sharpe Ratio** | **~1** | ~0.21 |

  

## Key Insights

1.  **The Precision Advantage:** Against a random baseline of 10%, the adaptive filter achieved ~39% precision, effectively identifying the biased state rather than just chasing noise.

2.  **Risk-Adjusted Gains:** While the Constant Strategy has a higher win rate due to lower volatility, the Adaptive Strategy's **Sharpe Ratio (~1)** is significantly higher. This proves that filtering and tiered sizing creates more efficient and investable growth.

3.  **Overcoming Volatility Drag:** By scaling down bets during uncertain periods,  bankroll is preserved for high-edge opportunities.

  

---

*Developed as a study in algorithmic trading, risk management, and stochastic modeling.*