# LinkedIn post: my pipeline vs. Spotify Wrapped 2026

Prepared 2026-12-02, the day Wrapped came out. Every number is checked against the Wrapped screens and
this repository's data. Reproduce the comparison with `python scripts/wrapped_compare.py`.

## The post (about 220 words)

The hook compares a one-person project with Spotify, which is worth billions (not millions). Keep the
"we got the same answers" framing and stay away from "my analysis matches a billion dollar company's".
The first is a fact you can show. The second claims more than one comparison proves, and the misses
listed near the end of the post are part of why people will believe the rest.

If you posted the dashboard last month, change "Last month I built my own version" to
"Last month I posted a dashboard I built", and add the old post's link to the first comment.

```
Spotify has a whole data team behind Wrapped. I had Python, pandas and my own listening history. We got the same answers.

Wrapped came out today. Last month I built my own version from my raw listening data, so I checked my work against theirs.

• Top song: Crakkin (The Øne) by Tezzus. Wrapped says 185 streams. My pipeline says 185.
• Top 5 artists: the same five, in the same order (LUCKI, Destroy Lonely, Ken Carson, Pz', Glokk40Spaz).
• The date I first played each of those artists in 2026: 5 for 5, down to the day.
• Minutes listened since Jan 1: Wrapped says 106,189. My data says 106,916. That's within 1%.

The part I'm proudest of is the 30 second rule. Spotify only counts a stream after 30 seconds, so I flagged anything shorter as a skip. If I had counted every play, my rankings would be wrong. Run + Ran shows 152 plays, but only 105 last 30 seconds. Wrapped says 107.

It wasn't perfect. One song is off by 21 plays, my minutes for LUCKI come in about 11% under Wrapped's, and Wrapped covers 9 days my export doesn't. Wrapped also showed things my data can't, like genres and albums.

Full dashboard and code in the comments.

#DataAnalytics #Python #SpotifyWrapped
```

### First comment

```
Live dashboard: https://public.tableau.com/views/Book1_17941744917780/Dashboard1
Process and code: https://github.com/Danorete/spotify-listening-bi
```

## Images, in this order

1. `images/5_wrapped_vs_mine.png` (new, 2160 x 2700, a 4:5 portrait that fills the LinkedIn feed).
2. Your Wrapped "Your top song" screen (Crakkin, 185 times). Your phone screenshot, not in this repo.
3. Your Wrapped "Top songs" list screen. Optional.
4. `images/1_dashboard_overview.png`, so people see the dashboard itself.

Crop the Wrapped screenshots above the phone status bar if you like. They show album art, which is other
people's work, same as the artist photos on the Habits page.

### Alt text for image 1

```
Chart comparing Spotify Wrapped's top 10 songs with my own counts. For each song an orange ring marks the Wrapped stream count and a blue dot marks my count of plays lasting 30 seconds or more; the two sit almost on top of each other. A gray circle further right marks my count of every play including skips. Crakkin (The Øne) by Tezzus is 185 in both. Nine of ten songs are within 2 plays. Hedis Bussin' by Pz' is the exception, 115 versus 94.
```

## Fact sheet

| Fact | Wrapped | My pipeline | Note |
|---|---|---|---|
| Period | Jan 1 to Nov 15, 2026 | Nov 6, 2025 to Nov 6, 2026 | My export ends 9 days before Wrapped's cutoff |
| Minutes listened, 2026 | 106,189 | 106,916 | `daily_summary.csv` from Jan 1. Mine counts all play time, including skips, and the two windows differ, so treat this as "within 1%" and not as exact |
| #1 song streams | 185 | 185 | Crakkin (The Øne): 238 plays, 53 under 30 seconds. Wrapped says you first played it in April, so every play is inside both windows |
| Top 5 artists | LUCKI, Destroy Lonely, Ken Carson, Pz', Glokk40Spaz | Same five, same order, ranked by 2026 plays of 30s+ (2,038, 1,833, 1,775, 1,302, 1,277) | Ranked by minutes instead, Pz' and Glokk40Spaz swap places (2,847 vs 2,909 min). Wrapped ranks artists by its own "listening power" score, not minutes alone |
| First stream in 2026 | Jan 10, Jan 10, Jan 10, Jan 31, Jan 11 | Jan 10, Jan 10, Jan 10, Jan 31, Jan 11 | All 5 match. From `dashboard_artist_date_hour.csv`, first date with a 30s+ play |
| Days listened | 237, 259, 238, 230, 230 | 246, 259, 244, 227, 240 (any play) | Close but not exact, except Destroy Lonely. Don't put this in the post |
| LUCKI minutes | 5,076 | 4,502 | About 11% under. Not explained. Possibly the Nov 7 to 15 window, or Wrapped counting time differently. Unverified |
| Top 4 order | Crakkin, Swagger Jackin, All Of Me, First Date | Same | Ranked by plays of 30 seconds or more |
| Top 10 within 2 plays | | 9 of 10 | Full table in `data/wrapped_vs_mine_top10.csv` |
| Biggest miss | Hedis Bussin' 115 | 94 | Mine has only 113 plays even counting skips. Likely plays between Nov 7 and Nov 15, or a second release of the song listed separately. Not verified |
| Top 20 overlap | | 19 of 20 are also in my top 20 | Only For Nothing (Nine Vicious Vault) ranks lower in mine, at #21 |
| First song of 2026 | Clutch by Ken Carson, Jan 10, 9:55 AM | A Ken Carson play, Jan 10, 9 AM hour, played past 30 seconds | My two earlier 2026 plays (Jan 5 and Jan 9) were both under 30 seconds, and Wrapped ignored them too. The repo holds hourly aggregates only, so the song title is not checkable from it |
| Raw plays mislead | | Run + Ran: 152 plays, 105 of 30s+ (Wrapped 107) | Also Terabithia by Glokk40Spaz: 177 plays would rank #2, but 117 were skips, so it drops out of the top 20 |
| Not in my data | 317 genres, 80 albums (top: NO STYLIST by Destroy Lonely), 29 playlists, 5,799 songs | | The export has no genre or album field. My song count isn't comparable, because my export starts in Nov 2025 |

## Questions people may ask

| Question | Answer |
|---|---|
| Why don't the minutes match exactly? | Different date windows (mine ends Nov 6, Wrapped Nov 15) and I count time spent on skipped plays too. Within 1% anyway. |
| Why didn't you compare albums? | My export has no album field, so it can't. Wrapped also ranks albums by a score of how often and how evenly you played them, not a simple count. |
| Why is one song off by 21? | My export ends Nov 6 and Wrapped runs to Nov 15, so recent plays are missing from mine. It may also be listed under two releases. I didn't confirm which. |
| How did you match Spotify's rule? | Spotify counts a stream at 30 seconds. I flagged shorter plays as skips in `scripts/prep.py` before Wrapped came out, so this was a real test and not a fit after the fact. |
| What would you do next? | Get the next export after Nov 15 and close the window gap. Then check whether Hedis Bussin' lines up. |
