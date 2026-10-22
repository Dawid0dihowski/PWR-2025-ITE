package pl.edu.pwr.dkocyla.jp.algorithms;
import java.util.List;
import pl.edu.pwr.dkocyla.jp.data.Fan;
import pl.edu.pwr.dkocyla.jp.data.Room;

public abstract class Solver {
    public abstract Solution solve(List<Fan> fans, List<Room> rooms);
}
