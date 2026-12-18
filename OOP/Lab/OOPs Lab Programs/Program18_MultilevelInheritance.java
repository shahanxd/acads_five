import java.util.Scanner;

class Vehicle {
    String brand;
    int year;

    Vehicle(String brand, int year) {
        this.brand = brand;
        this.year = year;
    }

    void display() {
        System.out.println("Brand: " + brand);
        System.out.println("Year: " + year);
    }
}

class Car extends Vehicle {
    int seats;

    Car(String brand, int year, int seats) {
        super(brand, year);
        this.seats = seats;
    }

    void display() {
        super.display();
        System.out.println("Seats: " + seats);
    }
}

class ElectricCar extends Car {
    int battery;

    ElectricCar(String brand, int year, int seats, int battery) {
        super(brand, year, seats);
        this.battery = battery;
    }

    void display() {
        super.display();
        System.out.println("Battery: " + battery + " kWh");
    }

    double range() {
        return battery * 6.0;
    }

    double range(double efficiency) {
        return battery * efficiency;
    }

    double range(double efficiency, int chargePercent) {
        return battery * efficiency * chargePercent / 100.0;
    }
}

public class Program18_MultilevelInheritance {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter brand: ");
        String brand = sc.next();
        System.out.print("Enter year: ");
        int year = sc.nextInt();
        System.out.print("Enter seats: ");
        int seats = sc.nextInt();
        System.out.print("Enter battery capacity (kWh): ");
        int battery = sc.nextInt();
        ElectricCar e = new ElectricCar(brand, year, seats, battery);
        System.out.println("\nElectric Car Details");
        e.display();
        System.out.println("Range (default 6 km/kWh): " + e.range() + " km");
        System.out.println("Range (7.5 km/kWh): " + e.range(7.5) + " km");
        System.out.println("Range (7.5 km/kWh, 80% charge): " + e.range(7.5, 80) + " km");
        sc.close();
    }
}
