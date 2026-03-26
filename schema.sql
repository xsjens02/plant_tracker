CREATE TABLE plants (
  id INTEGER PRIMARY KEY,
  name TEXT,
  common TEXT,
  type TEXT,
  location TEXT,
  light_requirments TEXT,
  moisture_target INTEGER,
  last_watered DATETIME
);

CREATE TABLE events (
  id INTEGER PRIMARY KEY,
  plant_id INTEGER,
  type TEXT,
  timestamp DATETIME
);