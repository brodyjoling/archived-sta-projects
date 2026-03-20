package com.wellcomeupwithsomething.fortniteshoptracker.Controllers.chancecontrollers;

import com.wellcomeupwithsomething.fortniteshoptracker.Controllers.ScalingController;
import com.wellcomeupwithsomething.fortniteshoptracker.AudioController;
import com.wellcomeupwithsomething.fortniteshoptracker.FSTPane;
import com.wellcomeupwithsomething.fortniteshoptracker.MenuApplication;
import javafx.animation.PauseTransition;
import javafx.animation.RotateTransition;
import javafx.animation.ScaleTransition;
import javafx.fxml.FXML;
import javafx.scene.control.Button;
import javafx.scene.control.Label;
import javafx.scene.image.Image;
import javafx.scene.image.ImageView;
import javafx.util.Duration;

import java.io.IOException;

public class MatsUpgrader {

    @FXML
    private void gotoChance() throws IOException {
        MenuApplication.setScene(FSTPane.CHANCE.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Chance Based Fun");
    }

    @FXML
    private Label coinCounter;

    @FXML
    private ImageView outerCircle;

    @FXML
    private ImageView innerCircle;

    @FXML
    private Label betCounter;

    private static MatsUpgrader instance;

    public MatsUpgrader() {
        instance = this;
    }

    private boolean rolling = false;

    private String mat = "wood";

    private int bet = 1;

    Image woodImage = new Image(getClass().getResource("/images/stormcircleouter-wood.png").toExternalForm());
    Image brickImage = new Image(getClass().getResource("/images/stormcircleouter-brick.png").toExternalForm());
    Image metalImage = new Image(getClass().getResource("/images/stormcircleouter-metal.png").toExternalForm());

    public void roll() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        if (!rolling && Chance.getFstCoins() >= bet) {
            rolling = true;
            Chance.setFstCoins(Chance.getFstCoins() - bet);
            setCoinCounter();
            RotateTransition rotateTransition = new RotateTransition(Duration.seconds(1.75), innerCircle);
            rotateTransition.setByAngle((int) 1800 + Math.random() * 400);
            rotateTransition.setOnFinished(event -> {
                double angle = innerCircle.getRotate() % 360;
                winCondition(angle);
                rolling = false;
            });
            rotateTransition.play();
            System.out.println("Rolling...");

            RotateTransition rotateTransition1 = new RotateTransition(Duration.seconds(1.75), outerCircle);
            rotateTransition1.setByAngle(-1800);

            rotateTransition1.play();
            System.out.println("Rolling...");
        }
    }

    public void winCondition(double angle) {
        switch (mat) {
            case "wood":
                if (angle <= 267 && angle >= 83) {
                    Chance.setFstCoins(Chance.getFstCoins() + (2 * bet));
                    setCoinCounter();
                    AudioController.playAudio("src\\main\\resources\\audio files\\positive_beeps-85504.wav", false, 0);
                } else 
                AudioController.playAudio("C:\\Users\\aiden\\jf24-team-4.2\\src\\main\\resources\\audio files\\n" + //
                "egative_beeps-6008.wav", false, 0);
                System.out.println("wood"); // 267 - 83
                break;
            case "brick":
                if (angle <= 227 && angle >= 133) {
                    Chance.setFstCoins(Chance.getFstCoins() + (3 * bet));
                    setCoinCounter();
                    AudioController.playAudio("src\\main\\resources\\audio files\\positive_beeps-85504.wav", false, 0);

                } else
                AudioController.playAudio("C:\\Users\\aiden\\jf24-team-4.2\\src\\main\\resources\\audio files\\n" + //
                "egative_beeps-6008.wav", false, 0);
                System.out.println("brick"); // 227 - 133
                break;
            case "metal":
                if (angle <= 200 && angle >= 155) {
                    Chance.setFstCoins(Chance.getFstCoins() + (5 * bet));
                    setCoinCounter();
                    AudioController.playAudio("src\\main\\resources\\audio files\\positive_beeps-85504.wav", false, 0);
                } else
                AudioController.playAudio("C:\\Users\\aiden\\jf24-team-4.2\\src\\main\\resources\\audio files\\n" + //
                                        "egative_beeps-6008.wav", false, 0);
                System.out.println("metal"); // 200 - 155
                break;
        }
    }

    public void setWood() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        System.out.println("Setting wood");
        mat = "wood";
        outerCircle.setImage(woodImage);
    }

    public void setBrick() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        System.out.println("Setting brick");
        mat = "brick";
        outerCircle.setImage(brickImage);
    }

    public void setMetal() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        System.out.println("Setting metal");
        mat = "metal";
        outerCircle.setImage(metalImage);
    }

    public void increaseBet() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        if (!rolling && bet < Chance.getFstCoins()) {
            bet++;
            betCounter.setText("Bet: " + bet);
        }
    }

    public void decreaseBet() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        if (!rolling && bet > 1) {
            bet--;
            betCounter.setText("Bet: " + bet);
        }
    }

    public static void setCoinCounter() {
        instance.coinCounter.setText("x" + Chance.getFstCoins());
    }

}
