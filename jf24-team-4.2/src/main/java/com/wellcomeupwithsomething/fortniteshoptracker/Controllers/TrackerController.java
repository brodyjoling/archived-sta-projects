package com.wellcomeupwithsomething.fortniteshoptracker.Controllers;

import com.wellcomeupwithsomething.fortniteshoptracker.API.APIEndpoint;
import com.wellcomeupwithsomething.fortniteshoptracker.API.Cosmetic;
import com.wellcomeupwithsomething.fortniteshoptracker.API.WikiWebCrawler;
import com.wellcomeupwithsomething.fortniteshoptracker.AudioController;
import com.wellcomeupwithsomething.fortniteshoptracker.FSTPane;
import com.wellcomeupwithsomething.fortniteshoptracker.MenuApplication;
import javafx.fxml.FXML;
import javafx.scene.control.Label;
import javafx.scene.control.TextField;

import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.List;
import java.util.stream.Collectors;

public class TrackerController implements ScalingController {

    @FXML
    private void back(){
        MenuApplication.setScene(FSTPane.MAIN_MENU.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Welcome to FST!");
    }

    @FXML
    private TextField cosmetic;

    @FXML
    private Label dateText;

    @FXML
    private Label trackedText;

    public void track() {
        String item = cosmetic.getText();
        List<Cosmetic> listOfCosmetics = APIEndpoint.getAllCosmetics().stream().filter(c -> c.name.equals(item)).toList();

        trackedText.setText(trackedText.getText() + " " + listOfCosmetics.toString());
        System.out.println(listOfCosmetics.toString());

        List<String> dates = WikiWebCrawler.getDates(item.replace(" ", "_")).stream().map(Date::toString).collect(Collectors.toList());

        SimpleDateFormat ogFormat = new SimpleDateFormat("EEE MMM dd HH:mm:ss z yyy");
        SimpleDateFormat formatter = new SimpleDateFormat("MMM dd, yyyy");

        for (int i = 0; i < dates.size(); i++) {
            try {
                Date date = ogFormat.parse(dates.get(i));
                dates.set(i, formatter.format(date));
            } catch (ParseException e) {
                e.printStackTrace();
            }
        }

        for (String date : dates) {
            System.out.println(date);
        }

        dateText.setText("Dates Last In Shop: " + dates.toString());


    }

    @Override
    public void scaleUp() {
        System.out.println("Scaling Tracker");
    }

    @Override
    public void scaleDown() {
        System.out.println("Scaling Tracker");
    }
}
