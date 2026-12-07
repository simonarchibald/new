Oct 19

**Research Question**

I originally wanted to look at how my music taste has changed since 2018, from mostly EDM, rap, and pop to almost entirely classical music.

After some feedback from Dr. Graham, I decided to focus more on the physical side of listening, rather than just the music itself.

My new research question is:

How has the material infrastructure through which I listen to music changed since 2018, and how has that shaped my listening?

**Data Collection**

My main source of data is my Spotify extended listening history, which contains records of individual listening events going back to 2018.

I also want to try to work out what devices I was using during this period, including phones, computers, headphones, and speakers.

For devices I no longer have, I might be able to find old photographs, receipts, or emails showing when I owned them. Otherwise I will have to rely on my memory.

The problem is that knowing when I owned something doesn't necessarily tell me when or how often I used it to listen to music.

**Data Processing**

I still need to look more closely at the Spotify data to see whether it includes any information about the devices I was using.

If it doesn't, I will have to try to connect the listening records with the information I can find elsewhere.

I will also need to distinguish between dates I can actually verify and dates I'm only estimating from memory.

**Website**

The final project will be presented on a one-page website.

I haven't decided yet how I want to display the information, since I still need to see what data I can collect.

**Problems and Decisions**

The main change I've made so far is moving away from just studying changes in musical taste.

I realized that even though Spotify records what I listened to and when, this doesn't necessarily tell me very much about how I was listening.

For example, I might have played something repeatedly while studying without really paying attention to it. The data would still record those plays in the same way.

Another difficulty will be reconstructing which devices I used over the last eight years. I can probably establish approximately when I owned certain devices, but it will be harder to know how much I actually used them.

I also have listening history outside Spotify, particularly on YouTube and SoundCloud, which won't be included in the dataset.

For now, I need to find out how much information I can recover and what will have to remain uncertain.

November 13

After the Week 7 network exercise, I considered treating my listening as a network of devices and music. If I do this, I will need to mark which connections are recorded in the Spotify data and which are estimated from memory, since the two would otherwise look the same.

November 20

I now have three Spotify exports: the extended listening history (November 14), the standard Account Data, and the Technical Log. The Account Data has only one year of listening history and no device field. The Technical Log only covers about April to November 2026, but it records which headphones, speakers or car each song played through, and it names the exact model of the phone and computer. I am keeping the three separate, since they cover very different periods and record different things.

Some of the data was made for Spotify's own systems (advertising inferences, generated playlists, playback predictions), not as a record of my listening.

I also downloaded my YouTube watch history from Google Takeout. It only covers May 31 to November 20, 2026, and it records the title, channel and time of each video but no device or length of viewing. It also contains everything I watched, not only music, so I decided which videos counted as music by their channel and title. That decision is mine and approximate, and the counts depend on it. As with the Spotify exports, I am only putting monthly counts on GitHub, not the file itself.

I checked the model identifiers against Apple's and EveryMac's lists.


December 4

**How the data were collected**

I used the three data exports Spotify offers (the extended listening history, the account data and the technical log) and my YouTube history from Google Takeout. Having no means of controlling what they record, I could only choose which files to use and how to sort what was in them.

**How the phone and computer chart was made**

The chart comes from a short Python script, phone_vs_computer.py, that reads the JSON files of the extended listening history. The video files were left out (431 events, mostly podcasts), and so were podcast episodes and rows without a track name in the audio files. Rows that appeared in two files where the exports overlapped were counted once. Each event was sorted by its "platform" field: Huawei, iPhone, "ios" and Android count as phone, and everything else (Windows, OS X, "osx" and the web player) counts as computer. Hours were added up for each year from the "ms_played" field, and the chart was drawn with the Matplotlib library. It starts in 2017 because 2016 has only about 6 hours. The yearly hours are in phone-computer-hours.csv.

**Limitations**

Counting hours rather than plays gives long pieces more weight than skipped songs. Since my move to classical music brought longer tracks, this choice strengthens the shift to the computer in later years.

Sorting into only two groups, phone and computer, makes the change easy to see but hides the differences between one phone or computer and another.

The three Spotify exports are kept separate because they cover different periods. The headphone counts from 2026 shouldn't be read back into earlier years.

The YouTube counts depend on my rule for what counts as music, so they are approximate.

Only counts are in this public repository, because the raw files contain personal information. As a result, nobody else can rerun the work from the original data.

**Website**

The one-page website is the README.md at the front of this repository.

December 7

I changed the start of the study from 2018 to 2017. I had chosen 2018 before I downloaded the export, believing that was when my listening history began. The export actually begins in October 2016, but 2016 has only about 6 hours of listening, so 2017 is the first full year. The chart already started in 2017, and the 2017 figures for phone share, offline listening and completed plays had already been calculated. No 2017 figure was calculated for shuffle, so that comparison still starts in 2018.
