package com.wellcomeupwithsomething.fortniteshoptracker;

import com.wellcomeupwithsomething.fortniteshoptracker.Controllers.LoadingController;
import javafx.fxml.FXMLLoader;
import javafx.scene.Scene;

import java.io.IOException;
import java.util.HashMap;
import java.util.Map;
import java.util.Objects;

public enum FSTPane {
    MAIN_MENU("menu-view.fxml"),
    RISKY_REELS("risky-view.fxml"),
    QOTD("FSTQOTD.fxml"),
    TRACKER("tracker-view.fxml"),

    // Chance
    CHANCE("chance-view.fxml"),
    GLIDERGAME("chance-games/glidergame-view.fxml"),
    BUSHFRENZY("chance-games/bushfrenzy-view.fxml"),
    GIFTBOXOPENER("chance-games/giftboxopener-view.fxml"),
    MATSUPGRADER("chance-games/matsupgrader-view.fxml"),
    LOOTLOADOUT("chance-games/lootloadout-view.fxml");

    private static Map<FSTPane, Scene> mappedScenes = new HashMap<>();

    private String fxml;

    FSTPane(String fxml){
        this.fxml=fxml;
    }

    public Scene get(){
        return mappedScenes.get(this);
    }

    public static void loadScenes(){
        try {
            for (FSTPane pane : FSTPane.values()) {
                FXMLLoader loader = new FXMLLoader(MenuApplication.class.getResource(pane.fxml));
                Scene scene = new Scene(loader.load(),600,400);

                Object controller = loader.getController();

                // Attach controller to userdata because gpt commanded it.
                // but really we do this so we know what controller we at
                scene.setUserData(controller);

                if(LoadingController.class.isAssignableFrom(controller.getClass())){
                    ((LoadingController) controller).load();
                }

                mappedScenes.put(pane,scene);
            }
        }catch(IOException e){
            throw new RuntimeException(e);
        }
    }
}
