# Alarmy

A Python notification alarm that fires desktop notifications at scheduled times using dunst and D-Bus.

## Features

- One-time alarms at a specific datetime
- Recurring alarms at a fixed frequency
- Multiple alarms running concurrently (one thread per alarm)
- systemd user service for automatic start at boot

## Setup

```bash
git clone <repo>
cd alarmy
python3 -m venv vevn
source vevn/bin/activate
```

No external dependencies — uses Python standard library only.

## Configuration

Edit `config.toml`:

```toml
# One-time alarm
[[alarms]]
title = "Submit report"
time = "2026-06-10 17:00"

# Recurring alarm (frequency in seconds)
[[alarms]]
title = "Drink water"
time = "2026-06-09 09:00"
frequency = 3600
```

## Running manually

```bash
python3 main.py
```

## systemd service

```bash
cp alarmy.service.example ~/.config/systemd/user/alarmy.service
# Edit the paths in alarmy.service
systemctl --user daemon-reload
systemctl --user enable alarmy
systemctl --user start alarmy
```

After editing `config.toml`:

```bash
systemctl --user restart alarmy
```
