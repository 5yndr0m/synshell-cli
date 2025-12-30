import asyncio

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
