from winotify import Notification, audio
import psutil
import time

# Flags for not repiting
notified_full = False
notified_low = False


while True: 
    # Sensor of battery
    battery = psutil.sensors_battery()
    # If the battery is connected
    if battery: 
        percent = battery.percent
        charging = battery.power_plugged

        # Logic for battery full 
        if percent >= 100 and charging and not notified_full: 
            msg = Notification(app_id='Battery Monitor', title="Charged Battery", msg=f"Disconnected the charger: {percent}%")
            msg.set_audio(audio.Reminder, loop=False)
            msg.show()
            notified_full = True
            notified_low = False
        # Logic for battery Low
        elif percent <=20 and not charging and not notified_low: 
            msg = Notification(app_id='Battery Monitor', title="Low Battery", msg=f"connected the charger: {percent}%")
            msg.set_audio(audio.Reminder, loop=False)
            msg.show()
            notified_low = True
            notified_full = False

        # reset flags
        elif 21 < percent < 97: 
            notified_full = False
            notified_low = False

            
    # Sleep
    time.sleep(60)