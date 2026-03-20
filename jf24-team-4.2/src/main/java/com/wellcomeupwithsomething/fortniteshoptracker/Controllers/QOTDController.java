package com.wellcomeupwithsomething.fortniteshoptracker.Controllers;

import java.io.IOException;
import java.util.Arrays;
import java.util.List;

import com.wellcomeupwithsomething.fortniteshoptracker.AudioController;
import com.wellcomeupwithsomething.fortniteshoptracker.FSTPane;
import com.wellcomeupwithsomething.fortniteshoptracker.MenuApplication;
import javafx.fxml.FXML;

public class QOTDController implements ScalingController {
    List<String> quotes = Arrays.asList("The bigger the circle, the more enemies.",
    "Keep calm and build on.","Loot, shoot, repeat.","Build, battle, and be the best.",
    "Legends never die, they respawn.","Fortnite is not just a game, it's a lifestyle.",
    "Even when your builds get shot down, you can still place a launch pad.",
    "A rift is a quick way to get to your highest but it'll always be temporary.",
    "Some people land on high ground, while others have to build up.",
    "Education is important, but Fortnite is importanter.",
    "The strongest players always have scars.",
    "Just because your in the storm, doesn't mean the game's over.",
    "The best players always have a plan.",
    "There's plenty of floppers in the sea.",
    "They spectate only when you're winning.",
    "If the door is open, it's already been looted.",
    "No matter how costly your skins are, everyone can get a Victory Royale.",
    "Imagine if Ninja got a got a lowwwwwwwwwwwwwww taper fade.",
    "The more you camp, the worst you get.",
    "Be like a Fortnite rare item. Not everyone can play with you.",
    "You can change the skin from the outside, but it’s the same player inside.",
    "They spectate only when you’re winning.",
    "Don’t treat her like a rare item if she treats you like a gray pistol. Stay woke kings!",
    "Don’t get carried away, even the winners are dragged back to the lobby.",
    "When your circle gets smaller, it means you’re winning.");

    @FXML
    private javafx.scene.control.Label quoteLabel;

    @FXML
    public void displayQuote() {
        quoteLabel.setText("Quote of the day: \n" + quotes.get((int) (Math.random() * quotes.size())));
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
    }

    @FXML
    private void back() throws IOException{
        MenuApplication.setScene(FSTPane.MAIN_MENU.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Welcome to FST!");
    }

    @Override
    public void scaleUp() {
        System.out.println("Scaling QOTD");
    }

    @Override
    public void scaleDown() {
        System.out.println("Scaling QOTD");
    }
}
