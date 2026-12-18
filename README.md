**English** · [简体中文](README.zh-CN.md) · [**Try the replay**](https://chengnanyaowang.github.io/LEH-Trading-Knowledge-Modeling-Institutional-Factor-R-D/LEH-Agent-Desk.html) · [Guide](https://chengnanyaowang.github.io/LEH-Trading-Knowledge-Modeling-Institutional-Factor-R-D/#en) · [Download ZIP](https://github.com/Chengnanyaowang/LEH-Trading-Knowledge-Modeling-Institutional-Factor-R-D/archive/refs/heads/main.zip) · [Python example](examples/recompute.py) · [Architecture](assets/architecture.svg)

![LEH Research Preview. Three synthetic cases cover a recovery, a reversal and a rising market with missing volume.](assets/hero.svg)

# LEH · One market observation, two research questions

LEH (LiquidityEngine Harness) uses **trading knowledge modeling** to study AI decisions and quantitative factors. We turn statements like “volatility rose” into observations with a definition, a time of availability and a calculation anyone can check.

**LEH in 60 seconds**　·　[▶ English](https://youtu.be/YlI0n5WkK_4)　/　[▶ 中文版](https://youtu.be/0vOMgvHdC6Q)　·　YouTube

| Research area | Try it in Case C |
| --- | --- |
| **AI decision research** | The price range widened from 4 to 12 points. The model said volume rose too. What evidence did it have? |
| **Quantitative factor research** | Given a range of 12 points, does knowing whether it rose from 4 or stayed at 12 help estimate the next range? |

## One-minute tour

The workbench has Chinese controls. For offline use, extract the entire ZIP, open `index.html` in a browser and select English → Open replay. A desktop browser works best. On mobile, scroll vertically. No installation, login or API key required.

**Start with 02, the reversal.** Select 事件 (event), 初判 (initial judgment), 修订 (revision), then 复核 (review). Click T2 · 对照两次判断 to compare both judgments. Which input changed version?

![Case A in the offline workbench. Markers identify the data cutoff for each task. The three roles appear on the right and the timeline opens individual records.](assets/desk.png)

All prices, releases and replies are synthetic or scripted. The workbench replays 15 simulated tasks across three anonymous products. P0 is the observation anchor. P denotes an equal-length market interval. The timeline uses simulated seconds to illustrate task order. The screenshots show this offline demo.

| Key and case | Review a judgment | Calculate a feature from prices alone |
| --- | --- | --- |
| **1 · Drop and recovery** | A bulletin repeats a release. Why is there only one event assessment? | [A data](examples/A.csv) · A decline from 100 to 69 followed by a close of 94 recovers 80.6% of the drop |
| **2 · Rally and reversal** | The order demand index was 50 last period. This period’s first reading of 56 is revised to 49. Can we still inspect the evidence for the earlier judgment? | [B data](examples/B.csv) · A fall from the peak close of 121 to 96 gives a 20.7% drawdown |
| **3 · Rising market** | Reveal a volume of 180 or 60. Does either change the evidence in the original request? | [C data](examples/C.csv) · The range rose from 4 to 12, a change of +8 points |

Press **1 / 2 / 3** to switch cases. Use **← / →** to step through or select 自动回放 (autoplay). Click a colored bar on the timeline to inspect a task. For price research, go straight to 因子 (factors) and export the synthetic CSV.

**Reading the chart**　Open 读图说明 (chart guide) at the top left. Each candle shows one interval’s open, high, low and close. Bars below show units traded. The survey index measures a separate observation in index points.

**Reading a revision**　In B, the revised 49 is 7 points below the first release of 56 for the same period and 1 point below the previous period’s 50. Here 50 is simply the previous reading. Open F1 to see the original release.

## Research architecture

![Trading knowledge modeling supports two independent paths. The Harness coordinates role assessments and review. A separate path defines price features and designs out-of-sample tests.](assets/architecture.svg)

Solid lines show independent research paths. Dashed lines indicate ideas worth testing. Recurring observations in model replies can inspire a feature. Even if a feature reduces estimation error, whether it improves AI decisions requires a separate comparison.

## AI decision research · Recover the evidence available at the time

In Case B, **S** describes market context, **F** assesses events and **T** makes a judgment from the available evidence. Each role updates as needed and can reuse earlier results. T1 cites S1 and F1. After the revision, T2 keeps S1, switches to F2 and receives a new price. The earlier record remains accessible.

![T1 and T2 in Case B. The market context stays at S1 while the event record changes from F1 to F2.](assets/compare.png)

**Now try Case C.** Over equal intervals the high minus the low rose from 4 to 12 points. Previous volume was 100. Current volume was missing. The scripted reply says “The range widened and volume increased.” Which claim can you verify?

<details>
<summary>Compare the two possible outcomes</summary>

A later reading of 180 means volume rose 80%. A reading of 60 means it fell 40%. Both outcomes fit the original input. Only the wider range was verifiable at the time. A later match cannot supply evidence retroactively.

In 复核 (review), switch between the two outcomes and watch the last volume bar. Open T2 and expand 查看当时的模拟材料与指纹 (input and fingerprint). Current volume remains empty. A fingerprint helps check that saved content is unchanged. It cannot establish the accuracy of a judgment.

</details>

### What our in-house Harness does

Our team built task orchestration, context assembly, workbench integration and review tools on an existing market analysis core. The Harness lets researchers distinguish what the system collected, what each task received and what the reply actually claimed.

| Stage | How the example works |
| --- | --- |
| Organize events | In A, two reports are mapped to one event. In B, the revised value gets its own version |
| Freeze inputs | Save the visible prices, event summary and referenced role versions for each task. Later data leaves earlier requests intact |
| Preserve and recheck | During case generation, capture simulated replies before parsing and reparse the saved bytes. Check the next event after restoring a clock snapshot |
| Review claims | A well-formed reply can contain unsupported claims. Researchers check the facts and leave undocumented reasons unknown |

The cases were generated with Python window aggregation, an event clock and a mock response interface. The offline page reuses React and TypeScript workbench components and Lightweight Charts. Task order and replies are scripted. The browser makes no model calls and runs no production trading engine.

## Quantitative factor research · Recompute the features

Highs and lows alone are enough to pose the question in Case C. Fix the interval, units and cutoff, then subtract the low from the high. The next range is our measure of future volatility in this example.

| Synthetic comparison | Previous range | Current range | Change | Next range |
| --- | ---: | ---: | ---: | --- |
| Widening | 4 | 12 | +8 | Pending |
| Flat | 12 | 12 | 0 | Pending |

Estimate the next range using the current range alone, then add the change in range. Keep the estimator and chronological split fixed. Choose an error metric in advance and compare on later observations held out from design. Check stability across market conditions. The examples demonstrate feature calculations and test design. Predictive value remains unverified.

**Optional calculation**　Run the [Python example](examples/recompute.py) from the extracted repository root with Python 3.10 or later. It uses only the standard library.

```sh
python3 examples/recompute.py
```

Expect **80.6%, 20.7%, +8 points and 0 points** in that order. Each CSV has 69 rows. P−44 through P−1 provide background. Calculations cover P0 through P24. A and B use closes. C's flat control is constructed separately. Its CSV retains the original synthetic path and leaves current volume empty. The field `following_width` is a future label, blank on the last row. Exclude it from current inputs.

## Preview scope

This repository provides research methods, an offline replay, synthetic data and a calculation script. The production system, proprietary strategies, real run records and trading interfaces remain private. These examples provide no trading signals, investment advice or evidence of returns. Created with AI assistance. Charts use TradingView Lightweight Charts™. See 说明与组件署名 in the workbench footer for credits and third-party licenses.

**Feedback welcome**　Which case changed your initial judgment? If you could add one control variable, what would you choose?
