-- DDL of arch/00-implementation-decisions.md section 2.
-- One change: NOT NULL on the three primary keys (review R-15).
-- SQLite does not enforce foreign keys by default.
-- Run PRAGMA foreign_keys = ON on each connection.

CREATE TABLE member (
  member_id    TEXT PRIMARY KEY NOT NULL,
  display_name TEXT NOT NULL
);

CREATE TABLE instrument (
  equipment_id TEXT PRIMARY KEY NOT NULL,
  name         TEXT NOT NULL
);

CREATE TABLE booking (
  booking_id   TEXT PRIMARY KEY NOT NULL,
  member_id    TEXT NOT NULL REFERENCES member(member_id),
  equipment_id TEXT NOT NULL REFERENCES instrument(equipment_id),
  start_at     TEXT NOT NULL,  -- lab local time, for example 2027-01-15T10:00
  end_at       TEXT NOT NULL,
  status       TEXT NOT NULL CHECK (status IN ('Active', 'Cancelled')),
  CHECK (start_at IS strftime('%Y-%m-%dT%H:00', start_at)),
  CHECK (substr(start_at, 12, 2) BETWEEN '08' AND '17'),
  CHECK (end_at IS strftime('%Y-%m-%dT%H:%M', start_at, '+60 minutes'))
);

CREATE UNIQUE INDEX one_active_booking_per_slot
  ON booking (equipment_id, start_at)
  WHERE status = 'Active';
