package com.wellcomeupwithsomething.fortniteshoptracker.Controllers.chancecontrollers;

import java.io.IOException;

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

public class GliderGame implements ScalingController {
    private int[] betArray = {0, 0, 0}; //  for 1, 3, and 5
//    @FXML
//    private Button betOfOne;
//
//    @FXML
//    private Button betOfThree;
//
//    @FXML
//    private Button betOfFive;

    @FXML
    private ImageView spinner;

    @FXML
    private ImageView fstCoin;

    @FXML
    private Label coinCounter;

    @FXML
    private ImageView spinnerPointer;

    @FXML
    private ImageView backButton;

    @FXML
    private void gotoChance() throws IOException {
        MenuApplication.setScene(FSTPane.CHANCE.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Chance Based Fun");
    }

    private boolean spinning = false;

    private static GliderGame instance;

    public GliderGame() {
        instance = this;
    }

    public void spin() {
        if (!spinning) {
            spinning = true;
            RotateTransition rotateTransition = new RotateTransition(Duration.seconds(8 + Math.random() * 3), spinner);
            rotateTransition.setByAngle((int)(5000 + Math.random() * 1000));
            rotateTransition.setOnFinished(event -> {
                double angle = spinner.getRotate() % 360;
                System.out.println("You landed on :" + getNumber(angle) + " angle: " + (angle));
                spinning = false;
            });
            rotateTransition.play();
            System.out.println("Spinning");
        }
    }

    // Wheel goes from 0 -- 180 , -179 -- -0
    private int getNumber(double angle) {
        if (angle <= 220 && angle >= 185) {
            if (betArray[2] > 0) {
                System.out.println("You won!");
                Chance.setFstCoins(Chance.getFstCoins() + (betArray[2] * 5));
                coinCounter.setText("x" + Chance.getFstCoins());
                Chance.setBet(0);
            }
            resetBets();
            return 5;
        } else if ((angle <= 148 && angle >= 112) || (angle <= 76 && angle >= 40) || (angle <= 4 || angle >= 328) || (angle <= 292 && angle >= 257)) {
            if (betArray[1] > 0) {
                System.out.println("You won!");
                Chance.setFstCoins(Chance.getFstCoins() + (betArray[1] * 3));
                coinCounter.setText("x" + Chance.getFstCoins());
                Chance.setBet(0);
            }
            resetBets();

            return 3;
        } else {
            if (betArray[0] > 0) {
                System.out.println("You won!");
                Chance.setFstCoins(Chance.getFstCoins() + (betArray[0] * 2));
                coinCounter.setText("x" + Chance.getFstCoins());
                Chance.setBet(0);
            }
            resetBets();
            return 1;
        }
    }

    public void placeBet1() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        if (Chance.getFstCoins() > 0 && !spinning) {
            Chance.setFstCoins(Chance.getFstCoins() - 1);
            betArray[0] += 1;
            coinCounter.setText("x" + Chance.getFstCoins());
        }
    }

    public void placeBet3() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        if (Chance.getFstCoins() > 0 && !spinning) {
            Chance.setFstCoins(Chance.getFstCoins() - 1);
            betArray[1] += 1;
            coinCounter.setText("x" + Chance.getFstCoins());
        }
    }

    public void placeBet5() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        if (Chance.getFstCoins() > 0 && !spinning) {
            Chance.setFstCoins(Chance.getFstCoins() - 1);
            betArray[2] += 1;
            coinCounter.setText("x" + Chance.getFstCoins());
        }
    }

    private void resetBets() { // Reset all bets to zero 
        for (int i = 0; i < betArray.length; i++) { 
            betArray[i] = 0; 
        }
    }

    public static void setCoinCounter() {
        instance.coinCounter.setText("x"+Chance.getFstCoins());
    }

    @Override
    public void scaleUp() {
    //    fstCoin.setTranslateX(MenuApplication.getStage().getWidth() / 2 - 200);
    //    coinCounter.setTranslateX(coinCounter.getTranslateX() + MenuApplication.getStage().getWidth() / 2);

        spinner.setScaleX(1.5);
        spinner.setScaleY(1.5);

        spinnerPointer.setScaleX(1.5);
        spinnerPointer.setScaleY(1.5);
        spinnerPointer.setTranslateY(-85);

        backButton.setFitHeight(300);
        backButton.setFitWidth(300);
    }

    @Override
    public void scaleDown() {
        fstCoin.setTranslateX(200);
        coinCounter.setTranslateX(200);

        spinner.setScaleX(0.75);
        spinner.setScaleY(0.75);

        spinnerPointer.setScaleX(1);
        spinnerPointer.setScaleY(1);
        spinnerPointer.setTranslateY(0);

        backButton.setFitHeight(200);
        backButton.setFitWidth(200);
    }
}
