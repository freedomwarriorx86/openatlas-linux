#!/bin/bash
k=$(hyprctl devices -j | jq -r '[.keyboards[] | select(.main == true)][0].active_keymap // "?"')
case "$k" in
  Turkish*) echo TR ;;
  "English (US)"*|English*) echo US ;;
  *) echo "$k" | cut -c1-2 | tr a-z A-Z ;;
esac
