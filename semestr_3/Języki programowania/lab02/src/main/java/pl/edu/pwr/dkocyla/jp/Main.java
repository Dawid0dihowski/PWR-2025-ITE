package pl.edu.pwr.dkocyla.jp;

import java.util.List;
import java.util.Scanner;

import pl.edu.pwr.dkocyla.jp.data.Reader;
import pl.edu.pwr.dkocyla.jp.data.Room;
import pl.edu.pwr.dkocyla.jp.data.Fan;

public class Main {
    static void main(String[] args) {
            Reader reader = new Reader();
            Scanner scanner = new Scanner(System.in);
            System.out.println("Podaj sciezke do pomieszczen");
            String rooms_txt = scanner.nextLine();
            System.out.println("Podaj sciezke do wentylatorow");
            String fan_txt = scanner.nextLine();
            scanner.close();

            List<Room> rooms = reader.readRooms(rooms_txt);
            List<Fan> fans = reader.readFans(fan_txt);

            System.out.println("rooms:");
            for (Room room : rooms) {
            System.out.println(room);
            }

            System.out.println("fans:");
            for (Fan fan : fans) {
            System.out.println(fan);
            }
        }
    }

