#!/bin/sh
# Live telemetry for the OpenAtlas hyprlock HUD.  Usage: lockinfo.sh <field>
LON=${OPENATLAS_LON:-$(cat "$HOME/.config/openatlas/longitude" 2>/dev/null || echo 34.68)}   # degrees east (default: Niğde); set in ~/.config/openatlas/longitude
case "$1" in
  jd)
    awk -v t="$(date -u +%s)" 'BEGIN{printf "JD %.5f", t/86400 + 2440587.5}' ;;
  lst)
    awk -v t="$(date -u +%s)" -v lon="$LON" 'BEGIN{
      jd = t/86400 + 2440587.5
      g = 280.46061837 + 360.98564736629*(jd - 2451545.0) + lon
      g = g - 360*int(g/360); if (g < 0) g += 360
      h = g/15; hh = int(h); m = (h-hh)*60; mm = int(m); ss = int((m-mm)*60)
      printf "LST %02dh %02dm %02ds", hh, mm, ss }' ;;
  utc)
    date -u +"UTC %H:%M:%S" ;;
  battery)
    b=$(ls -d /sys/class/power_supply/BAT* 2>/dev/null | head -1)
    if [ -r "$b/capacity" ]; then
      cap=$(cat "$b/capacity"); st=$(cat "$b/status")
      n=$(((cap * 8 + 50) / 100)); bar=""
      i=0; while [ $i -lt 8 ]; do
        if [ $i -lt $n ]; then bar="${bar}▰"; else bar="${bar}▱"; fi; i=$((i+1)); done
      case "$st" in Charging) s="CHARGING";; Full|"Not charging") s="AC";; *) s="DISCHARGE";; esac
      printf "PWR %s %d%% %s" "$bar" "$cap" "$s"
    else
      printf "PWR  EXTERNAL"
    fi ;;
  uptime)
    awk '{d=int($1/86400); h=int($1%86400/3600); m=int($1%3600/60);
          printf "UPTIME  %02dd %02dh %02dm", d, h, m}' /proc/uptime ;;
  host)
    printf "NODE openSUSE · %s" "$(uname -r | cut -d- -f1)" ;;
  blink)
    if [ $(( $(date +%s) % 2 )) -eq 0 ]; then
      printf '<span foreground="#FF8A80">◉</span>  SYSTEM LOCKED'
    else
      printf '<span foreground="#FF8A80" alpha="25%%">◉</span>  SYSTEM LOCKED'
    fi ;;
  scan)
    # rotating scanner glyph for the target readout
    set -- ◜ ◝ ◞ ◟; i=$(( $(date +%s) % 4 + 1 ))
    eval g=\${$i}
    printf "%s  SCANNING SKY · DEEP-FIELD SWEEP" "$g" ;;
esac
