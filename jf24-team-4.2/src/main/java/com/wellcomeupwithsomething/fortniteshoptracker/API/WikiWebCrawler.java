package com.wellcomeupwithsomething.fortniteshoptracker.API;

import org.jsoup.Jsoup;
import org.jsoup.nodes.Document;
import org.jsoup.select.Elements;

import java.io.File;
import java.io.FileWriter;
import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.Collections;
import java.util.Date;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public class WikiWebCrawler {
    private static final SimpleDateFormat FORMATTER = new SimpleDateFormat("MMMM dd yyyy");

    public static List<Date> getDates(String id) {
        HttpClient client = HttpClient.newBuilder()
                .followRedirects(HttpClient.Redirect.NORMAL)
                .build();

        HttpRequest request = HttpRequest.newBuilder()
                .uri(URI.create("https://fortnite.fandom.com/wiki/"+id))
                .GET()
                .build();

        try {
            HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());

            String finalUrl = response.uri().toString();

            if (!finalUrl.equals("https://fortnite.fandom.com/wiki/"+id)) {
                System.out.println("redict " + finalUrl);
            }

            Document document = Jsoup.parse(response.body(), "UTF-8");

            Elements elements = document.select("a[title~=Item Shop History]");

            Pattern p = Pattern.compile("(?<=\">).*(?=</a)");

            List<Date> dates = new java.util.ArrayList<>(elements.stream()
                    .map(e -> matchRegex(p, e.toString()).replaceAll("(?<=[0-9]+)(st|nd|rd|th)", ""))
                    .map(WikiWebCrawler::parseDate)
                    .toList());

            Collections.sort(dates);

            return dates;
        } catch (Exception e) {
            throw new RuntimeException(e);
        }
    }

    private static String matchRegex(Pattern pattern, String group) {
        Matcher matcher = pattern.matcher(group);
        if (matcher.find()) return matcher.group();
        return "";
    }

    private static Date parseDate(String date) {
        try {
            return FORMATTER.parse(date);
        } catch (ParseException e) {
            throw new RuntimeException(e);
        }
    }
}
