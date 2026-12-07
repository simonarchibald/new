# An Archaeology of My Listening, 2017–2026

Personal Digital Archaeology Project\
Simon Archibald\
HIST3000a\
Dr. Shawn Graham\
December 7, 2026

## Question

How has the material infrastructure through which I listen to music changed since 2017, and how has that shaped my listening?

I originally wanted to look at how my taste in music had changed, from predominantly EDM, rap, and pop to almost entirely classical music. After feedback from Dr. Graham, I decided to focus more on the physical side of listening.

## Sources

- Spotify extended listening history: about 356,000 listening events, October 2016 to November 2026.
- Spotify Account Data: one year of listening history, with no device field.
- Spotify Technical Log: app events from April 2026, most of the useful ones from August.
- YouTube watch history from Google Takeout: May 31 to November 20, 2026.

The export begins in October 2016, but 2016 has only about 6 hours of listening, so I begin in 2017.

## Listening Data

![Share of music listening hours on phone and computer, 2017 to 2026](PDAP/phone-vs-computer.png)
*Share of my music listening hours on phone and on computer, by year, excluding podcasts.*

In 2017 about 85% of my music listening was on my phone, and in 2018 and 2019 about 90%. It stayed around 70% until 2023. In 2024 this reversed, and in 2025 72% of my music listening was on my Mac. In 2026, up to November 11, the figure was 91%.

## Devices

- iPhone 4S: 2016 to September 2017
- Windows PC: 2016 to 2018
- Huawei P10: September 2017 to September 2020
- Intel Mac: 2018 to May 2022
- Apple Silicon Mac: from May 2022 (the 2026 Technical Log names it as a MacBook Air, M1, 2020)
- iPhone SE (2nd generation): September 2020 to August 2026
- iPhone 16e: from August 2026

These are the dates on which each device appears in Spotify's records, not necessarily the dates on which I bought it or stopped using it. After October 14, 2022, the listening history only records "ios" or "osx", so the later models come from the Technical Log.

## How My Listening Changed

In 2017, 35% of plays were offline downloads; the share rose to 62% in 2018 and fell to 0% by 2025. Shuffle, on for 93% of plays in 2018, was down to about 40% by 2025. The share of plays that ran to the end of the track went from 7% in 2017 to 54% in 2025.

This suggests I went from skipping through downloaded songs on my phone to playing whole pieces on my computer. The move to the computer came in the same years as my move to classical music, and in 2025 I listened to about 1,190 hours of Bach. The data show these changes happening together, but they do not show that one caused the other.

## Headphones and Speakers

The listening history says nothing about headphones or speakers. The Technical Log does, but only for a few months. From August 20 to November 16, 2026, it records these outputs ([counts](PDAP/audio-outputs-2026.csv)):

- MacBook Air, "External Headphones" (Apple wired earbuds in the headphone jack): 1,703
- iPhone, EarPods: 496
- iPhone speaker: 175
- iPhone over Bluetooth to "Ioniq 5" (the car): 54
- MacBook Air speakers: 11

In these months I listened mostly through wired earbuds. For 2017 to 2025 I have no record of this kind.

## What Was Not Recorded

Since late October I have rarely used the Spotify app on my MacBook and have listened mostly through Spotify's web player or on YouTube. The web player does not record the device model or the headphones, so the MacBook disappears from the Technical Log after October 24, although I did not stop listening on it. Safari even reports my M1 MacBook as an "Intel Mac OS X 10_15_7". The YouTube history records even less, with no device and no length of viewing. In November 2026 I had more music entries on YouTube (252, to the 20th) than plays on Spotify (144, to the 18th) ([monthly counts](PDAP/youtube-spotify-monthly.csv)), although the two are not counted in the same way: Spotify records a play even if I skipped the track after a few seconds, while YouTube records a video once, however long I watched it.

## Conclusion

Archaeologists have always known people through the objects that happened to survive them, however fragmented, and sometimes without knowing why they were made. In the Week 8 lecture Dr. Graham suggested that generative AI could be studied archaeologically, as "layers of dead data, pattern detection throughout." My export has the same structure. Underlying it are ten years of my listening history, and over them are Spotify's own systems, which organize my activity into categories useful to its business. What the records showed me was therefore less a history of how I engaged with the music than a history of the inputs I made in the software. Like shards of pottery from successive strata in Crete or Mycenae, which can show when a style changed without explaining it, my data told me when my listening changed, but not why.

## More

- [paradata.md](PDAP/paradata.md): how the data were collected and processed, with choices and problems
- [PDAP-update.md](PDAP/PDAP-update.md): dated notes as the project developed
- [personaldata.md](personaldata.md): the first version of the idea

