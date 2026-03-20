package com.wellcomeupwithsomething.fortniteshoptracker.API;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.atomic.AtomicInteger;

public class APIEndpoint {
    private static List<Cosmetic> cosmetics;

    private static final String API = "https://fortnite-api.com/v2/";

    private static final String COSMETIC_QUERY = API+"cosmetics";

    public static List<Cosmetic> getAllCosmetics(){
        if(cosmetics!=null)
            return cosmetics;

        JsonObject results = call(COSMETIC_QUERY);
        List<JsonElement> elements = results.getAsJsonObject("data").getAsJsonArray("br").asList().stream()
                .toList();
        cosmetics = new ArrayList<>();
        ExecutorService executor = Executors.newFixedThreadPool(Runtime.getRuntime().availableProcessors()*2);

        final long startTile = System.currentTimeMillis();

        AtomicInteger atomic = new AtomicInteger(elements.size());

        for(JsonElement e:elements){
            executor.submit(()->{
                Cosmetic c = new Cosmetic(e);
                cosmetics.add(c);
                System.out.println("Added new cosmetic "+c);
                if(atomic.decrementAndGet()==0)
                    System.out.println("Complete Processing, new size "+cosmetics.size()+" done in "+(System.currentTimeMillis()-startTile)+" ms");
            });
        }

        executor.shutdown();

        System.out.println(cosmetics.size());

        return cosmetics;
    }

    private static JsonObject call(String protocol){
        HttpClient client = HttpClient.newHttpClient();

        HttpRequest request = HttpRequest.newBuilder()
                .uri(URI.create(protocol))
                .GET()
                .build();

        try {
            HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
            return JsonParser.parseString(response.body()).getAsJsonObject();
        } catch (IOException | InterruptedException e) {
            throw new RuntimeException(e);
        }
    }
}
