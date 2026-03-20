package com.wellcomeupwithsomething.fortniteshoptracker.Controllers.chancecontrollers;

import java.io.IOException;

import com.wellcomeupwithsomething.fortniteshoptracker.AudioController;
import com.wellcomeupwithsomething.fortniteshoptracker.FSTPane;
import com.wellcomeupwithsomething.fortniteshoptracker.MenuApplication;

import javafx.fxml.FXML;
import javafx.scene.control.Label;

public class LootLoadout {

    @FXML
    private void gotoChance() throws IOException {
        MenuApplication.setScene(FSTPane.CHANCE.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Chance Based Fun");
    }

    @FXML
    private Label coinCounter;


    private static LootLoadout instance;
    
    public LootLoadout() {
    instance = this;
    }

    public static void setCoinCounter() {
    instance.coinCounter.setText("x" + Chance.getFstCoins());
    }
}
