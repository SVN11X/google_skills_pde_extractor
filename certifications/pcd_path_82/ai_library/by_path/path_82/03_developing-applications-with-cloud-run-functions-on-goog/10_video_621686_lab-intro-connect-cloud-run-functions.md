# Lab Intro: Connect Cloud Run Functions

- Module: Developing Applications with Cloud Run Functions on Google Cloud (`course_templates_505`)
- Submodule: `video_621686` (kind: `video`, order: 10)
- Chunks: 2 | Kinds: page, video_transcript
- Sources: https://partner.skills.google/paths/82/course_templates/505/video/621686, https://www.youtube.com/watch?v=SUvgmESQ0CM

## [page] Calling and connecting Cloud Run functions - Lab Intro: Connect Cloud Run Functions | Google Skills for Partners
Source: https://partner.skills.google/paths/82/course_templates/505/video/621686
ID: `b67c0de7d1d32513` | Provenance: `extracted_page`

# Calling and connecting Cloud Run functions - Lab Intro: Connect Cloud Run Functions | Google Skills for Partners

Origen: https://partner.skills.google/paths/82/course_templates/505/video/621686

Previous

Mark as completed
Next

## [video_transcript] Video SUvgmESQ0CM
Source: https://www.youtube.com/watch?v=SUvgmESQ0CM
Time: 0.4-70.62s | https://www.youtube.com/watch?v=SUvgmESQ0CM&t=0s
ID: `962bddbc029f6f5f` | Provenance: `whisper_hq`

This is an optional lab that teaches you how to connect Cloud Run functions to resources in a VPC network. In this lab, you create a serverless VPC access connector to connect Cloud Run functions to a memory store for Redis instance and to a VM instance in your VPC network. Memory store is a fully managed in-memory data store service for Redis and Memcached on Google Cloud. You first create a memory store instance for Redis. next you create a serverless vpc access connector a connector enables your cloud run functions to connect to resources in a vpc network then you write and deploy an event driven function that receives a message from a pub sub topic and using the connector stores the message data in the memory store for redis datastore you also write an http function to fetch the message data from the Redis data store using the connector and return the data in an HTTP response. You then create a VM with a simple web server in your network and write an HTTP function to access the web server using the serverless VPC access connector.

