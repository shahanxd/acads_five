import java.util.Scanner;

class IoTDevice {
    String id;
    String location;
    boolean on;

    IoTDevice(String id, String location) {
        this.id = id;
        this.location = location;
        this.on = false;
    }

    void turnOn() {
        on = true;
        System.out.println(id + " turned ON");
    }

    void turnOff() {
        on = false;
        System.out.println(id + " turned OFF");
    }

    void status() {
        System.out.println("Device: " + id + " | Location: " + location + " | Power: " + (on ? "ON" : "OFF"));
    }
}

class SmartLight extends IoTDevice {
    int brightness;

    SmartLight(String id, String location) {
        super(id, location);
        brightness = 0;
    }

    void setBrightness(int b) {
        if (!on) {
            System.out.println(id + " is off, turn it on first");
            return;
        }
        brightness = Math.max(0, Math.min(100, b));
        System.out.println(id + " brightness set to " + brightness + "%");
    }

    void status() {
        super.status();
        System.out.println("  Brightness: " + brightness + "%");
    }
}

class Thermostat extends IoTDevice {
    double temperature;

    Thermostat(String id, String location) {
        super(id, location);
        temperature = 24;
    }

    void setTemperature(double t) {
        if (!on) {
            System.out.println(id + " is off, turn it on first");
            return;
        }
        temperature = t;
        System.out.println(id + " temperature set to " + temperature + " C");
    }

    void status() {
        super.status();
        System.out.println("  Temperature: " + temperature + " C");
    }
}

class SecurityCamera extends IoTDevice {
    boolean recording;

    SecurityCamera(String id, String location) {
        super(id, location);
        recording = false;
    }

    void startRecording() {
        if (!on) {
            System.out.println(id + " is off, turn it on first");
            return;
        }
        recording = true;
        System.out.println(id + " started recording");
    }

    void status() {
        super.status();
        System.out.println("  Recording: " + (recording ? "Yes" : "No"));
    }
}

public class Program19_IoTDeviceManagement {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        SmartLight light = new SmartLight("Light-1", "Living Room");
        Thermostat thermo = new Thermostat("Thermo-1", "Bedroom");
        SecurityCamera cam = new SecurityCamera("Cam-1", "Front Door");
        IoTDevice[] devices = {light, thermo, cam};
        for (IoTDevice d : devices)
            d.turnOn();
        System.out.print("\nEnter brightness for light (0-100): ");
        light.setBrightness(sc.nextInt());
        System.out.print("Enter temperature for thermostat: ");
        thermo.setTemperature(sc.nextDouble());
        cam.startRecording();
        System.out.println("\nAll Device Status");
        for (IoTDevice d : devices)
            d.status();
        sc.close();
    }
}
