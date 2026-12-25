
VIDEO_SOURCES = [

    {
        "name": "Marques Brownlee",
        "channel_id": "UCBJycsmduvYEL83R_U4JriQ",
        "region": "global",
        "category": "gadgets"
    },

    {
        "name": "NASA",
        "channel_id": "UCLA_DiR1FfKNvjuUpBHmylQ",
        "region": "global",
        "category": "space-technology"
    },

    {
        "name": "Google",
        "channel_id": "UCK8sQmJBp8GCxrOtXWBpyEA",
        "region": "global",
        "category": "technology"
    },

    {
        "name": "Technical Guruji",
        "channel_id": "UCOhHO2ICt0ti9KAh-QHvttQ",
        "region": "india",
        "category": "gadgets"
    },

    {
        "name": "ISRO",
        "channel_id": "UCw5hEVOTfz_AfzsNFWyNlNg",
        "region": "india",
        "category": "space-technology"
    }

]


def get_video_feed_url(channel_id):

    return (
        "https://www.youtube.com/feeds/videos.xml"
        f"?channel_id={channel_id}"
    )
