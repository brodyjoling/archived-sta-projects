package com.wellcomeupwithsomething.fortniteshoptracker;

import com.wellcomeupwithsomething.fortniteshoptracker.API.APIEndpoint;
import com.wellcomeupwithsomething.fortniteshoptracker.API.WikiWebCrawler;
import com.wellcomeupwithsomething.fortniteshoptracker.API.APIEndpoint;
import com.wellcomeupwithsomething.fortniteshoptracker.API.WikiWebCrawler;
import com.wellcomeupwithsomething.fortniteshoptracker.Controllers.LoadingController;
import com.wellcomeupwithsomething.fortniteshoptracker.Controllers.ScalingController;
import javafx.application.Application;
import javafx.fxml.FXMLLoader;
import javafx.geometry.Rectangle2D;
import javafx.scene.Scene;
import javafx.stage.Screen;
import javafx.stage.Stage;

import java.io.IOException;

public class MenuApplication extends Application {
    private static MenuApplication instance;

    private Stage stage;
    @Override
    public void start(Stage stage) throws IOException {
        
        APIEndpoint.getAllCosmetics();
        FSTPane.loadScenes();
        instance = this;
        this.stage=stage;
        FXMLLoader fxmlLoader = new FXMLLoader(MenuApplication.class.getResource("menu-view.fxml"));
        Scene scene = new Scene(fxmlLoader.load(), 600, 400);

        // if we don't add this the first scene loaded will never scale
        scene.setUserData(fxmlLoader.getController());

        stage.setTitle("Welcome to FST!");
        stage.setScene(scene);

        // Add Listener to see if maximized
        stage.maximizedProperty().addListener((obs, oldValue, newValue) -> {
            Scene currentScene = stage.getScene();
            if (currentScene != null) {
                Object controller = currentScene.getUserData();
                if (controller instanceof ScalingController) {
                    if (newValue) {
                        ((ScalingController) controller).scaleUp();
                    } else{
                        ((ScalingController) controller).scaleDown();
                    }
                }
            }
        });

        stage.show();
        AudioController.playAudio("src\\main\\resources\\audio files\\01 - Login Screen.wav", true, -10);

    }

    public static void setStageName(String name) {
        instance.stage.setTitle(name);
    }

    public static void setScene(Scene scene){
        Stage stage = instance.stage;
        boolean maximized = stage.isMaximized();

        stage.setScene(scene);

        Object controller = scene.getUserData();

        // If the controller we are loading has ScalingController we want to scale it pretty much
        if (controller instanceof ScalingController) {
            // Casts Object to ScalingController then overrides the scale methods
            if (maximized) {
                ((ScalingController) controller).scaleUp();
            } else {
                ((ScalingController) controller).scaleDown();
            }
        }

        // Force Fullscreen haha haha
        if (maximized) {
            Rectangle2D bounds = Screen.getPrimary().getVisualBounds();
//            stage.setX(bounds.getMinX());
//            stage.setY(bounds.getMinY());
            stage.setWidth(bounds.getWidth());
            stage.setHeight(bounds.getHeight());
            stage.setMaximized(true);
        }
    }

    public static Stage getStage() {
        return instance.stage;
    }

    public static void main(String[] args) {
        launch();
    }
}