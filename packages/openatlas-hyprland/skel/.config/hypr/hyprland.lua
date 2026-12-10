-- OpenAtlas Hyprland config (Hyprland 0.57+ Lua API).
-- Personal tweaks: copy this file or add ~/.config/hypr/user.lua (loaded last).

local mod        = "SUPER"
local terminal   = "kitty"
local menu       = "wofi --show run -Iib -l 5 -W 500 -x -40 -y -40"
local wallpaper  = "/usr/share/backgrounds/openatlas/default.png"
local laptop     = "eDP-1"

local function file_exists(p) local f = io.open(p, "r"); if f then f:close(); return true end; return false end

-- Keyboard layout chosen in the installer (localectl writes it here).
local function system_kb()
    local f = io.open("/etc/X11/xorg.conf.d/00-keyboard.conf", "r")
    if not f then return "us" end
    local s = f:read("*a"); f:close()
    local l = s:match('Option%s+"XkbLayout"%s+"([^"]+)"')
    if not l or l == "" then return "us" end
    if not l:find("us") then l = l .. ",us" end
    return l
end

---------------- MONITORS ----------------
hl.monitor({ output = "", mode = "preferred", position = "auto", scale = 1 })

---------------- ENV ----------------
hl.env("XCURSOR_THEME", "Bibata-Modern-Classic")
hl.env("XCURSOR_SIZE", "24")
hl.env("HYPRCURSOR_THEME", "Bibata-Modern-Classic")
hl.env("HYPRCURSOR_SIZE", "24")
local nvidia = file_exists("/proc/driver/nvidia/version")  -- proprietary driver loaded
if nvidia then
    hl.env("LIBVA_DRIVER_NAME", "nvidia")
    hl.env("__GLX_VENDOR_LIBRARY_NAME", "nvidia")
    hl.env("NVD_BACKEND", "direct")
end
hl.env("ELECTRON_OZONE_PLATFORM_HINT", "auto")
hl.env("QT_QPA_PLATFORM", "wayland;xcb")
hl.env("GDK_BACKEND", "wayland,x11,*")
hl.env("XDG_CURRENT_DESKTOP", "Hyprland")
hl.env("XDG_SESSION_TYPE", "wayland")
hl.env("XDG_SESSION_DESKTOP", "Hyprland")

---------------- AUTOSTART (sway: exec mako / waybar / swayidle / bg) ----------------
hl.on("hyprland.start", function()
    hl.exec_cmd("dbus-update-activation-environment --systemd --all")
    hl.exec_cmd("swaybg -m fill -i " .. wallpaper)
    hl.exec_cmd("waybar")
    hl.exec_cmd("mako")
    hl.exec_cmd("hypridle")
    hl.exec_cmd("/usr/libexec/hyprpolkitagent")
    hl.exec_cmd("openatlas-welcome --first-run")  -- shows once, on the first login
end)

---------------- LOOK (sway: default_border none, gaps 15/15) ----------------
hl.config({
    general = {
        gaps_in     = 8,   -- sway "gaps inner 15" = 15px between windows total
        gaps_out    = 15,
        border_size = 0,
        col = {
            active_border   = "rgba(c5c8c6ff)",
            inactive_border = "rgba(212121ff)",
        },
        layout = "dwindle",
        resize_on_border = true,
    },
    decoration = {
        rounding = 0,
        active_opacity   = 1.0,
        inactive_opacity = 1.0,
        shadow = { enabled = false },
        blur = { enabled = true, size = 4, passes = 2 },  -- for kitty's 0.7 opacity
    },
    animations = { enabled = true },
    dwindle = { preserve_split = true },
    misc = {
        force_default_wallpaper = 0,
        disable_hyprland_logo   = true,
        disable_splash_rendering = true,
    },
    cursor = {
        no_hardware_cursors = nvidia,  -- NVIDIA: avoids invisible/glitchy cursor
    },
})

hl.curve("easeOutQuint", { type = "bezier", points = { {0.23, 1}, {0.32, 1} } })
hl.curve("linear",       { type = "bezier", points = { {0, 0},    {1, 1}    } })
hl.animation({ leaf = "global",     enabled = true, speed = 6,   bezier = "default" })
hl.animation({ leaf = "windows",    enabled = true, speed = 4,   bezier = "easeOutQuint" })
hl.animation({ leaf = "windowsOut", enabled = true, speed = 2,   bezier = "linear", style = "popin 87%" })
hl.animation({ leaf = "fade",       enabled = true, speed = 3,   bezier = "easeOutQuint" })
hl.animation({ leaf = "workspaces", enabled = true, speed = 3,   bezier = "easeOutQuint", style = "fade" })

---------------- INPUT (sway config.d/inputs) ----------------
hl.config({
    input = {
        kb_layout  = system_kb(),
        kb_options = "grp:alt_shift_toggle",
        follow_mouse = 1,
        natural_scroll = true,
        touchpad = {
            natural_scroll = true,
            tap_to_click = true,
            disable_while_typing = true,
            middle_button_emulation = true,
        },
    },
})
hl.gesture({ fingers = 3, direction = "horizontal", action = "workspace" })

---------------- KEYBINDS ----------------
-- Actions
hl.bind(mod .. " + Return",      hl.dsp.exec_cmd(terminal))
hl.bind(mod .. " + SHIFT + Q",   hl.dsp.window.close())
hl.bind(mod .. " + X",           hl.dsp.exec_cmd(menu))
hl.bind(mod .. " + F",           hl.dsp.window.fullscreen())
hl.bind(mod .. " + L",           hl.dsp.exec_cmd("loginctl lock-session"))
hl.bind(mod .. " + SHIFT + C",   hl.dsp.reload_config())
hl.bind(mod .. " + SHIFT + E",   hl.dsp.exec_cmd(os.getenv("HOME") .. "/.config/hypr/scripts/exit.sh"))

-- Layout (closest Hyprland equivalents of the sway layout keys)
hl.bind(mod .. " + E",             hl.dsp.layout("togglesplit"))      -- layout toggle split
hl.bind(mod .. " + W",             hl.dsp.group.toggle())             -- tabbed  -> group
hl.bind(mod .. " + T",             hl.dsp.group.toggle())             -- stacking -> group
hl.bind(mod .. " + B",             hl.dsp.layout("preselect r"))      -- splith
hl.bind(mod .. " + V",             hl.dsp.layout("preselect d"))      -- splitv
hl.bind(mod .. " + SHIFT + space", hl.dsp.window.float({ action = "toggle" }))

-- Focus / move
for _, d in ipairs({ "left", "right", "up", "down" }) do
    hl.bind(mod .. " + " .. d,             hl.dsp.focus({ direction = d }))
    hl.bind(mod .. " + SHIFT + " .. d,     hl.dsp.window.move({ direction = d }))
end

-- Workspaces 1..10 (incl. numpad)
local kp = { "KP_End", "KP_Down", "KP_Next", "KP_Left", "KP_Begin", "KP_Right", "KP_Home", "KP_Up", "KP_Prior", "KP_Insert" }
for i = 1, 10 do
    local key = i % 10
    hl.bind(mod .. " + " .. key,         hl.dsp.focus({ workspace = i }))
    hl.bind(mod .. " + " .. kp[i],       hl.dsp.focus({ workspace = i }))
    hl.bind(mod .. " + SHIFT + " .. key, hl.dsp.window.move({ workspace = i }))
end
hl.bind(mod .. " + Tab",         hl.dsp.focus({ workspace = "e+1" }))
hl.bind(mod .. " + SHIFT + Tab", hl.dsp.focus({ workspace = "e-1" }))
hl.bind(mod .. " + mouse_down",  hl.dsp.focus({ workspace = "e+1" }))
hl.bind(mod .. " + mouse_up",    hl.dsp.focus({ workspace = "e-1" }))

-- Scratchpad (sway: Mod+minus / Mod+Shift+minus)
hl.bind(mod .. " + minus",         hl.dsp.workspace.toggle_special("scratchpad"))
hl.bind(mod .. " + SHIFT + minus", hl.dsp.window.move({ workspace = "special:scratchpad" }))

-- Mouse drag / resize (sway floating_modifier)
hl.bind(mod .. " + mouse:272", hl.dsp.window.drag(),   { mouse = true })
hl.bind(mod .. " + mouse:273", hl.dsp.window.resize(), { mouse = true })

-- Resize mode (sway: Mod+R, arrows, Return/Escape to leave)
hl.bind(mod .. " + R", hl.dsp.submap("resize"))
hl.define_submap("resize", function()
    hl.bind("left",   hl.dsp.window.resize({ x = -10, y = 0,  relative = true }), { repeating = true })
    hl.bind("right",  hl.dsp.window.resize({ x = 10,  y = 0,  relative = true }), { repeating = true })
    hl.bind("up",     hl.dsp.window.resize({ x = 0,   y = -10, relative = true }), { repeating = true })
    hl.bind("down",   hl.dsp.window.resize({ x = 0,   y = 10,  relative = true }), { repeating = true })
    hl.bind("Return", hl.dsp.submap("reset"))
    hl.bind("escape", hl.dsp.submap("reset"))
end)

---------------- MULTIMEDIA (sway config.d/multimedia) ----------------
local sink = "@DEFAULT_SINK@"
hl.bind(mod .. " + F1", hl.dsp.exec_cmd("pactl set-sink-mute " .. sink .. " toggle"), { locked = true })
hl.bind(mod .. " + F2", hl.dsp.exec_cmd("pactl set-sink-volume " .. sink .. " -2%"), { locked = true, repeating = true })
hl.bind(mod .. " + F3", hl.dsp.exec_cmd("pactl set-sink-volume " .. sink .. " +2%"), { locked = true, repeating = true })
hl.bind(mod .. " + F4", hl.dsp.exec_cmd("playerctl previous"),   { locked = true })
hl.bind(mod .. " + F5", hl.dsp.exec_cmd("playerctl play-pause"), { locked = true })
hl.bind(mod .. " + F6", hl.dsp.exec_cmd("playerctl next"),       { locked = true })
hl.bind(mod .. " + F9",  hl.dsp.exec_cmd("brightnessctl set 5%-"), { locked = true, repeating = true })
hl.bind(mod .. " + F10", hl.dsp.exec_cmd("brightnessctl set 5%+"), { locked = true, repeating = true })

-- Laptop screen off/on (sway: Mod+F7 / Mod+F8)
hl.bind(mod .. " + F7", function() hl.monitor({ output = laptop, disabled = true }) end)
hl.bind(mod .. " + F8", function() hl.monitor({ output = laptop, mode = "preferred", position = "auto", scale = 1 }) end)

-- Hardware media keys
hl.bind("XF86AudioRaiseVolume",  hl.dsp.exec_cmd("pactl set-sink-volume " .. sink .. " +2%"), { locked = true, repeating = true })
hl.bind("XF86AudioLowerVolume",  hl.dsp.exec_cmd("pactl set-sink-volume " .. sink .. " -2%"), { locked = true, repeating = true })
hl.bind("XF86AudioMute",         hl.dsp.exec_cmd("pactl set-sink-mute " .. sink .. " toggle"), { locked = true })
hl.bind("XF86AudioMicMute",      hl.dsp.exec_cmd("pactl set-source-mute @DEFAULT_SOURCE@ toggle"), { locked = true })
hl.bind("XF86MonBrightnessUp",   hl.dsp.exec_cmd("brightnessctl set 5%+"), { locked = true, repeating = true })
hl.bind("XF86MonBrightnessDown", hl.dsp.exec_cmd("brightnessctl set 5%-"), { locked = true, repeating = true })
hl.bind("XF86AudioNext",  hl.dsp.exec_cmd("playerctl next"),       { locked = true })
hl.bind("XF86AudioPrev",  hl.dsp.exec_cmd("playerctl previous"),   { locked = true })
hl.bind("XF86AudioPlay",  hl.dsp.exec_cmd("playerctl play-pause"), { locked = true })
hl.bind("XF86AudioPause", hl.dsp.exec_cmd("playerctl play-pause"), { locked = true })

-- Screenshots to ~/Pictures (sway: grimshot)
local shot = os.getenv("HOME") .. "/.config/hypr/scripts/screenshot.sh"
hl.bind(mod .. " + S",         hl.dsp.exec_cmd(shot .. " screen"))
hl.bind(mod .. " + SHIFT + S", hl.dsp.exec_cmd(shot .. " area"))
hl.bind("Print",               hl.dsp.exec_cmd(shot .. " screen"))

---------------- RULES ----------------
hl.window_rule({ name = "suppress-maximize", match = { class = ".*" }, suppress_event = "maximize" })
hl.window_rule({ name = "float-installer", match = { class = "^(calamares|io.calamares.calamares)$" }, float = true })
hl.window_rule({ name = "float-welcome", match = { class = "^(org.openatlas.Welcome)$" }, float = true })
hl.window_rule({ name = "float-toolkits", match = { class = "^(org.openatlas.Toolkits)$" }, float = true })
hl.window_rule({ name = "float-pavucontrol", match = { class = "^(org.pulseaudio.pavucontrol)$" }, float = true })

---------------- USER OVERRIDES ----------------
local user = os.getenv("HOME") .. "/.config/hypr/user.lua"
if file_exists(user) then dofile(user) end
