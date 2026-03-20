package com.wellcomeupwithsomething.fortniteshoptracker.API;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;

import java.net.MalformedURLException;
import java.net.URL;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;

public class Cosmetic {
    public enum Type {
        WRAP,
        BACKPACK,
        BANNER,
        PETCARRIER,
        PET,
        PICKAXE,
        OUTFIT,
        CONTRAIL,
        GLIDER,
        EMOTE,
        EMOJI,
        LOADINGSCREEN,
        MUSIC,
        SHOE,
        AURA,
        SPRAY,
        TOY
    }

    public enum Rarity {
        COMMON,
        UNCOMMON,
        RARE,
        EPIC,
        LEGENDARY,
        ICON,
        SLURP,
        SHADOW,
        DARK,
        LAVA,
        GAMINGLEGENDS,
        MARVEL,
        DC,
        STARWARS,
        FROZEN,
        MYTHIC
    }
    public String fullJson;

    public String id;
    public String name;
    public String description;
    public String unlockRequirements;

    public String series;
    public URL seriesImage;
    public String seriesColors;

    public Type type;
    public Rarity rarity;

    public String set;

    public String introductionChapter;
    public String introductionSeason;

    public URL smallIcon;
    public URL featuredIcon;
    public URL icon;
    public URL legoImage;
    public URL beanImage;

    public String variants; //Make this a class
    public List<Date> previousDates;

    Cosmetic(JsonElement element) {
        JsonObject json = element.getAsJsonObject();

        fullJson = json.toString();

        id = json.get("id").getAsString();
        name = json.get("name").getAsString();
        description = json.get("description").getAsString();
        unlockRequirements = getOpt("unlockRequirements",json);

        if(json.has("series")){
            JsonObject seriesJson = json.getAsJsonObject("series");
            series = getOpt("value",seriesJson);
            seriesImage = urlCatch(getOpt("string",seriesJson));
            seriesColors = getOpt("string",seriesJson);
        }

        try {
            type = Type.valueOf(json.getAsJsonObject("type").get("value").getAsString().toUpperCase());
            rarity = Rarity.valueOf(json.getAsJsonObject("rarity").get("value").getAsString().toUpperCase());
        } catch (IllegalArgumentException e) {
            throw new RuntimeException(e);
        }

        if (json.has("set"))
            set = json.getAsJsonObject("set").get("value").getAsString();

        if (json.has("introduction")) {
            JsonObject introductions = json.getAsJsonObject("introduction");
            introductionChapter = introductions.get("chapter").getAsString();
            introductionSeason = introductions.get("season").getAsString();
        }

        JsonObject images = json.getAsJsonObject("images");

        smallIcon = urlCatch(getOpt("smallIcon",images));
        icon = urlCatch(getOpt("icon",images));
        featuredIcon = urlCatch(getOpt("featured",images));

        if(images.has("lego"))
            legoImage = urlCatch(getOpt("large",images.getAsJsonObject("lego")));
        if(images.has("bean"))
            beanImage = urlCatch(getOpt("large",images.getAsJsonObject("bean")));

        variants = getOpt("variants",json);
    }

    public URL urlCatch(String s) {
        try {
            return new URL(s);
        } catch (MalformedURLException e) {
            return null;
        }
    }

    public List<Date> getPreviousDates() {
        if(previousDates==null){
            previousDates = WikiWebCrawler.getDates(id);
        }
        return previousDates;
    }

    public String getOpt(String str, JsonObject source) {
        if (source.has(str))
            return source.get(str).toString();
        return "";
    }

    @Override
    public String toString() {
        return name;
    }
}
