import java.util.Scanner;

abstract class Drone {
    String id;
    double battery;

    Drone(String id, double battery) {
        this.id = id;
        this.battery = battery;
    }

    abstract void performTask();

    double flightTime() {
        return battery * 0.3;
    }

    void display() {
        System.out.println("Drone: " + id + " | Battery: " + battery + "% | Flight time: " + flightTime() + " min");
    }
}

class DeliveryDrone extends Drone {
    double payload;

    DeliveryDrone(String id, double battery, double payload) {
        super(id, battery);
        this.payload = payload;
    }

    void performTask() {
        System.out.println(id + " delivering package of " + payload + " kg");
    }

    double flightTime() {
        return battery * 0.3 - payload * 2;
    }
}

class SurveillanceDrone extends Drone {
    String area;

    SurveillanceDrone(String id, double battery, String area) {
        super(id, battery);
        this.area = area;
    }

    void performTask() {
        System.out.println(id + " monitoring area: " + area);
    }
}

class AgricultureDrone extends Drone {
    double acres;

    AgricultureDrone(String id, double battery, double acres) {
        super(id, battery);
        this.acres = acres;
    }

    void performTask() {
        System.out.println(id + " spraying " + acres + " acres of crops");
    }

    double flightTime() {
        return battery * 0.25;
    }
}

public class Program20_DroneManagement {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter battery % and payload (kg) for delivery drone: ");
        double b1 = sc.nextDouble(), payload = sc.nextDouble();
        System.out.print("Enter battery % and area for surveillance drone: ");
        double b2 = sc.nextDouble();
        String area = sc.next();
        System.out.print("Enter battery % and acres for agriculture drone: ");
        double b3 = sc.nextDouble(), acres = sc.nextDouble();
        Drone[] fleet = {
            new DeliveryDrone("D-101", b1, payload),
            new SurveillanceDrone("S-201", b2, area),
            new AgricultureDrone("A-301", b3, acres)
        };
        System.out.println("\nFleet Details");
        for (Drone d : fleet) {
            d.display();
            d.performTask();
        }
        sc.close();
    }
}
