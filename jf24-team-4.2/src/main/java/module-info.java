module com.wellcomeupwithsomething.fortniteshoptracker {
    requires javafx.controls;
    requires javafx.fxml;
    requires jdk.compiler;
    requires java.net.http;
    requires org.jsoup;
    requires com.google.gson;
    requires java.desktop;


    opens com.wellcomeupwithsomething.fortniteshoptracker to javafx.fxml;
    exports com.wellcomeupwithsomething.fortniteshoptracker;
    exports com.wellcomeupwithsomething.fortniteshoptracker.Controllers;
    exports com.wellcomeupwithsomething.fortniteshoptracker.Controllers.chancecontrollers;
    opens com.wellcomeupwithsomething.fortniteshoptracker.Controllers.chancecontrollers to javafx.fxml;
    opens com.wellcomeupwithsomething.fortniteshoptracker.Controllers to javafx.fxml;
}