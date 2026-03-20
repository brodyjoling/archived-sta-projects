package com.wellcomeupwithsomething.fortniteshoptracker.Controllers;

import java.util.HashMap;

import com.wellcomeupwithsomething.fortniteshoptracker.AudioController;
import com.wellcomeupwithsomething.fortniteshoptracker.FSTPane;
import com.wellcomeupwithsomething.fortniteshoptracker.MenuApplication;
import javafx.fxml.FXML;
import javafx.scene.control.Label;
import javafx.scene.control.Slider;
import javafx.scene.control.TextField;
import javafx.scene.image.ImageView;

public class RiskyController implements LoadingController, ScalingController {
    private static final String[] messages = {
            "Im feeling pretty safe today",
            "I could do something but keep it safe",
            "I could indulge in some slight mischief",
            "Im feeling quite risky today",
            "Im looking to get my blood pressure up",
            "Im looking to get quite angy",
            "Im looking to do something diabolical",
            "Im looking to go through 12 big pots",
            "Im feeling like commiting some war crimes today",
            "I WANT TO LAND AT TILTED TOWERS WITH NO SHEILD!!!"
    };

    @FXML
    private Slider slider;

    @FXML
    private Label riskText;

    @FXML
    private ImageView backButton;

    @FXML
    private TextField RiskyTextField;

    @FXML
    private void back(){
        MenuApplication.setScene(FSTPane.MAIN_MENU.get());
        AudioController.playAudio("src\\main\\resources\\audio files\\click-buttons-ui-menu-sounds-effects-button-7-203601.wav", false, -10);
        MenuApplication.setStageName("Welcome to FST!");
    }

    private HashMap<String, Integer> feelings = new HashMap<String, Integer>() {{
        put("Uninstall Fortnite.", 1);
        put("Leave the game as soon as you hear shooting.", 2);
        put("Camp in a bush all game.", 3);
        put("Hide in the attic in a house.", 4);
        put("Play normally.", 5);
        put("Troll all game.", 6);
        put("Push every team you see.", 7);
        put("CARRY NO HEALING ITEMS!!!", 8);
        put("SOLO QUEUE FOR SQUADS!!!", 9);
        put("LAND IN TILTED TOWERS WITH NO SHIELD!!!", 10);
    }};

    @Override
    public void load() {
        slider.valueProperty().addListener(((observableValue, old, newValue) -> {
            System.out.println("SCROLL");
            int value = ((int) Math.floor((double) newValue));
            riskText.setText(messages[Math.min(9,value)]);
            RiskyTextField.setText(feelings.entrySet().stream().filter(e -> e.getValue() == value).findFirst().get().getKey());

        }));
    }

    @Override
    public void scaleUp() {
        System.out.println("Scaling Risky");

        backButton.setFitWidth(300);
        backButton.setFitHeight(300);
    }

    @Override
    public void scaleDown() {
        System.out.println("Scaling Risky");

        backButton.setFitWidth(200);
        backButton.setFitHeight(200);
    }
}
