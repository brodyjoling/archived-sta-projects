package com.wellcomeupwithsomething.fortniteshoptracker.Controllers.chancecontrollers;

import com.wellcomeupwithsomething.fortniteshoptracker.Controllers.ScalingController;
import javafx.scene.control.Button;
import javafx.scene.control.Label;
import javafx.scene.image.Image;
import javafx.scene.input.MouseEvent;
import java.io.IOException;
import java.util.ArrayList;

import com.wellcomeupwithsomething.fortniteshoptracker.AudioController;
import com.wellcomeupwithsomething.fortniteshoptracker.FSTPane;
import com.wellcomeupwithsomething.fortniteshoptracker.MenuApplication;

import javafx.fxml.FXML;
import javafx.scene.image.ImageView;
import javafx.scene.layout.GridPane;
import javafx.stage.Stage;

public class BushFrenzy implements ScalingController {

    @FXML
    private GridPane bushGrid;

    @FXML
    private ImageView plusButton;

    @FXML
    private ImageView minusButton;

    @FXML
    private Label bushCounter;

    @FXML
    private Button startButton;

    @FXML
    private Label coinCounter;

    @FXML
    private ImageView backButton;

    @FXML
    private Label betCounter;

    @FXML
    private void handleBushSearch(MouseEvent event) {
        
        ImageView bushSearched = (ImageView) event.getSource();

        if (gameStarted) {
            if (fakeBushes.contains(bushSearched.getId())) {
                bushSearched.setImage(badSearchImage);
                gameStarted = false;
                startButton.setText("Start");

                System.out.println("Game Over. You clicked bush: " + bushSearched.getId());
                AudioController.playAudio("src\\main\\resources\\audio files\\game-over-26662.wav", false, 0);
            }

            // if it is safe bush
            else {
                if (!bushesClicked.contains(bushSearched.getId())) {
                    AudioController.playAudio("src\\main\\resources\\audio files\\086374_shaken-bush-40116.wav", false, 0);
                    bushSearched.setImage(goodSearchImage);
                    bushesClicked.add(bushSearched.getId());
                    money +=  bet * (double) numFakeBush/50.0;
                    startButton.setText("Cashout: " + (money + bet));
                }
            }
        }
    }

    @FXML
    private void gotoChance() throws IOException {
        MenuApplication.setScene(FSTPane.CHANCE.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Chance Based Fun");
    }

    private static BushFrenzy instance;

    public BushFrenzy() {
        instance = this;
    }

    Image goodSearchImage = new Image(getClass().getResource("/images/fortnitedefault.jpg").toExternalForm());
    Image badSearchImage = new Image(getClass().getResource("/images/fortnitedefaultGuy.jpg").toExternalForm());
    Image bushImage = new Image(getClass().getResource("/images/fortnitebush.png").toExternalForm());

    private ArrayList<String> bushesClicked = new ArrayList<>();

    private boolean gameStarted = false;

    private int numFakeBush = 5;

    private int bet = 1;

    private double money = 0;

    private ArrayList<String> fakeBushes = new ArrayList<>();

    public void addFakeBush() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);

        if (!gameStarted && numFakeBush < 24) {
            numFakeBush++;
            bushCounter.setText("Fake Bushes: " + numFakeBush);
        }
    }

    public void minusFakeBush() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);

        if (!gameStarted && numFakeBush > 1) {
            numFakeBush--;
            bushCounter.setText("Fake Bushes: " + numFakeBush);
        }
    }

    public void increaseBet() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);

        if (!gameStarted && bet < Chance.getFstCoins()) {
            bet++;
            money = bet;
            betCounter.setText("Bet: " + bet);
        }
    }

    public void decreaseBet() {
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);

        if (!gameStarted && bet > 1) {
            bet--;
            money = bet;
            betCounter.setText("Bet: " + bet);
        }
    }

    public void start(){
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);

        if (!gameStarted && Chance.getFstCoins() >= bet) {
            money = 0;
            setCoinCounter();
            startButton.setText("Cashout: " + bet);
            coinCounter.setText("x" + Chance.getFstCoins());
            reset();
            fakeBushes.clear();

            ArrayList<Integer> numbersUsed = new ArrayList<>();

            for (int i = 0; i < numFakeBush; i++) {
                int num = (int) (1 + Math.random() * 24);
                while (numbersUsed.contains(num)) {
                    num = (int) (1 + Math.random() * 24);
                }
                numbersUsed.add(num);
                fakeBushes.add("bush" + numbersUsed.get(i));
            }

        } else {
            System.out.println("Game ended, you cashout with: " + (money + bet));
            Chance.setFstCoins(Chance.getFstCoins() + (int) Math.round(money) + bet);
            coinCounter.setText("x" + Chance.getFstCoins());
            startButton.setText("Start");
            gameStarted = false;
        }

        for (String fakeBush : fakeBushes) {
            System.out.println(fakeBush);
        }
    }

    public void reset(){
        
        gameStarted = true;

        bushesClicked.clear();

        bushGrid.getChildren().forEach(node -> {
            if (node instanceof ImageView bush) {
                bush.setImage(bushImage);
            }
        });

        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
    }

    public static void setCoinCounter() {
        instance.coinCounter.setText("x" + Chance.getFstCoins());
    }

    @Override
    public void scaleUp() {
        bushGrid.setScaleX(2);
        bushGrid.setScaleY(2);

        backButton.setFitHeight(300);
        backButton.setFitWidth(300);
    }

    @Override
    public void scaleDown() {
        bushGrid.setScaleX(1);
        bushGrid.setScaleY(1);

        backButton.setFitHeight(200);
        backButton.setFitWidth(200);
    }
}
