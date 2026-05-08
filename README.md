# Dynamic Time Wallpaper

It is a simple program to change wallpapers based on the system time.

To run this, you will need to host local server. then open the index.html page on the browser or any wallpaper app/software like wallpaper engine or lively wallpaper or rainmeter.

The file structure is like this :
```
project/
│
├── videos/
│   ├── 001_vid_morning.mp4
│   ├── 002_vid_noon.mp4
│   ├── 003_vid_evening.mp4
│   └── ...
│
├── generate_config.py
├── schedule.json
└── index.html
```

you can change the videos folder by sending the absolute path of the folder containing your videos. 

But be sure to keep the prefix of your videos as '`<sequenceNumber>_vid_`something'. 

Run the `generate_config.py` first. \

In the `schedule.json`
- `dayStart` : time offset according to your location or your preference 
- `fadeDuration` : fading animation time
-  `updateIntervalMs` : time to frequently checking the system/serer time (ms)
- `durationMinutes` : is used to calculate the end time of the video.
- `fit` : defines how the video will be displayed. it is a CSS option.

In index.html, there is a `DEBUG` flag. change it to True to see how responses. 

---

While testing this, I found that Firefox's engine is good with syncing system time and JS. The response was near real-time. 
WHile Chromium based browsers took more than 30 sec to show the response to time change

---

Will populate more things later 😪