import asyncio
from sdbus import DbusInterfaceCommonAsync, dbus_property_async

class UPowerDeviceInterface(
    DbusInterfaceCommonAsync, 
    interface_name='org.freedesktop.UPower.Device'
):
    @dbus_property_async(property_signature='d')
    def Percentage(self) -> float:
        raise NotImplementedError

    @dbus_property_async(property_signature='u')
    def State(self) -> int:
        """
        0: Unknown, 1: Charging, 2: Discharging, 
        3: Empty, 4: Fully charged, 5: Pending charge
        """
        raise NotImplementedError

async def get_battery_info(bus):
    """Helper to fetch and format battery data."""
    # We use 'DisplayDevice' as it is the standard 'composite' battery on Arch
    battery = UPowerDeviceInterface.new_proxy(
        'org.freedesktop.UPower',
        '/org/freedesktop/UPower/devices/DisplayDevice',
        bus
    )
    
    # Fetch both properties concurrently
    percent, state_raw = await asyncio.gather(
        battery.Percentage,
        battery.State
    )
    
    states = {0: "Unknown", 1: "Charging", 2: "Discharging", 
              3: "Empty", 4: "Full", 5: "Pending"}
    
    return {
        "percentage": round(percent, 1),
        "state": states.get(state_raw, "Unknown")
    }
