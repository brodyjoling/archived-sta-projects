package com.wellcomeupwithsomething.fortniteshoptracker.Controllers.chancecontrollers;

import java.io.IOException;

import javafx.animation.PauseTransition;
import javafx.animation.ScaleTransition;
import javafx.scene.image.Image;
import org.jsoup.internal.FieldsAreNonnullByDefault;

import com.wellcomeupwithsomething.fortniteshoptracker.Controllers.ScalingController;
import com.wellcomeupwithsomething.fortniteshoptracker.AudioController;
import com.wellcomeupwithsomething.fortniteshoptracker.FSTPane;
import com.wellcomeupwithsomething.fortniteshoptracker.MenuApplication;

import javafx.animation.AnimationTimer;
import javafx.animation.RotateTransition;
import javafx.fxml.FXML;
import javafx.scene.control.Button;
import javafx.scene.control.Label;
import javafx.scene.image.ImageView;
import javafx.util.Duration;

public class GiftBoxOpener implements ScalingController {

    @FXML
    private void gotoChance() throws IOException {
        MenuApplication.setScene(FSTPane.CHANCE.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Chance Based Fun");
    }

    @FXML
    private Label coinCounter;

    @FXML
    private Button openButton;

    @FXML
    private ImageView giftBox;

    @FXML
    private ImageView backButton;

    private static GiftBoxOpener instance;

    public GiftBoxOpener() {
        instance = this;
    }

    // I would make it random but instead you just cant win
    Image image = new Image(getClass().getResource("/images/giftboxitems/fortnitegrenade.png").toExternalForm());

    Image giftBoxImage = new Image(getClass().getResource("/images/fortnitegiftbox.png").toExternalForm());

    private boolean opening = false;

    public void open() {
        if (!opening && Chance.getFstCoins() >= 3) {
            Chance.setFstCoins(Chance.getFstCoins() - 3);
            setCoinCounter();

            opening = true;

            PauseTransition pause = new PauseTransition(Duration.seconds(2.5));

            ScaleTransition scaleTransition = new ScaleTransition(Duration.seconds(3), giftBox);
            scaleTransition.setToX(1);
            scaleTransition.setToY(1);

            scaleTransition.setOnFinished(event -> {
               System.out.println("Opened");
                giftBox.setImage(image);
                giftBox.setScaleX(0.5);
                giftBox.setScaleY(0.5);

                pause.play();
            });

            pause.setOnFinished(event -> {
                giftBox.setScaleX(0.75);
                giftBox.setScaleY(0.75);
                giftBox.setImage(giftBoxImage);
                opening = false;
            });

            scaleTransition.play();
            AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);


            //scaleTransition.setOnFinished(event -> pause.play());

            System.out.println("Opening");

        }
    }

    public static void setCoinCounter() {
        instance.coinCounter.setText("x" + Chance.getFstCoins());
    }

    @Override
    public void scaleUp() {
        backButton.setFitHeight(300);
        backButton.setFitWidth(300);
    }

    @Override
    public void scaleDown() {
        backButton.setFitHeight(200);
        backButton.setFitWidth(200);
    }
}
