package com.wellcomeupwithsomething.fortniteshoptracker;

import javax.sound.sampled.*;
import java.io.File;
import java.io.IOException;

public class AudioController {

    /**
     * Plays an audio file from the given file path
     * Ends the audio clip when it finishes playing
     * @param filePath The file path of the audio file to play
     */
    public static void playAudio(String filePath, boolean loop, float volume) {
        try {
            File audioFile = new File(filePath); // New file object to represent the audio file path
            AudioInputStream audioStream = AudioSystem.getAudioInputStream(audioFile); // Get the audio input stream from the file
            Clip clip = AudioSystem.getClip(); // Get a new clip object to play the audio
            clip.open(audioStream); // Open the audio clip and load it
            
            // Add a listener to close the clip when it finishes playing
            clip.addLineListener(event -> {
                if (event.getType() == LineEvent.Type.STOP) {
                    clip.close();
                }
            });

                        // Set the volume
            FloatControl volumeControl = (FloatControl) clip.getControl(FloatControl.Type.MASTER_GAIN);
            volumeControl.setValue(volume); // volume is a float value in decibels

            if (loop) {
                clip.loop(Clip.LOOP_CONTINUOUSLY); // Loop the audio
            }
            clip.start(); // Start playing the audio
        } catch (UnsupportedAudioFileException | IOException | LineUnavailableException e) { // Catch any exceptions that occur
            System.out.println("Error playing audio: " + e.getMessage());
        }
    }
}
