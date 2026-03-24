import random
import matplotlib.pyplot as plt
import numpy as np

def run_multi_walks(steps, iterations):
    all_money_histories = []
    total_big_bets = 0
    correct_big_bets = 0
    
    for _ in range(iterations):
        bankroll = 100
        money_history = [bankroll]
        actual_steps = []
        bias_active = False
        bias_duration_remaining = 0
        
        for _ in range(steps):
            overall = sum(actual_steps[-10:])
            
            if overall > 4:
                bet = 0.015 * bankroll
                total_big_bets += 1
                if bias_active:
                    correct_big_bets += 1
            elif overall > 1:
                bet = 0.005 * bankroll
            else:
                bet = 0.001 * bankroll

            if bias_duration_remaining > 0:
                bias_active = True
                bias_duration_remaining -= 1
            else:
                if random.random() < 0.01:
                    bias_active = True
                    bias_duration_remaining = 50
                else:
                    bias_active = False

            if bias_active:
                step = random.choices([-1, 1], weights=[0.48, 0.52])[0]
            else:
                step = random.choice([-1, 1])
            
            bankroll += bet if step == 1 else -bet
            money_history.append(bankroll)
            actual_steps.append(step)
            
            if bankroll < 0.01: break
                
        all_money_histories.append(money_history)

    precision = (correct_big_bets / total_big_bets) if total_big_bets > 0 else 0
    return all_money_histories, precision

results, signal_precision = run_multi_walks(10000, 500)

final_vals = np.array([p[-1] for p in results])
all_returns = []
for path in results:
    returns = np.diff(path) / path[:-1]
    all_returns.extend(returns)

sharpe = np.mean(all_returns) / np.std(all_returns) * np.sqrt(10000)

print(f"Final Average: {np.mean(final_vals):.2f}")
print(f"Final Median: {np.median(final_vals):.2f}")
print(f"Signal Precision: {signal_precision:.4f}")
print(f"Win Rate: {np.sum(final_vals > 100) / 500:.2%}")
print(f"Annualized Sharpe: {sharpe:.4f}")

plt.figure(figsize=(10, 5))
for i in range(10):
    plt.plot(results[i], linewidth=1, alpha=0.7)
plt.axhline(100, color='red', linestyle='--')
plt.title("Equity Path Analysis")
plt.xlabel("Trade Number")
plt.ylabel("Capital")
plt.grid(True, alpha=0.2)
plt.savefig("results/equity_paths.png")