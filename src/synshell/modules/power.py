import asyncio
import subprocess

from sdbus import DbusInterfaceCommonAsync, dbus_property_async, dbus_signal_async


class UPowerDeviceInterface(
    DbusInterfaceCommonAsync, interface_name="org.freedesktop.UPower.Device"
):
    @dbus_property_async(property_signature="d")
    def Percentage(self) -> float:
        raise NotImplementedError

    @dbus_property_async(property_signature="u")
    def State(self) -> int:
        raise NotImplementedError

    # signal emitted by UPower whenever a property changes
    @dbus_signal_async(signal_signature="sa{sv}as")
    def PropertiesChanged(self):
        raise NotImplementedError


async def get_battery_info(bus):
    battery = UPowerDeviceInterface.new_proxy(
        "org.freedesktop.UPower", "/org/freedesktop/UPower/devices/DisplayDevice", bus
    )

    percent, state_raw = await asyncio.gather(battery.Percentage, battery.State)

    states = {
        0: "Unknown",
        1: "Charging",
        2: "Discharging",
        3: "Empty",
        4: "Full",
        5: "Pending",
    }

    return {
        "percentage": int(percent),
        "state": states.get(state_raw, "Unknown"),
    }


async def monitor_battery(bus):
    battery = UPowerDeviceInterface.new_proxy(
        "org.freedesktop.UPower", "/org/freedesktop/UPower/devices/DisplayDevice", bus
    )

    last_state = await battery.State

    async for signal_data in battery.PropertiesChanged:
        interface, changed_properties, invalidated = signal_data

        percent = changed_properties.get("Percentage")
        state_raw = changed_properties.get("State")

        if state_raw is not None:
            states = {1: "Charging", 2: "Discharging", 4: "Fully Charged"}
            status_text = states.get(state_raw.value, "Power Update")

            subprocess.run(["notify-send", "-a", "Synshell", status_text])
            last_state = state_raw.value

        if percent is not None:
            current_pct = int(percent.value)
            if current_pct <= 15 and last_state == 2:
                subprocess.run(
                    [
                        "notify-send",
                        "-u",
                        "critical",
                        "Low Battery!",
                        f"Level: {current_pct}%",
                    ]
                )
