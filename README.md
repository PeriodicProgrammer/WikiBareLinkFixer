# WikiBareLinkFixer
When complete will fetch wikipedia bare links and fix them under the wikipedia account PeriodicEditorBot, provided Bot Approval Group approves plan.

## Status
Currently does not make any edits to wikipedia and just logs bare urls.

## Metadata sources
This tool attempts to use official APIs where possible and where not possible uses beautifulsoup4
### DOI
DOI link sources are searched using [Crossref](https://www.crossref.org/)
### PubMed
PubMed articles are searched using [Europe PMC](https://europepmc.org/RestfulWebService)
### Youtube
Uses youtubes oEmbed API to gather video data
### Social Media
#### Bluesky
Uses [Bluesky's API](https://endpoints.bsky.app/#bluesky-app)

## Future plans
1. Increase coverage of other common websites
2. Test accuracy of tool
3. Request approval at BAG
