# PM2.5 episode master catalog, 2019–2020

An integration of existing fixed top-10, sustained-event, and EPA-scale AQI outputs. It does not detect, rank, exclude, or prioritize episodes, and uses no fire, HYSPLIT, or CHIMERE quantity for selection.

The main table has one row per existing consolidated sustained episode. It would add a fixed top-10 only if its existing t0 lay outside every sustained interval; none required addition in this version.

`aqi_*` values are an EPA-scale PM2.5 AQI equivalent calculated previously from the trailing, complete 24-hour mean of `pm25_regional_median`. They are not official station AQI or NowCast. Adjacent hourly AQI values overlap by 23 hours.

The six fire/transport fields are reserved and blank. The sole permitted availability flag is `hysplit_backward_available=True` for a top-10 only when its pre-existing backward directory is present.
