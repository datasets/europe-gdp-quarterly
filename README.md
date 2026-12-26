French GDP has fallen for three quarters in a row, the first such run since 2008-09. This dataset holds GDP and its growth for 36 European countries, quarter by quarter, adjusted for inflation.

## What stands out

- **The French falls are small**: 0.2% in the first quarter of 2026, close to zero in the second and 0.2% in the third. Revisions could still change them, above all the second.
- **France and Iceland are the only two countries whose GDP shrank over the past year**, among the 30 with figures for the third quarter. The EU as a whole grew 1.5%.
- **Germany has grown 2% since the end of 2019**, the least of the 30. The EU has grown 9%, Spain 13% and Poland 22%.
- **Greek GDP is still 13% below its peak in 2007.**

## Data

`data/quarterly.csv`: one row per country and quarter, with GDP in million euros at 2020 prices, its change on the quarter before and its change on a year before. Most countries start in 1995, France in 1980 and Germany in 1991.

## Caveats

- **The newest quarters are often provisional**, and any quarter can be revised. The last column carries Eurostat's marks.
- **Growth is not annualised.** US figures usually are, so they look about four times as large.
- **Euros at 2020 prices and exchange rates** are good for following one country over time. They don't allow for prices being lower in some countries than in others.
- **Irish figures swing widely**, by up to 11% in a quarter in 2026, and say little about how people there are doing.
- **The United Kingdom is not in Eurostat's table.** See [UK GDP](https://datahub.io/core/gdp-uk).

## Source and licence

Eurostat, [GDP and main components](https://doi.org/10.2908/NAMQ_10_GDP), retrieved 27 December 2026. Eurostat [allows reuse](https://ec.europa.eu/eurostat/help/copyright-notice), commercial or not, with credit; this dataset is CC BY 4.0. We worked out the growth from Eurostat's levels; Eurostat is not responsible for the result.

See also [government debt by European country](https://datahub.io/core/europe-government-debt), [industrial production by European country](https://datahub.io/core/eu-industrial-production) and [US GDP](https://datahub.io/core/gdp-us).

## Upkeep

Updated quarterly: Eurostat adds each quarter's figures one to three months after it ends and revises them in between; a job looks for changes every week and checks them. Figures quoted here and in the chart text run to the third quarter of 2026.
