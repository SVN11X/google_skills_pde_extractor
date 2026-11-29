# Beam Notebooks

- Module: Serverless Data Processing with Dataflow: Develop Pipelines (`course_templates_229`)
- Submodule: `video_607663` (kind: `video`, order: 55)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/229/video/607663, https://www.youtube.com/watch?v=lR4iLBWzh84

## [page] Beam Notebooks - Beam Notebooks | Google Skills
Source: https://www.skills.google/paths/16/course_templates/229/video/607663
ID: `4534c2a1500291dd` | Provenance: `extracted_page`

# Beam Notebooks - Beam Notebooks | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/229/video/607663

Previous

Mark as completed
Next

## [video_transcript] Video lR4iLBWzh84
Source: https://www.youtube.com/watch?v=lR4iLBWzh84
Time: 0.56-121.2s | https://www.youtube.com/watch?v=lR4iLBWzh84&t=0s
ID: `3d5cbbe7c07929a8` | Provenance: `whisper_hq`

Hi, my name is Reza Rokni and I'm a Google Cloud Developer Advocate for Google Cloud Dataflow and today as we can see on the agenda we're going to be looking at Beam Notebooks and running them on the Dataflow service. If we think about the way that we would normally develop a Apache Beam pipeline, the SDK allows us to declaratively describe the pipeline that we would like the service to run as we can see in this example here with the store sales and the online sales which comes and describes a direct-to-day cyclic graph of computation, a DAG. Once we've done this, we actually submit it to the service, and the service goes ahead and runs that pipeline for us. This is fantastic for production use cases because it allows the runner to be able to do fancy optimizations like data flow fusion, where it can collapse stages together and make it very efficient for the processing that's going to happen. however it's not the best experience when you're first developing your pipeline because we often get into this write submit job read waiting for logs waiting for print statements this is especially true when we're still exploring our data where we would not only like access to the data as we process it but access to the data as our transforms are transforming that data now with apache beam we do have the interactive runner that's available and the interactive runner allows us to be able to get access to the pipeline so specifically it gives us access to the intermediate results that are available from our transformations allowing us to do exploration and the next stages of our development importantly as you would expect with apache beam the interactive runner also works with batch and stream sources so we no longer have to mock out

## [video_transcript] Video lR4iLBWzh84
Source: https://www.youtube.com/watch?v=lR4iLBWzh84
Time: 121.2-232.04s | https://www.youtube.com/watch?v=lR4iLBWzh84&t=121s
ID: `0ea4ff70a73cd3f4` | Provenance: `whisper_hq`

our objects as we're doing our development we can actually when needed run directly against the the real data even if that source is unbounded and and in stream so um going on to the uh you know how we get to run this we'll look at the the beam notebooks and um on this slide you actually see the various steps we need to take with the data flow service ui to be able to set up a notebook environment so we start the data flow notebooks that gives us access to creating new instances and the nice thing there is that once a new instance has been created which is the host for our notebooks all the libraries and things that we need for be more ready in place so we can immediately start doing our development the notebooks environment also comes with some ready-made examples which are great for exploration and learning but also very useful for code snippets specifically we'll talk a little bit more about one of the examples the word count example and we won't reproduce it completely in in this session that's for you to hopefully do once you start exploring the notebooks directly but just to take a few snippets and some of the options that will be available when you do start making use of the notebooks so in this slide we can actually see some of the transformations in that word count example first we need to read from our unbounded source which we do with read from PubSub this puts it into the words P collection we then apply a fixed window to those elements a fixed window of 10 seconds this puts it into the window words P collection and finally we do a count now if we were doing this without the interactive runner at this point we'd have the fourth transform we'd do some logging or turn it convert it to a sync where we can then look at the data but because we are using

## [video_transcript] Video lR4iLBWzh84
Source: https://www.youtube.com/watch?v=lR4iLBWzh84
Time: 232.04-351.32s | https://www.youtube.com/watch?v=lR4iLBWzh84&t=232s
ID: `e542b50b37590f51` | Provenance: `whisper_hq`

the interactive runner we can access intermediate results however we do need a way to tell the system when to stop reading from this unbounded source of information and the way that we do that is with a couple of options from the interactive runner which is the ib options either recording duration to be said or recording size limit. The duration gives a fixed amount of time for the interactive runner to record data and the recording size limit gives us a fixed amount of bytes to read. The latter is very useful when you're working with a real stream of information where you might have a very large volume of data and you don't want all of that to be put into your notebook as you're doing the experimentation. The other important factor is that we have the option to actually reuse the stream of information that we've gathered or to get fresh data. So the reuse is useful because then as we're exploring data and manipulating it, we're working with the same data set. In terms of looking at those p-collections and looking at that intermediate result ib.show allows us to visually see the information as we can see in this slide example here the option include window info will also give us some extra metadata about each element for example the event time and the window that that data belongs to visualization is obviously very useful but we also then want to be able to use this data and manipulate it directly within our code and for that we can use ib collect which allows us to then output this into a pandas data frame which then we can do our manipulation against if we wanted to actually do further visualization of data with graphs etc the notebook comes in built with a feature via ib.show which is to set visualize data to true this gives us access to

## [video_transcript] Video lR4iLBWzh84
Source: https://www.youtube.com/watch?v=lR4iLBWzh84
Time: 351.32-426.92s | https://www.youtube.com/watch?v=lR4iLBWzh84&t=351s
ID: `a8afaa6098ad45a9` | Provenance: `whisper_hq`

the the ui that you're seeing here and you can do various visual exploration of of the information with these core primitives we can now start getting out of that right submit to service life cycle when we are dealing with our data but obviously once we complete our development we then want to be able to submit the the the job to the service and we want to do that with as little as code as possible so finally in terms of going from development to production um there's very little we actually need to do with the code because at the end of the day we're just writing uh beam sdk code for this whole process we just need to enable uh running on the service by importing the data flow runner by providing options through pipeline options for example the project and the the staging directory etc and then we just do a runner done run pipeline which will submit that job to the service so hopefully with this you've had a nice overview of um what will be available when we when you start working with the notebooks and thank you

