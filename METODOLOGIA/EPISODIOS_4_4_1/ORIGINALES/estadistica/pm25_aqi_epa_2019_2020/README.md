# EPA-scale PM2.5 AQI on regional median, 2019–2020

This is **not an official station AQI** and not EPA NowCast. It is an EPA-scale PM2.5 AQI equivalent computed from the trailing, complete 24-hour mean of `pm25_regional_median`. Consecutive hourly values overlap by 23 hours.

## Method

Each complete 24-hour mean is truncated to 0.1 µg/m³, mapped by the standard linear AQI equation, then rounded to the nearest integer. The 2024 PM2.5 breakpoints are 0.0–9.0/0–50, 9.1–35.4/51–100, 35.5–55.4/101–150, 55.5–125.4/151–200, 125.5–225.4/201–300, and 225.5–325.4/301–500. For a value above 325.4 µg/m³, EPA instructs use of Equation 1 with 325.4 as the AQI-500 concentration.

The sustained-event catalog is read unchanged; no event is detected, re-ranked, or attributed here. Counts of AQI categories are overlapping hourly rolling-window values, not independent days.

## Official EPA sources

- EPA, *Technical Assistance Document for the Reporting of Daily Air Quality – the AQI* (May 2024): https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P101AP0Q.TXT
- EPA AQS, *AQI Breakpoints* (PM2.5, 24-hour): https://aqs.epa.gov/aqsweb/documents/codetables/aqi_breakpoints.html
- EPA, *Final Updates to the AQI for Particulate Matter* (2024): https://www.epa.gov/system/files/documents/2024-02/pm-naaqs-air-quality-index-fact-sheet.pdf
