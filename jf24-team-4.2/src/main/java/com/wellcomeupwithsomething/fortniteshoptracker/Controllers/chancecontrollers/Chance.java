package com.wellcomeupwithsomething.fortniteshoptracker.Controllers.chancecontrollers;

import java.awt.*;
import java.io.IOException;

import com.wellcomeupwithsomething.fortniteshoptracker.Controllers.MenuController;
import com.wellcomeupwithsomething.fortniteshoptracker.Controllers.ScalingController;
import com.wellcomeupwithsomething.fortniteshoptracker.AudioController;
import com.wellcomeupwithsomething.fortniteshoptracker.FSTPane;
import com.wellcomeupwithsomething.fortniteshoptracker.MenuApplication;

import javafx.fxml.FXML;
import javafx.geometry.Pos;
import javafx.scene.Parent;
import javafx.scene.Scene;
import javafx.scene.control.Button;
import javafx.scene.image.ImageView;
import javafx.scene.layout.HBox;
import javafx.stage.Stage;

public class Chance implements ScalingController {
    private static int fstCoins = 10; // maybe we can save it at some point

    private static int bet;

    @FXML
    private HBox chanceHBox;

    @FXML
    private ImageView chanceBackButton;

    @FXML
    private void gotoGliderGame() throws IOException {
        MenuApplication.setScene(FSTPane.GLIDERGAME.get());
        GliderGame.setCoinCounter();
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Glider Game");
    }

    @FXML
    private void gotoMain() throws IOException {
        MenuApplication.setScene(FSTPane.MAIN_MENU.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Welcome to FST!");
    }

    @FXML
    private void gotoBushFrenzy() throws IOException {
        MenuApplication.setScene(FSTPane.BUSHFRENZY.get());
        BushFrenzy.setCoinCounter();
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Bush Frenzy");
    
    }

    @FXML
    private void gotoGiftBoxOpener() throws IOException {
        MenuApplication.setScene(FSTPane.GIFTBOXOPENER.get());
        GiftBoxOpener.setCoinCounter();
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Gift Box Opener");
    }

    @FXML
    private void gotoMatsUpgrader() throws IOException {
        MenuApplication.setScene(FSTPane.MATSUPGRADER.get());
        MatsUpgrader.setCoinCounter();
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Mats Upgrader");
    }

    @FXML
    private void gotoLootLoadout() throws IOException {
        MenuApplication.setScene(FSTPane.LOOTLOADOUT.get());
        LootLoadout.setCoinCounter();
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Loot Loadout");
    }

    public static void setFstCoins(int fstCoins) {
        Chance.fstCoins = fstCoins;
    }

    public static int getFstCoins() {
        return fstCoins;
    }

    public static void setBet(int bet) {
        Chance.bet = bet;
    }

    public static int getBet() {
        return bet;
    }


    @Override
    public void scaleUp() {
        System.out.println("Scaling Chance");

        chanceHBox.setScaleY(1.5);
        chanceHBox.setScaleX(1.5);
        chanceHBox.setSpacing(10);

        chanceBackButton.setFitHeight(300);
        chanceBackButton.setFitWidth(300);

    }

    @Override
    public void scaleDown() {
        System.out.println("Scaling Chance");

        chanceHBox.setScaleY(0.75);
        chanceHBox.setScaleX(0.75);
        chanceHBox.setSpacing(0);

        chanceBackButton.setFitWidth(200);
        chanceBackButton.setFitHeight(200);

    }
}
