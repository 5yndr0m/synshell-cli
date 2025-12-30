import asyncio
from sdbus import DbusInterfaceCommonAsync, dbus_property_async, sd_bus_open_system

# 1. We use the Async version of the interface
class UPowerDeviceInterface(
    DbusInterfaceCommonAsync, 
    interface_name='org.freedesktop.UPower.Device'
):
    @dbus_property_async(property_signature='d')
    def Percentage(self) -> float:
        raise NotImplementedError

async def check_battery():
    try:
        # 2. Get the system bus
        system_bus = sd_bus_open_system()
        
        # 3. Create the proxy object
        # Note: In Async mode, we use .new_proxy() as the preferred constructor
        battery = UPowerDeviceInterface.new_proxy(
            'org.freedesktop.UPower',
            '/org/freedesktop/UPower/devices/DisplayDevice',
            system_bus
        )
        
        # 4. Access the property
        # In sdbus async, the property itself is an awaitable coroutine
        percent = await battery.Percentage
        
        print(f"--- SUCCESS ---")
        print(f"Synshell can see your system!")
        print(f"Battery Level: {percent:.1f}%")

    except Exception as e:
        print(f"--- CONNECTION ERROR ---")
        print(f"Details: {e}")

if __name__ == "__main__":
    asyncio.run(check_battery())
