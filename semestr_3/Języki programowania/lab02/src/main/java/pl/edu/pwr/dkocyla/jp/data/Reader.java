package pl.edu.pwr.dkocyla.jp.data;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;


public class Reader {

    public List<Room> readRooms(String rooms_txt) {
        List<Room> wynik = new ArrayList<>();
        try {
            List<String> rooms = Files.readAllLines(Path.of(rooms_txt));

            for (String linia : rooms) {
                if (linia.isBlank() || linia.startsWith("#") ) {
                    continue;
            
                }
                String[] source = linia.split(",");
                int index = Integer.parseInt(source[0].trim());
                int capacity = Integer.parseInt(source[1].trim());
                int size = Integer.parseInt(source[2].trim());

                Room pokoj = new Room(index, capacity, size);
                wynik.add(pokoj);
                }

            }

        catch (IOException e) {
            System.out.println("Błąd odczytu plików");
            e.printStackTrace();
        }
        return wynik;
    }

    public List<Fan> readFans(String fans_txt) {
        List<Fan> wynik = new ArrayList<>();
        try {
            List<String> fans = Files.readAllLines(Path.of(fans_txt));

            for (String linia : fans) {
                if (linia.isBlank() || linia.startsWith("#") ) {
                    continue;
            
                }
                String[] source = linia.split(",");
                int index = Integer.parseInt(source[0].trim());
                int efficiency = Integer.parseInt(source[1].trim());
                int size = Integer.parseInt(source[2].trim());
                int price = Integer.parseInt(source[3].trim());

                Fan fan = new Fan(index, efficiency, size, price);
                wynik.add(fan);
                }

            }

        catch (IOException e) {
            System.out.println("Błąd odczytu plików");
            e.printStackTrace();
        }
        return wynik;
    }

}