import java.sql.*;

public class Jdbc2 {

public static void main(String args[]) {

Connection con = null;
Statement stmt = null;

try {

Class.forName("oracle.jdbc.driver.OracleDriver");
System.out.println("Oracle driver loaded");
con = DriverManager.getConnection("jdbc:oracle:thin:@localhost:1521:xe", "system", "aditya");
System.out.println("Connected with database");

}

catch(Exception e)
{
System.out.println("Error" + e.getMessage());
}
}
}