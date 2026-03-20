package com.wellcomeupwithsomething.fortniteshoptracker.Controllers;

import com.wellcomeupwithsomething.fortniteshoptracker.AudioController;
import com.wellcomeupwithsomething.fortniteshoptracker.FSTPane;
import com.wellcomeupwithsomething.fortniteshoptracker.MenuApplication;
import javafx.fxml.FXML;
import javafx.fxml.FXMLLoader;
import javafx.geometry.Pos;
import javafx.scene.Parent;
import javafx.scene.Scene;
import javafx.scene.control.Button;
import javafx.scene.image.ImageView;
import javafx.scene.layout.VBox;

import java.io.IOException;

public class MenuController implements ScalingController {
    @FXML
    private ImageView trackerButton;

    @FXML
    private ImageView quoteButton;

    @FXML
    private ImageView riskyButton;

    @FXML
    private ImageView chanceButton;

    @FXML
    private VBox menuVBox;

    @FXML
    private void gotoRisky() throws IOException {
        MenuApplication.setScene(FSTPane.RISKY_REELS.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Risky Reels");
    }

    @FXML
    private void gotoQOTD() throws IOException {
        MenuApplication.setScene(FSTPane.QOTD.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Quote of the Day");
    }

    @FXML
    private void gotoTracker() throws IOException {
        MenuApplication.setScene(FSTPane.TRACKER.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Cosmetic Tracker");
    }

    @FXML
    private void gotoChance() throws IOException {
        MenuApplication.setScene(FSTPane.CHANCE.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Chance Based Fun");
    }

    @Override
    public void scaleUp() {
        System.out.println("Scaling Menu");

        trackerButton.setFitWidth(300);
        trackerButton.setFitHeight(300);

        quoteButton.setFitWidth(300);
        quoteButton.setFitHeight(300);

        riskyButton.setFitWidth(300);
        riskyButton.setFitHeight(300);

        chanceButton.setFitWidth(300);
        chanceButton.setFitHeight(300);

        menuVBox.setAlignment(Pos.CENTER_LEFT);
    }

    @Override
    public void scaleDown() {
        System.out.println("Scaling Menu");

        trackerButton.setFitWidth(200);
        trackerButton.setFitHeight(200);

        quoteButton.setFitWidth(200);
        quoteButton.setFitHeight(200);

        riskyButton.setFitWidth(200);
        riskyButton.setFitHeight(200);

        chanceButton.setFitWidth(200);
        chanceButton.setFitHeight(200);

        menuVBox.setAlignment(Pos.CENTER);

    }

}