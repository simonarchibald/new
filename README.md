# An Archaeology of Listening, 2018–2026

Personal Digital Archaeology Project, HIST3000a, Simon Archibald

## Question

How has the material infrastructure through which I listen to music changed since 2018, and how has that shaped my listening?

I originally wanted to look at how my music taste has changed since 2018, from predominantly EDM, rap, and pop to almost entirely classical music. After feedback from Dr. Graham, I decided to focus more on the physical side of listening.

## Sources

- Spotify extended listening history: about 356,000 listening events, October 2016 to November 2026.
- Spotify Account Data: one year of listening history, with no device field.
- Spotify Technical Log: app events from April 2026, most of the useful ones from August.
- YouTube watch history from Google Takeout: May 31 to November 20, 2026.

The raw files contain personal information, so they aren't in this repository. Only counts taken from them are.

## From phone to computer

![Share of music listening hours on phone and computer, 2017 to 2026](PDAP/phone-vs-computer.png)

In 2018 and 2019 about 90% of my music listening was on my phone. It stayed around 70% until 2023. In 2024 this reversed, and in 2025 72% of my music listening was on my Mac. In 2026, up to November 11, the figure was 91%.

## The devices

- iPhone 4S: 2016 to September 2017
- Windows PC: 2016 to 2018
- Huawei P10: September 2017 to September 2020
- Intel Mac: 2018 to May 2022
- Apple Silicon Mac: from May 2022 (the 2026 Technical Log names it as a MacBook Air, M1, 2020)
- iPhone SE (2nd generation): September 2020 to August 2026
- iPhone 16e: from August 2026

These are the dates on which each device appears in Spotify's records, not necessarily the dates on which I bought it or stopped using it. After October 14, 2022, the listening history only records "ios" or "osx", so the later models come from the Technical Log.

## How I listened

In 2018, 93% of plays were on shuffle and 62% were offline downloads. By 2025 shuffle was down to about 40% and offline listening was at 0%. The share of plays that ran to the end of the track went from 14% in 2018 to 54% in 2025.

This suggests I went from skipping through downloaded songs on my phone to playing whole pieces on my computer. The move to the computer came in the same years as my move to classical music, and in 2025 I listened to about 1,190 hours of Bach. The data show these changes happening together, but they don't show that one caused the other.

## Headphones and speakers

The listening history says nothing about headphones or speakers. The Technical Log does, but only for a few months. From August 20 to November 16, 2026, it records these outputs ([counts](PDAP/data/audio-outputs-2026.csv)):

- MacBook Air, "External Headphones" (Apple wired earbuds in the headphone jack): 1,703
- iPhone, EarPods: 496
- iPhone speaker: 175
- iPhone over Bluetooth to "Ioniq 5" (the car): 54
- MacBook Air speakers: 11

In these months I listened mostly through wired earbuds. For 2018 to 2025 I have no record of this kind.

## What Spotify does not see

I now rarely use the Spotify app, and have begun mostly using the web player or YouTube instead. The web player doesn't record the device model or the headphones, and the YouTube history has no device and no length of viewing ([monthly counts](PDAP/data/youtube-spotify-monthly.csv)). In November 2026 I had more music entries on YouTube (252, to the 20th) than plays on Spotify (144, to the 18th), although the two aren't counted in the same way.

## What this shows

The data let me follow the phones and computers much better than the things closest to my ears. What can be known about my listening depends on what each company chose to record, and some of it was recorded for Spotify's own systems, such as advertising inferences and playback predictions. Hacıgüzeller asks whether more maps mean more knowledge (2024, p. 81). Some 356,000 rows told me a great deal about devices and very little about attention, since a track that plays to the end doesn't show that I was listening to it.

## More

- [paradata.md](PDAP/paradata.md): how the data were collected and processed, with choices and problems
- [PDAP-update.md](PDAP/PDAP-update.md): dated notes as the project developed
- [personaldata.md](personaldata.md): the first version of the idea

