CREATE TABLE IF NOT EXISTS velib_stations (
  station_id TEXT PRIMARY KEY,
  name TEXT,
  commune TEXT,
  nbvelosdispo INT,
  nbplacesdispo INT,
  last_update TIMESTAMP
);
