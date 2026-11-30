00:00:00 Daniel Chen
The models that you see, like in the notes that I create, some of them say Quan three point eight or three point six. The Quan models are the ones you might have access to if you are in computer science.

00:00:16 Daniel Chen
Because those are models that, as long as they buy the machines, because the machines are also very expensive.

00:00:24 Daniel Chen
I just bought one specifically to do AI work, and it's just like this.

00:00:29 Daniel Chen
My entire summer's paycheck just went into this one thing, so I can play around with it. That's why I very much doubt any other instructor is going to be giving you coin model output because they can't fit that model.

00:00:41 Daniel Chen
They don't have a machine to fit it on.

00:00:44 Daniel Chen
So UBC has that, or some departments have that, and they'll give student access to it. But then again, it still now you're bound by how many students can hit it at the same time

00:00:55 Daniel Chen
Because if you need.

00:00:56 Daniel Chen
Two hundred students hitting it at the same time—you also need almost two hundred machines.

00:01:02 Daniel Chen
Or a little bit less. We do this for DSI one hundred, where there is a server.

00:01:09 Daniel Chen
And we do, this is okay because we're talking about AI stuff, and this is an AI course. But in DSI one hundred, we do have a server where all the students do their work on, almost like CodeSpaces, but a little bit faster.

00:01:20 Daniel Chen
And again, you can buy all the compute that you want.

00:01:25 Daniel Chen
But if you really think about how students work, they work like the five hours before the deadline.

00:01:30 Daniel Chen
So it doesn't matter that we're saying the compute is going to be spread across the week. We still have to account for maximum compute because everyone's working right before the deadline. So if we have any type of AI compute that's open to a classroom

00:01:45 Daniel Chen
We have to have enough machines where we assume everyone is using them at the same time.

00:01:50 Daniel Chen
Which is almost like one machine per student.

00:01:54 Daniel Chen
If you want, this thing to be kind of fast. Even when I'm working on my own machine at home.

00:01:59 Daniel Chen
I can work on two different models.

00:02:02 Daniel Chen
But there's only one GPU. If I do two things at the same time, it does slow down. I would have to buy another machine if I want the same speed. If you're a student, we need a separate machine per student, and if these machines are almost ten thousand Canadian per machine, it's going to be very expensive.

00:02:23 Daniel Chen
For a department or for a school to do, and then like the problem with hardware, you also end up it's like who's going to maintain the hardware? And now you have to hire people to maintain it. Hardware goes obsolete, so then who's going to upgrade it? Or maybe it doesn't get upgraded, and then now it's also like

00:02:38 Daniel Chen
If we have two hundred students in a class, we almost need two hundred mini computers or a big server rack that costs power.

00:02:46 Daniel Chen
And then where is that power coming from?

00:02:49 Daniel Chen
This is the blast radius of AI usage, right? And this just at UBC. It's even how fast this cloud work. How many machines do they have? How many data centers does it take to make sure that everyone using it has the same fast experience? That's why it's a crazy problem right now.

00:03:09 Daniel Chen
And those models are enormous. Can you, as a normal person, fit one of those models? You can fit. One of the nice things that come out of well

00:03:26 Daniel Chen
North America and China have two different approaches to AI.

00:03:29 Daniel Chen
A lot of the open-weight models come out of China, which is nice because Qwen is an open model from China.

00:03:37 Daniel Chen
So I can deploy it locally.

00:03:41 Daniel Chen
But some of the really big Qwen models take five machines just to put the model on. That's fifty thousand dollars just to fit one beefy model. The latest Quan model requires at least three of them just to fit one model.

00:04:01 Daniel Chen
And yes, some of the AI departments in computer science, if you're doing AI research, that's part of your research budget. Here's fifty thousand dollars just so I can have a computer to do work.

00:04:12 Daniel Chen
And that's just using it. That's not training. It is very expensive.

00:04:18 Daniel Chen
Which is why don't expect UBC to be giving you tokens for this.

00:04:27 Daniel Chen
This is the first time we're running this class and we're using Code Spaces to give you exposure to the frontier models. But again, I have no idea.

00:04:42 Daniel Chen
I'm already glad that CodeSpaces is working for the four months that this class is running.

00:04:49 Daniel Chen
Because nothing stops Microsoft from saying this is way too expensive. We're not doing this anymore, and then I would not know how to run this class. Luckily, this class is built on the fact that CodeSpaces gives you a model to work with.

00:05:05 Speaker 2
But 

00:05:09 Daniel Chen
So that's why things are.

00:05:13 Daniel Chen
Don't expect UBC to be giving you free compute. You might

00:05:19 Daniel Chen
Again, if you need compute, it's probably going to be if you if UBC does if you do have access to like an AI model from UBC

00:05:29 Daniel Chen
It is probably going to be one of the clusters that the computer science department has set up.

00:05:36 Daniel Chen
It's probably not even like the model Quendon I'm using because it's pretty big. You'll probably get a smaller one.

00:05:41 Daniel Chen
Which is like

00:05:44 Daniel Chen
Better if multiple people need to run a machine, but it's not going to perform as well. That's where we can tie it back into the class. When you don't have a very good model, the way you can work with it is how you talk to it. The way you talk to these models now matters a lot more.

00:06:10 Daniel Chen
Because you have to give it all of these rules for it, because it can't think that way as well. It can probably still do the work, but you have to put in so much more effort to guide its thinking, versus a model like the one you have access to on CodeSpaces. The way it's thinking can guide itself to a pretty decent answer.

00:06:31 Daniel Chen
So you can again get away with saying do an EDA analysis, and it'll probably get you something that's kind of reasonable.

00:06:39 Daniel Chen
But be prepared. If you work with especially if you're trying to run a model that's on your local computer, be prepared to just be it's not giving you runnable code immediately. That's a pretty good chance if you're running a really tiny model.

00:06:55 Daniel Chen
So that's. But then again, the way you fix it is, or the way you work around it is, saying something like, 'Hey, can you use ggplot? And make a scatter plot using geom_point with these two variables and color it by this. You have to talk to it more.

00:07:11 Daniel Chen
And that's how you get around with these less models

00:07:15 Daniel Chen
Lesser models. An example for that.

00:07:20 Daniel Chen
And again, this does tie into the course in some capacity.

00:07:25 Speaker 2
And I'm doing this for this.

00:07:32 Daniel Chen
This class as well. There's going to be a whole bunch of note updates as well. So this is another course that I

00:07:38 Daniel Chen
That I just finished teaching, which is why there are no more office hours before and after class.

00:07:42 Daniel Chen
So I do the same thing. One of the things I'm doing this year is voice recording all of my lectures and then processing the notes through an LLM model, which is really the same as you talking to the CodeSpace. Where is it?

00:07:58 Daniel Chen
Code space. I just say like here's a here's the transcript. Like do this other stuff.

00:08:02 Daniel Chen
But if you see

00:08:06 Daniel Chen
One of the things that I'm doing is

00:08:12 Daniel Chen
So you see, I'm trying out different models, 3.6 and 3.8.

00:08:18 Daniel Chen
I like 3.6 because it's very fast, but it's not that great. So I have to give it a lot more words. But one of the things I'm starting to do is

00:08:25 Daniel Chen
I've been taking the actual transcript and instead of giving the lecture summary like this

00:08:32 Daniel Chen
I tell it in the prompt to say, can you convert the lecture into a series of question answers? So now this is more

00:08:41 Daniel Chen
This is more like active studying versus just reading notes, where you're just trying to absorb content. This is more like hey

00:08:50 Daniel Chen
That's like a hold on. So there's different levels to how you can ask questions. For example, if a question is to differentiate between these things, it's a beefier question essentially. I don't expect you to understand the words that are happening here, but there's more jargon words happening in here, and it's asking you to do higher level thinking. Again, this is something I've said in class, just refactored into a question answer format.

00:09:18 Daniel Chen
Something you can totally do as well

00:09:20 Daniel Chen
Which is why I'm bringing this up.

00:09:23 Daniel Chen
The way that all works

00:09:29 Daniel Chen
And we're taught, and the reason why I feel like I can talk about this because it's all about prompting

00:09:34 Daniel Chen
I have all of these prompts for different levels of questions.

00:09:40 Daniel Chen
Which again

00:09:44 Daniel Chen
It'll be in your version, your student version. I think it'll be in there. I'm still testing this out. Again, I worked with Claude to write this, but there were so many iterations in here.

00:09:57 Daniel Chen
This, you're gonna get a transcript. You might get some code output. You're gonna get a list of all the links to the course materials, and then also for the Q and A, I also say take the summary as well. So again, this part of the prompt. This what I'm telling it

00:10:13 Daniel Chen
And it's a lot of words because

00:10:16 Daniel Chen
Again, I know what I want to see as output, and this is why so much of this class is like I don't really care about your code. It's about how you are talking to this thing to get the results that you are looking for, and then when you get the results, is it what you want?

00:10:35 Daniel Chen
And again, it's totally fine to say, I'm going to open up a new chat window and then say these are the results. What do you think? It's okay to have it also analyze its own output in a new window. That's also really important so it doesn't read from the old stuff.

00:10:51 Daniel Chen
But you should also take a good guess. What do you expect? Or you might already have a preference of what you want to see. So much of what we talk about in this particular class is we're just giving you a you.

00:11:03 Daniel Chen
It's not like the entire world is based off of these scripts. But we're just giving you here's one way where you can prompt it

00:11:11 Daniel Chen
So you can actually get

00:11:14 Daniel Chen
A sentence that talks about limitations, or how can we format the output, or give you results where you can actually look at it and think and explore your own limitations, and then you know maybe that's a limitation you want to prove and code, and that's kind of what we're going to talk about today in class. These are all mechanics things. One of the things about the way I see, essentially, all of these coding, data science.

00:11:40 Daniel Chen
The world is coming into is like people are just going like the baseline now is code is cheap doing the code is like no longer getting code to run is no longer a problem anymore it's all of it is around thinking through the problem why did you write something this way right for me I it's like yes the Claude did a pretty good job writing the first pass of this prompt. But I because of other stuff I know from teaching pedagogy

00:12:11 Daniel Chen
Is like, hey, I want you to be even more specific because I need better results. And I'm saying when you write your questions, here's a list of words I want you to frame the question around.

00:12:23 Daniel Chen
And that comes from

00:12:26 Daniel Chen
That comes from Bloom's taxonomy. I know a little bit about how teaching and education works. I'm using that information to feed the prompt.

00:12:36 Daniel Chen
There's a lot. If you look at the transcript or the Git history of this file

00:12:41 Daniel Chen
I'm adding more rules. I'm giving you the exact format I want you to use, including indentation. It's because the output wasn't what I wanted.

00:12:53 Daniel Chen
And a lot of it is also adding more scaffolding, such that the lesser QuEEN three dot six model is actually giving better results.

00:13:04 Daniel Chen
It's still not perfect, which is fine. The reason why I'm doing that is the Quan 3.6 model runs four times faster than the 3.8 model on my machine.

00:13:14 Daniel Chen
If I'm thinking about speed, I would want a lesser model. But if I can get the smaller model to just get closer to the behavior I want, even though it's not code, none of the output is code.

00:13:27 Daniel Chen
I have to do more work writing the prompt. How do I do more work writing the prompt? I have to analyze the output and know what I want. That's essentially the whole structure of this class. We're just looking at output and guiding the output, like the code itself. You should know what's going on. I should generally know what's happening in here.

00:13:48 Daniel Chen
But did I write every single piece in here? I didn't write any of this. I was just talking to the model and saying you need to make these updates.

00:13:56 Daniel Chen
And I was looking at parts it was adding.

00:14:00 Daniel Chen
So that's here's another small project. It's not exactly data science and data analysis, but it is like this the same thought process, same iterative cycle that we're trying to go through in this particular class. And you can see like this a lot of text. And I'll post this in our repository as well so you see it. I just converted into this QA Q&A format late last week, so all of these like you can have it.

00:14:30 Daniel Chen
There's nothing special about this because I didn't even write any of it. So I have no attachment to this text.

00:14:39 Daniel Chen
But this part here, this section before you answer, this is not because Claude or OpenAI needed it. This is because Qwen 3.6 needed it because it was missing so much stuff. And the way I was gauging it was, well, you now have. That's also why there are so many different model outputs. It's like I do a separate path that says if we assume OpenAI or Claude is the best version this can be because it is the most expensive and it's the biggest model.

00:15:10 Daniel Chen
If we use that as the perfect answer, how do the other models compare? I've been iterating on what else is missing so we can write it into the prompt and get the smaller model as close as possible.

00:15:27 Daniel Chen
Up until a certain limit, like I think three dot six is just. I think I'm almost at the limit of what three dot six can do. I'm running out of ideas of how to tell it how to perform better.

00:15:37 Daniel Chen
But if you care about using these tools, you get a sense of whether the trade off is worth it. For Q and A stuff like that, if it's missing a couple of questions, I think that's fine because if you're using it just as a study guide. It's probably covering enough things to help you understand what's going on, especially if you're doing what I did, which is giving tiered responses. This was an iterative process. I started off with just giving me one question and answer sheet.

00:16:09 Daniel Chen
And then I was like, wait, that's great, but it's all asking basic knowledge questions. And then I was like, okay, I know a little bit more about this topic. I can break it up into these five levels, and you can see level five is

00:16:22 Daniel Chen
If you look at the output from

00:16:26 Daniel Chen
Oh yeah, you're not going to see it here, but if you look at the output of the highest here, there's not that many questions because it's just harder to make those types of questions. These are very dense questions, especially if it's a new topic, right? So that's how

00:16:47 Daniel Chen
That's where all of this relates back to the class.

00:16:54 Daniel Chen
Which now I realize, I should have set up the recording and I should have recorded that, but it is recorded. It's just not on Zoom. So now we have this other problem.

00:17:02 Speaker 2
Give me one second.

00:17:11 Daniel Chen
So as I'm clicking on, we're at the tail end of the class.

00:17:18 Daniel Chen
If you looked at the sort of material syllabus

00:17:21 Daniel Chen
A. Not a lot, but all of the syllabus is actually just getting ready for your final project submission. I think we only have two more lectures, this week and maybe next week. I think that's the end of lecture. It really is just doing the other parts of your submission because up until now

00:17:47 Daniel Chen
All of the individual projects and milestone projects

00:17:50 Daniel Chen
If you if it's late, it's fine. Just again

00:17:54 Daniel Chen
Let me know, and I'll message the TA, and then we'll regrade things.

00:18:01 Daniel Chen
Up until now, we actually have all the pieces you need for the actual presentation part. Last week we talked about Quarto Reveal JS presentations.

00:18:14 Daniel Chen
And this week we're talking about the actual report document and where that separation is. That's sort of the goal for this week.

00:18:24 Speaker 2
Hold on.

00:18:30 Daniel Chen
Are you recording?

00:18:34 Daniel Chen
Ah.

00:18:34 Speaker 2
Hold on.

00:18:38 Daniel Chen
Recording stopped.

00:18:41 Daniel Chen
Record.

00:18:50 Daniel Chen
So I'll post some version of this into our class, which is where did I have it?

00:19:03 Daniel Chen
So I've been posting.

00:19:07 Daniel Chen
Has it been three weeks? I missed last week's.

00:19:10 Daniel Chen
I need to fix that. And then there was a break, but I've been posting those notes here. I'm going to do the same thing and post the Q and A version.

00:19:20 Daniel Chen
It might be the Q and A part is a little bit weird in this class because so much of it is prompting and just doing work in class. You'll have access to all the prompts, and I think that's okay.

00:19:30 Speaker 2
Where do I want to go with this?

00:19:37 Daniel Chen
I want to show you where we're headed.

00:19:45 Daniel Chen
And the.

00:19:48 Daniel Chen
I don't mean to toot my own horn or anything, but this is the best example of where we're headed and why.

00:19:55 Daniel Chen
I did think of this in two different almost flipped. My written report is what you're presenting, and then what my presentation is what your written report is going to be.

00:20:12 Daniel Chen
But we're assuming that the analysis, the problem, the research question.

00:20:18 Daniel Chen
The stuff that we worked on in this class, in theory, is a pretty small chunk of a full blown analysis.

00:20:25 Daniel Chen
But we want to think about now that you've done some analysis, you want to think about how you present your findings. When you present your findings, especially since this is a public health class, assuming you're working with health data

00:20:44 Daniel Chen
Making sure.

00:20:46 Daniel Chen
What results or findings you want the user to get—that's really important. But it's also really important that you are really upfront about limitations.

00:20:57 Daniel Chen
In this class, yes, in theory, we're not like the limitations are going to be not very serious. But you still want to make sure that is what we're training you to do. To make sure that part is in almost every single step that you're working with.

00:21:19 Daniel Chen
So here, for example, this is a blog post that I wrote last March. It actually made the news. What it was, I had this question around the cherry blossoms are blooming. Where do we go and find cherry blossoms?

00:21:37 Daniel Chen
So if you think about that

00:21:40 Daniel Chen
Vancouver.

00:21:44 Daniel Chen
The city of Vancouver, so UBC is not part of that. If you didn't know that, the city of Vancouver has an open data portal. Really similar to where you're getting datasets as a public dataset.

00:21:55 Daniel Chen
And one of the public datasets is

00:21:57 Daniel Chen
Here's every single tree and species and location that they've planted in the city. So that's really nice. If you're looking for cherry blossoms, you could in theory say

00:22:07 Daniel Chen
You know enough about tidyverse. There's a function called filter in tidyverse, and you're filtering based off of.

00:22:13 Daniel Chen
Whatever a cherry blossom tree is, and then you'll find all the locations for cherry blossoms.

00:22:18 Daniel Chen
So that's what this part is. Here's all of the cherry blossoms of the tree of Vancouver.

00:22:26 Daniel Chen
And I'm walking you through this because this is almost like I'm walking you through my thought process of how this came to be.

00:22:33 Daniel Chen
So the first question is look for cherry blossom, and then I realized very quickly because I don't know anything about trees

00:22:41 Daniel Chen
They're not called cherry blossoms. They have an actual name, and I don't know enough.

00:22:49 Daniel Chen
I don't know enough about cherry blossoms to distinguish them. Some of these are called flowering cherries. Some of these are called Japanese cherries. Some of these are called Japanese flowering cherries. This is my best guess of what I think is a cherry blossom in Vancouver that is different from a plum blossom. There are trees that have the word plum in it. Here's my best guess of ten species of cherry blossoms.

00:23:18 Daniel Chen
And I think if this was an intro data science class

00:23:26 Daniel Chen
You might just stop here. I would say this is probably if your question was go find the cherry blossoms, go where to go find cherry blossoms, take pictures.

00:23:35 Daniel Chen
I would say if I gave this as a homework assignment, pretty much every single student will just stop here because it's good enough. But if you really want to say how do we take something very simple and go as far as we can

00:23:49 Daniel Chen
I'm walking you through this because you'll notice that I can talk you through this as a story and it has nothing to do with code. It is my thought process, and that's again the most important thing that you can probably learn from this class: your thought process matters more than the actual code that you write. That's essentially how you're going to be interviewed these days, any coding interview. If you get to a part where you talk to a technical person and they're going to be your future coworker.

00:24:15 Daniel Chen
Do not be surprised if they're just like

00:24:18 Daniel Chen
Here's a piece of analysis. Open up ChatGPT, and I'm going to ask you to implement something, and you can use it. I will tell you as someone on the other end of the interviewing process.

00:24:32 Daniel Chen
What I don't care that you get. I care that your results are a working piece of code. That part's not the problem anymore.

00:24:41 Daniel Chen
I'm paying attention to what you're writing in the chat.

00:24:45 Daniel Chen
And like what you're writing. Sometimes, if you're just like I have no idea, and sometimes it's a very simple thing. But I'm also paying attention to your follow up, and I'm paying attention to your thought process because that's how the world is right now.

00:24:58 Daniel Chen
If you work in a hospital, you probably don't even have access to ChatGPT, but you can still ask questions if you don't know something. So you're either asking your interviewer, 'I don't know what that means,' or you need to look something up. That's fine, or you can look something up in Stack Overflow. Like we're still looking at your thought process, how you're asking questions. Because if you're going to be my colleague, I need to also have confidence that you know what you're doing. It used to be before. If you just got the code working, you clearly know what you're doing because code was actually hard to write in the past.

00:25:31 Daniel Chen
But now code is very easy.

00:25:33 Daniel Chen
People most of the time just assume you can get working code now.

00:25:37 Daniel Chen
So how do I know you actually know what's happening? I have to track your thought process.

00:25:43 Daniel Chen
Here's the thought process. If you know someone gave me a week to work on a cherry blossom analysis, I can't say this is the end of it. What was one of the things that we talked about in this class? We were talking about asking one question for one person and making it useful for that one thing. And this, I think I even wrote it in this blog post. This literally was my mom's visiting Vancouver. She's never been here during cherry blossom season. Where do I take her? That's not just here. This is the one in front of where I live.

00:26:16 Daniel Chen
The city of Vancouver, and also general knowledge, there's another service called OpenStreetMap, which you can essentially use—it's like here all the roads that are there, and essentially that's like Google, you have all the streets.

00:26:34 Daniel Chen
So if my question is where do I take

00:26:37 Daniel Chen
Where should I go to take photographs of cherry blossoms? Your question isn't about the exact location of where cherry blossoms are. You actually care about density, right? I want a picture where I can take a picture down the road, and the road is just flanked by cherry blossoms, or at least that's what I was looking for.

00:26:57 Daniel Chen
So if I just look at this plot here, all because of all the little dots. That doesn't answer that question of which street to take them to. If I want to say where, you can maybe guess this looks like a pretty good street. What is that? I think that's Seventh Ave. Seventh Ave. Yeah, that's a pretty good street. But you're just eyeballing it at that point. So a couple of things is we don't care about where the individual trees are, we care about density. So then the question is, okay, City of Vancouver also has.

00:27:29 Daniel Chen
Polygon. So this is where geospatial analysis, knowing some of the words is useful.

00:27:36 Daniel Chen
They have polygons of every neighborhood. So the question is, if I just need to go in one place, where should I go?

00:27:41 Daniel Chen
And it's like

00:27:43 Daniel Chen
Mount Pleasant's a pretty good place to go look for cherry blossoms.

00:27:46 Daniel Chen
But then your question is

00:27:50 Daniel Chen
If I had just plotted, I don't think I actually had the plot. This is what this will transition into our talk class today.

00:27:59 Daniel Chen
This is a plot on density, not on the pure number of trees. Because if you know a little bit about how Vancouver's cherry blossom stuff is, the cherry blossom festival happens in David Lam Park, right? So it's like if I look at this map, why is David Lam not highlighted? And it's Mount Pleasant. It's because all the cherry blossoms are in this one little part here, and downtown Vancouver is a big area. Where all the trees are planted.

00:28:30 Daniel Chen
So if I'm really looking for where should I take someone to walk around

00:28:37 Daniel Chen
You'll probably have a better experience just walking around, meandering around Mount Pleasant, or you can just go to David Land Park because that's the single most densely populated location.

00:28:48 Daniel Chen
So my question was

00:28:50 Daniel Chen
I want to look at what I had in my head, and this is again. The question I cared about—that one question was—I was looking for the street that was flanked by cherry blossoms, so I can take that one photo.

00:29:03 Daniel Chen
So the question is, I actually care about streets.

00:29:06 Speaker 2
And so

00:29:10 Daniel Chen
What did I end up doing? There is street data that comes from OpenStreetMaps. There's point data that comes from where the trees are. So what I ended up doing was take all the points, connect them to the nearest street, and then find the density of the street.

00:29:26 Daniel Chen
So each street has intersections, and you break it up by each intersection, which thankfully the data already comes that way.

00:29:37 Daniel Chen
So now you have this way of saying how many trees per hundred meters, and then you can sort by the top. What you're looking at now is the top thirty densest streets, and that's what I was looking for: a street with all cherry blossoms. I was looking for streets that had the most cherry blossoms in them.

00:30:00 Daniel Chen
And so that's what this map ends up coming out to be. It kind of worked out if you want to go to a particular location, David Lam Park is number one, and that makes a lot of sense. That's where they hold the cherry blossom festival.

00:30:13 Daniel Chen
Up in West End, there's another location that's like location number two. I just picked thirty because it seemed like.

00:30:21 Daniel Chen
A good thing around the city

00:30:23 Daniel Chen
And that's sort of where the analysis was.

00:30:27 Daniel Chen
Again, it's also iterative. So if I have this now, it's like, well, I run, people bike. Can we route a path around this part of the city? And it's like, yeah, you can find shorter walks around the city. You can find a run path.

00:30:41 Daniel Chen
You can find a bike path if you want.

00:30:44 Daniel Chen
You have all those points. You can just keep going at some point. And here's if you want to bike, I think what is this?

00:30:51 Daniel Chen
34k, which is like, or run 34k. Here's generally where you might want to go.

00:30:58 Daniel Chen
So that's sort of the thought process.

00:31:04 Daniel Chen
I just want to see where the cherry blossoms are in the city, and then you end up in this place that's completely different.

00:31:12 Daniel Chen
There's a thought process. It's very iterative.

00:31:15 Daniel Chen
And nothing I showed you here was code.

00:31:19 Daniel Chen
This is the presentation.

00:31:21 Daniel Chen
I would say

00:31:24 Daniel Chen
If my audience, which was the goal, was people who don't care about the analysis that's happening under the hood.

00:31:31 Daniel Chen
If I was a tourist, I just care about this map at this point. Here's a walking map.

00:31:37 Daniel Chen
If you're just downtown, I kind of re-plotted it. If you're just downtown and walk this path, depending on the time of the blooming season, you'll hit.

00:31:49 Daniel Chen
Essentially, all the top three parts of the city that have cherry blossoms and that's a walking path. It's also a pretty good tourist path. You're going from West End down to Granville Island. If my audience was the mass public and they're visiting Vancouver for the first time, this is the thing that actually matters.

00:32:10 Daniel Chen
Not necessarily this. It's useful, but it's a good starting point.

00:32:17 Daniel Chen
Again, the main takeaway for this course is that it's not necessarily you finding it's not just like oh I'm going to do a piece of analysis like what is the next follow up question what is something else you can look deeper into because again it's a very simple thing go plot cherry blossoms in the city but it can get very complicated and I've been in talks where someone over the course of five years documented every single burrito that he's eaten over five years

00:32:52 Daniel Chen
And then did this twenty-minute presentation about what were the parts of what make a good burrito

00:32:58 Daniel Chen
He documented the size of the tortilla.

00:33:02 Daniel Chen
That was it corn or flour? What were the ingredients that went into it? If it's kind of funny because that's a lot of work. But then if you think about it, he ended up using all of these very complicated statistics to go and answer the question of what makes a good burrito, or what makes the most value like cost effective burrito, right?

00:33:30 Daniel Chen
It's the thought process that we're trying to get you through. Not necessarily there isn't a goal of you have to do this analysis and this is the analysis you do. It's always around your thought process.

00:33:43 Daniel Chen
So essentially, a blog post like this, if I were to just give you these images, image one, image two, image three, image four, image five.

00:33:53 Daniel Chen
I can construct a really quick story. Here's all the cherry blossoms. I care about density. Here's the neighborhoods. Here's the thing, right? Here's the neighborhoods. Here's the streets. Here's like a walking or running path you could potentially do. If I were to give a presentation, essentially, you will do.

00:34:07 Daniel Chen
These are the images that I would present, and you can see. You can just scroll through these images. I didn't do a great job with the caption.

00:34:15 Daniel Chen
I think I tried, but I didn't do a great job with the caption.

00:34:19 Daniel Chen
We will have you do, but that's enough. I could make a five to ten minute talk out of just those images. I totally can.

00:34:30 Daniel Chen
I bring that up because I gave the technical version of that particular talk too. This is ninety nine slides.

00:34:40 Daniel Chen
Like almost two hours and 99 slides later.

00:34:45 Daniel Chen
This is the technical version of that material.

00:34:49 Daniel Chen
And again

00:34:51 Daniel Chen
I talk. This again, this reveal JS. So literally the same tool that you're working with.

00:34:58 Daniel Chen
I showed you last class how you might want to publish this in a hacky way, but how you can publish this.

00:35:07 Daniel Chen
So the same stack that you're learning in this particular class

00:35:12 Daniel Chen
And here's the actual code that makes it all work. Here's the actual pipeline. I have a whole bunch of data files and different reports that get generated.

00:35:28 Daniel Chen
If I'm presenting, I'm talking about geospatial stuff. This is how this all works and why it all works, and here's the code that makes it all work. I bring that up because there is a section in here.

00:35:41 Daniel Chen
You can look at the overview. I'm plotting all the trees by neighborhoods. I'm filtering by cherry blossoms because I'm clearly not looking by trees. I'm doing it by neighborhood, and here is the technical part. Here's the code for it, but here's the technical part of my question.

00:36:05 Daniel Chen
Mapping a tree to a street, and this is the code and how it looks of like, because trees aren't on an actual street. I need to find the closest street a tree is planted in. That's a problem I had to do with the data, right? Again, I ran into this because now I had this question of I'm looking for streets. Streets need to a tree needs to be associated with a street

00:36:25 Daniel Chen
But if I look at the two points, a tree is not going to be plotted on a street. So how do I count that? There's luckily.

00:36:33 Daniel Chen
There are geospatial functions, like I didn't have to write this from scratch, but there are geospatial functions called snap to nearest. So you're saying take the tree and assign it to this nearest line, and that is fundamentally the core piece of analysis. That's the core piece of data cleaning I had to do. Was learning that this function exists.

00:36:52 Daniel Chen
Implementing the function, and then what I was also doing was I had Claude give me a small demo. Create a small example to prove to me that this is doing what I think it's doing. Which is again something you will have to do as well. You might ask Claude, or you might ask the model, "Hey, I need you to plot this against this, or can you clean it against this?" It's again the code working is not the problem. I need to convince myself and my audience that what I'm doing is actually correct. And so I told it

00:37:23 Daniel Chen
Can you mock up a small example and then also put a dotted line? Of what where the snapping is happening, right?

00:37:32 Daniel Chen
The code doesn't matter anymore. Some of these things, like the function is called nearest feature. That's great. Thank God someone wrote that.

00:37:49 Speaker 2
And again

00:37:53 Daniel Chen
The code around. I think there's like a line.

00:37:58 Daniel Chen
Color gray dash. So having the line there was just something I needed to tell the model. Hey, can you just tell me what's happening so I can visually see it to prove to myself that this is working? Again, the same thing should happen on your end. Again, the code working is not the problem.

00:38:13 Daniel Chen
Just because the code is working, it gives you the ability to say how do I make this better, and then what is another way you can approach the same problem to prove that you get the same result.

00:38:24 Daniel Chen
Because now writing the code is not the problem anymore. You should be able to test your results on a regular basis, like in multiple ways.

00:38:33 Daniel Chen
And then the rest of the talk is the presentation was like

00:38:37 Daniel Chen
Now that I have that, we can have fun with all the other bits. How do we filter by the top, whatever?

00:38:49 Daniel Chen
Routing across it is called the traveling salesman problem. I have all of these points. Give me the way to connect them all.

00:38:56 Daniel Chen
That's just something that I know from doing other data work, but this is how these things are. If you didn't know that some technique or something can happen, you would never be able to prompt the model to go in that way.

00:39:10 Daniel Chen
Which is also why again the code is not the problem anymore. It is like how are you thinking? How are you exposing yourself to other types of analysis so you can reuse it in something else? I knew about the traveling salesman problem. I knew how to route things. Did I ever expect to do this on cherry blossoms? Not really, but it eventually got there because I was like, "Whoa, I have the thirtieth highest points in a city."

00:39:38 Daniel Chen
Wouldn't it be cool if I can route them? It's just the next problem or next thing you can do.

00:39:43 Daniel Chen
And you can take something very simple and always make it weirdly complicated. And sometimes it's just

00:39:50 Daniel Chen
In some sense, it's kind of funny when you're just like

00:39:53 Daniel Chen
Looking at burritos and what makes the best burrito, it's just kind of funny. But then it's like, oh yeah, here's some code around

00:40:00 Daniel Chen
What is it like PCA projection like that. It just ended up being a really funny talk because we're just oh no, this is proper statistics

00:40:08 Daniel Chen
Like that we're learning. It's just like a really interesting funny data set because you spent five years of your life collecting this data, right?

00:40:17 Daniel Chen
That's just like what happened. You see even this part.

00:40:23 Daniel Chen
This talk here, I really have

00:40:28 Daniel Chen
Here's a limitation. I actually have limitations because I ran through part of the route I planned, and there are different blooming times, so that's not enough. How would I make this better? It's not just finding the thirty densest streets in the city. It's finding, at a certain time, which trees are blooming, and then find 30 blooming streets, not 30 streets. What ended up happening, I think I have a photo of this.

00:41:00 Daniel Chen
So here's QE, which is great. That's what I was looking for, and then here's East Van at the same day.

00:41:07 Daniel Chen
These are supposed to be cherry blossoms. I think they're all dead. And that was the problem. I ran into this problem, and again, that's a limitation. But I already spent like a week doing this. I'm not gonna keep doing this. So same thing for you. Why do we have you talk about limitations? Because there's always going to be a limitation somewhere.

00:41:25 Daniel Chen
Even if it's as simple. It's like in this particular class as a homework assignment. It's probably very simple

00:41:31 Daniel Chen
But there's always a limitation. There's always something you can do. What is your next step? Sometimes the problem is just figuring out how much you can report now and then iterate on the next step later.

00:41:48 Daniel Chen
Like a 99 slide talk, and I've already been talking about this for 30 minutes, and all it was just plotting cherry blossom in the city of Vancouver.

00:42:01 Daniel Chen
So that's essentially what we're having you do. Last week we talked about the slide deck. Pretend this is the slide deck. It's very high level. You're essentially talking through the images, the tables that are coming out of the analysis that you're working with.

00:42:16 Daniel Chen
And today, we're essentially focusing on the written report, which includes all of the proof, all of the code, and all of the EDA around that to back up your slide deck.

00:42:29 Daniel Chen
Two different audiences. One is almost the high level. I'm presenting to a general public or presenting my results and findings to a group. And again, you're also time bound by five minutes, so you just have to get the main points across.

00:42:46 Daniel Chen
A particular type of presentation, a particular type of way you need to talk about it

00:42:53 Daniel Chen
Not necessarily in this class, but you might have this problem

00:42:58 Daniel Chen
Hey, we have a Q and A section afterwards. You're going to present some stuff, and then there's a Q and A. Part of the Q and A is maybe you're going to have a colleague in another department, and they work on something similar, and they're just trying

00:43:11 Daniel Chen
Because they work on the same problem or the same data, they might have really

00:43:16 Daniel Chen
Specific questions about your actual data, you should have a document because you should have already done that work to prove the results that you have. Sometimes it's like this where you're literally having code and code output. So that's why we're using Quarto, and that's why having making a presentation like this is really easy. Where if I'm trying to show code and

00:43:45 Daniel Chen
Tell a story at the same time. That's what this tool is good for.

00:43:51 Daniel Chen
You need to be able to back up different parts of it. So again, the biggest example I can say is this is a pretty good example because if one of you were like, "Well, how did you map a tree to a street? They're not on top of one another."

00:44:08 Daniel Chen
In a sense, for this class, you will have a document that proves why this whole system works.

00:44:14 Daniel Chen
Because you presented the results, people are going to have questions about the results. It'll be good if you can back up your results versus I don't know. That's probably not a good answer, especially if you're at that level, that presentation step.

00:44:32 Daniel Chen
So that is what we are going to be working on today.

00:44:37 Daniel Chen
A lot of this will be in class, just work on that portion and get everything together.

00:44:44 Daniel Chen
The other

00:44:46 Daniel Chen
As I'm trying to find my notes document, the other thing that's part of this week is from the announcement that I sent yesterday. There is a link for setting up a thirty-minute one-on-one.

00:45:07 Daniel Chen
So if you did the peer review, that's great. I'm just going to give everyone the points for the peer review. The only ask is we'll have a conversation so you have what you need to do the actual final report stuff. I will be your peer and review it with you. The only ask is at least one person in your group clicks that link and finds a time that works, which will put an entry in my calendar.

00:45:39 Daniel Chen
And then as I get them, I will give you a Zoom link, and then we'll just have a conversation through Zoom. So you don't have to do it in person or anything. We can just have a conversation through Zoom. The way that is also going to work is today's class.

00:46:06 Daniel Chen
Where is it?

00:46:13 Daniel Chen
During the call, you should be able to answer this question.

00:46:23 Daniel Chen
Again, you should be able to very quickly catch me up to the context of what you're working with.

00:46:28 Daniel Chen
And then we'll talk through all of the main pieces that you have, like how you might present. If you're having technical issues, that's also as well.

00:46:36 Daniel Chen
We can just work that all out.

00:46:39 Daniel Chen
Again, this is just to make sure that you have all the pieces that you need, or you don't have those pieces. We can, within 30 minutes, try to get those pieces all ready for you. If you have other technical issues, we can also fix them in that time as well. But if you can answer this question at the start of that meeting, or whoever is attending that call

00:47:02 Daniel Chen
That's all you need to help me orient what's going on.

00:47:07 Daniel Chen
It'll also give you a sort of target. You should be able to answer this.

00:47:11 Daniel Chen
If you don't, at this point, you probably should work on that.

00:47:20 Daniel Chen
I would say it's not everyone has to be there. I just assume that you've already done it because it's like a link open to everyone. I can't really tell if one group signed up four times.

00:47:38 Daniel Chen
I won't really be able to tell that when my calendar is getting booked, but yes, just coordinate with your team. One person or at least one person should be there. If everyone could be there, that would probably be ideal. But again, sometimes schedules don't work out that way, and that's totally fine. If you want a number, because sometimes people want a number, pick two. I would say if two people are there, it's probably good. So you have at least one person who can fill in notes for the other person. That is probably the best way to do it.

00:48:10 Daniel Chen
And then we'll just make sure that everything is on track for the actual presentation you need at the end.

00:48:16 Daniel Chen
I know that many of you are probably taking other courses, so you're here for most, if not all, of winter break. I mean finals period, but this course is also set up where

00:48:34 Daniel Chen
There is no final, so we're just going to hopefully end when the last day of classes, and then I'll do the grading with the TA offline, and then we can figure that out. But I just want to make sure that before everything is due.

00:48:51 Daniel Chen
I'm just making sure that everyone's on track because if you've been following through all of the homework assignments, all the pieces are already there. So we just want to make sure that everything is okay with piecing it all together.

00:49:08 Daniel Chen
Yeah,

00:49:18 Daniel Chen
I think it was both because there is no peer review discussion thing that didn't exist in Canvas because I totally didn't realize I had to click buttons to make that happen, and then I told some students I would do it last Tuesday, and then my teaching day from Tuesday is like nonstop from nine to five.

00:49:42 Daniel Chen
And I just fell asleep when I got home. Then I totally forgot until yesterday when I was like, it's three fifty, and they have homework due, and there's no way you're gonna do that last. That's not what I wanted. So it's fine. Don't worry about it. That's why I just said, book a time and then I will do the peer review with you.

00:50:03 Daniel Chen
That's essentially what the tradeoff is. So yes.

00:50:08 Daniel Chen
Before it was like we would have different groups, like peer review each other. I was just like forget it, I'll do it. If it says like discussion board

00:50:22 Daniel Chen
Don't do it.

00:50:26 Daniel Chen
I believe it says discussion board. Don't you need to do that because there's nothing to review. I also like you don't have a team to review. You don't have another team to review.

00:50:36 Daniel Chen
So we will just book the one-on-one time as all of your peer review

00:50:45 Daniel Chen
I am your peer.

00:50:53 Daniel Chen
That's next week.

00:51:04 Daniel Chen
That's the whole milestone. Oh goodness.

00:51:09 Speaker 2
Hold on.

00:51:10 Daniel Chen
Hold on. Hold on.

00:51:11 Speaker 3
So I wasn't sure if you wanted. Like I don't think that's like a possible turnaround period.

00:51:15 Daniel Chen
If I'm meeting with you Monday.

00:51:17 Speaker 2
Uh.

00:51:28 Speaker 2
This is for another group, right? Hold on.

00:51:36 Daniel Chen
Give me one second.

00:51:44 Daniel Chen
We will throw away this assignment.

00:51:55 Daniel Chen
You don't need to submit anything for this. The meeting is this

00:52:00 Daniel Chen
And we will just talk about your project for thirty minutes.

00:52:02 Daniel Chen
And just make sure everything's okay.

00:52:05 Daniel Chen
I'll change that in the syllabus.

00:52:10 Daniel Chen
This will just be a default five points for people.

00:52:17 Daniel Chen
Take a five minute break because I've been talking for a while, and also so I can find my notes, and then we'll talk through it, and then I'll set up the exercises so we can work on the parts that we need for today.

00:52:31 Daniel Chen
So come back at the top of the hour.

00:56:32 Speaker 2
I just with.

00:58:37 Daniel Chen
I'm just gonna. I'm not gonna mess with it.

00:58:39 Speaker 2
Just gonna flat out

00:58:46 Daniel Chen
That gets really good

00:58:49 Speaker 2
But it'll just get all crazy. It's going very well, but not for now.

00:59:00 Daniel Chen
My enemy wins.

00:59:06 Daniel Chen
I haven't cross assigned people like I just spend the time talking with everyone and honestly after that if you were to submit anything you would get a full score anyway because it's just that would have been the whole point of the exercise.

00:59:40 Daniel Chen
Let's just talk about all of the different components, and then hopefully that'll get us to around half of the class, and then we'll just make sure that all of those pieces. Or you have a skeleton, and if you have issues with the actual final slide deck or structure or skeleton of the slide deck, we can deal with that and then we can talk about.

01:00:10 Daniel Chen
If you have multiple pieces of code, we can also talk about that. How that all fits into the report.

01:00:14 Daniel Chen
If we think about what we currently have from all of your existing homework assignments, you should have a plot somewhere. There's going. We talked a lot about captions and how you can write captions and all the parts that you should think about that go into a caption.

01:00:34 Daniel Chen
You should have a table of some sorts. We spent the whole class on descriptive tables and descriptive summaries.

01:00:47 Daniel Chen
We in here we also talked about, or you have seen, there's a function called cable or K A B L E that is printing out a prettier version of the actual data frame object that comes out of R. That is useful for your reports. And then everything else is all of these, write-up around what happened.

01:01:10 Daniel Chen
As you're presenting, you should have the main artifacts around. Here's a figure. Here's the actual table. When you're presenting, the caption for the figures can be a lot shorter.

01:01:24 Daniel Chen
Because again

01:01:26 Daniel Chen
You want the audience to see the actual content of the figure or the table, not just all of the text, because no one is going to be reading.

01:01:35 Daniel Chen
A bunch of text as you're presenting, so you can move that information if it helps you with your presentation.

01:01:46 Daniel Chen
If it helps you with your presentation, you can move like your full caption into the note section. So we talked last week when you're putting together a Reveal JS slide deck, you can.

01:02:10 Daniel Chen
Where is it?

01:02:13 Daniel Chen
It's not in here.

01:02:15 Daniel Chen
Oh.

01:02:16 Daniel Chen
Um.

01:02:18 Daniel Chen
Okay.

01:02:20 Daniel Chen
It's not in the actual textbook. But last week I showed you can have three colons, a squiggly, and then say dot notes, and then end it with squiggly and three colons, and I'll give you a little note section per slide.

01:02:33 Daniel Chen
And then when you present your slide deck, you can actually have speaker notes. If I still have this open, it'll be this screen, right? My presentation doesn't have speaker notes, but we talked a little bit about how you can have a section where your notes actually show up in your speaker view of your slide deck.

01:02:57 Daniel Chen
We talked about that last week. If you have questions about that, we can also answer them later.

01:03:02 Daniel Chen
But if that helps you, you can totally have your caption in your speaker notes.

01:03:09 Daniel Chen
I wouldn't say read it off robotically, but if that helps, you can do that as well. Think of all of these other pieces of information around what you did as bullet points, and then the report itself can have the full-blown regular prose text version of it. Slide decks are typically shorter.

01:03:33 Daniel Chen
Larger, shorter sentences so they fit on a screen. It's not a giant wall of text. That is going to be just general presentation skills, but these are the things that I have learned from my own experience.

01:03:52 Daniel Chen
One of the things that we're going to have you work on is the actual report, or you can also use this as the structure for your presentation as well.

01:04:03 Daniel Chen
Essentially, follows this

01:04:04 Daniel Chen
Like almost like this minimum of six slides.

01:04:07 Daniel Chen
That relate to at minimum these six sections.

01:04:11 Daniel Chen
Be really clear about your question, where your data is coming from, what you're doing, and what the results are. The descriptive statistics are going to be part of the results. Right? So maybe it feeds into the methods. Maybe you've done some analysis. It's important to check if there's a relationship here. This is what we ended up doing. So there isn't like a very strict structure as long as you can tell a story that follows these.

01:04:37 Daniel Chen
These parts. Personally, when you're presenting, I usually don't have a lot of people have the

01:04:45 Daniel Chen
Slide number two is usually a table of contents slide, here's the things that we're going to talk about. If that helps you, that's okay. I don't know if it's necessary. I typically don't have that. I just start talking, I think it's better to just do it. I'll have large section cards, and that's just we're going to talk about this now.

01:05:03 Daniel Chen
If that's the style I have, and again you can see it in this presentation. I don't have a table of contents slide.

01:05:11 Daniel Chen
I just have a motivation slide. This is what we're doing. This is a goal. The goal isn't really like a table of contents. And then you can see the different elements that are in there. So some people find it helpful to have that structure in place when they start working on something.

01:05:29 Daniel Chen
If that's what you need, that's totally fine.

01:05:33 Daniel Chen
If that's what you need to start off, and then you delete it, that's also totally fine.

01:05:37 Daniel Chen
So that's what we'll be working on.

01:05:41 Daniel Chen
The technical bits of today's class that we are going to talk through.

01:05:51 Daniel Chen
Oh no!

01:05:57 Daniel Chen
I think I opened this in too many places.

01:06:18 Daniel Chen
How long is this going to take?

01:06:29 Daniel Chen
So this week you pretty much have a lot. You already have a document that you have as a template. The template already has a lot of the pieces that you need.

01:06:42 Daniel Chen
So we'll just talk through what's happening in this particular template.

01:06:49 Daniel Chen
You again. You have the same major headings. Who is this for? What is your actual research question? The data source. The report itself is essentially you've been doing a lot of work with individual code throughout your homework assignments. This is the report where you combine everything into fluid sentences.

01:07:09 Daniel Chen
So we have everything scattered. This homework assignment or this part is again.

01:07:17 Daniel Chen
The goal is to have the report run from top to bottom, and then all of the code, expiration, code and tables that you have created are now all here. It's like a good checkpoint assignment.

01:07:29 Daniel Chen
So the way that this all works, we have different code chunks. You should be able to read code in some capacity. Whether or not you have all of these data checks, that's up to you. You don't necessarily need all of that. But again, the most important thing is whether you're able to read in a particular data set.

01:07:47 Daniel Chen
We have some structure or an example around here. It's generally the story that we have, and then again, you have the actual code. You're using the cable.

01:07:58 Daniel Chen
You're using the cable function to give you a pretty view of the actual data frame object. Otherwise, you end up with raw output.

01:08:11 Daniel Chen
This is one of the things that I see with a lot of.

01:08:16 Daniel Chen
Like my master students, when they even they do it when they present, like they're just dumping out like raw code output, which is

01:08:24 Daniel Chen
I know where it's coming from because if you're looking at this code on a regular basis, it looks fine to you

01:08:30 Daniel Chen
And if you're presenting to people who also look like your other teammates

01:08:36 Daniel Chen
I would say that's also fine when you're thinking about slightly more formal presentations.

01:08:43 Daniel Chen
Just make it look less like code output. It goes a really long way with people. You'll be surprised how many people who are not technical, when they look at something that looks technical, will just stop listening because it will come. It will appear to them like this is too hard to comprehend.

01:09:00 Daniel Chen
So even if you end up taking

01:09:05 Daniel Chen
If you're in the school of public health and you end up taking a biostats course and you end up fitting regression models.

01:09:11 Daniel Chen
It's really easy to look at the R output, which has everything you need. Turn it into a table using table, and it will go a very long way.

01:09:23 Daniel Chen
Again, we're putting together the table analysis. You might look at a really specific interaction that's sort of like there is EDA. Who's in our dataset? You might do it by age, for example, and then you're really digging down into one research question that you're trying to answer. Can you give me the code to show you what's happening there? Again, nothing about what you're presenting is causal. Don't say one causes the other.

01:09:54 Daniel Chen
We're just looking at relationships between these two variables. Again, if you look at what was happening in the previous courses, how you state information is really important. Don't overclaim anything. If you need help with the LLM to structure that sentence, that's okay. But these models will end up trying to word things that are for normal people, non-data people. And sometimes you can get into a lot of trouble because some of the words have technical meanings.

01:10:29 Daniel Chen
For example, the biggest common word is the word significant. That has a very big technical meaning. When you're working with data, you want to avoid those types of claims and those types of words. If you're thinking about what you're looking for when grading your presentation and your report, it is what you are saying, and can that saying be misconstrued as a technical claim? Make sure you don't do that.

01:10:55 Daniel Chen
Again

01:10:57 Daniel Chen
You might have figures. That's all part of the things that you're going to have. The main point here is all of those bits are going to be in code chunks.

01:11:07 Daniel Chen
And the way we control a lot of the stuff of what's happening is at the very top of our report.

01:11:15 Daniel Chen
Really similar to last week, really similar to what we've been working on over the last couple of weeks. Last week, we really worked on this section right here, format.

01:11:28 Daniel Chen
In all of your homework assignments so far

01:11:30 Daniel Chen
The format was both. Dumping out an HTML and PDF, and when you go and say render document, Quarto render document, if you give it a couple of seconds, I think

01:11:45 Daniel Chen
There might have been a pop-up that said render all formats, but you always had this ability to render to another type of document. Last week was the first time where we worked with this new format called Reveal JS.

01:11:59 Daniel Chen
The output of Reveal. Js is still an HTML file, but it's again the slide view of everything.

01:12:05 Daniel Chen
Here in this particular class, we're really thinking about the actual format up here. You might end up having a subtitle.

01:12:16 Daniel Chen
What is your analysis about in a few words?

01:12:23 Daniel Chen
You might have a subtitle. Other things you might end up adding is author. So you can have like all of the me, two, three.

01:12:33 Daniel Chen
You might have your teammates all part of here. These are going to be part of the metadata, and when the report gets rendered, they show up in the report style at the very top of the header.

01:12:47 Daniel Chen
If we go through the

01:12:51 Daniel Chen
Reveal JS version, the metadata will populate like your very first slide in terms of title, subtitle, all of your authors, and I think there's a parameter called date, and you can say today, and it'll just render whatever date that particular report was rendered.

01:13:11 Daniel Chen
So that's all really cool because you have a reproducible way.

01:13:22 Daniel Chen
Tag the date in your actual report.

01:13:26 Daniel Chen
The other thing that we talked about last week was, and this is also the trick for getting this all working properly.

01:13:33 Speaker 2
In this particular course

01:13:37 Daniel Chen
We talked a little bit about folder structures, but it's okay to at least at this level say that everything's just in one folder. That's kind of how you're going to be doing your work right now.

01:13:49 Daniel Chen
So as long as your report, slides and references are in the same folder.

01:13:57 Daniel Chen
At the top of your report, you can say bibliography references. Bib because if you think about where this file is in relation to this report file, it's in the same location, so you don't need to ask where it is.

01:14:13 Daniel Chen
You don't need the sequence of dots if you put everything into the same folder. So that's where that's coming into play. We're going to have a reference section.

01:14:21 Daniel Chen
You're going to have a few references around, especially where your data source is coming from. If you're making a claim like there is already a correlation between life expectancy and blood pressure.

01:14:41 Daniel Chen
If you're already saying something like that, find another reference that makes that claim because where are you getting that information from?

01:14:48 Daniel Chen
That is going to end up in your reference section. Here.

01:14:55 Daniel Chen
The other thing that you will end up doing

01:14:58 Daniel Chen
Which is, we are probably going to have this for your actual report as well.

01:15:06 Daniel Chen
By default, what you should do in the report form is to make sure that the code and the output are all being displayed.

01:15:20 Daniel Chen
Similar to the cherry blossom slide deck that I've had, you can see when I get through.

01:15:27 Daniel Chen
Hold on, what's a good one?

01:15:32 Daniel Chen
When I get through some sections, it's here's the code and here's the code output. You almost want to have that in the actual report. And if you think about where this particular report fits into the overall scheme of things, this is supposed to be the data, like the proof document that backs up your actual presentation. So when you're thinking about if someone asks you a question like where did you get that number from, or did you think about this, or who did you filter out from your analysis

01:16:04 Daniel Chen
You want to be able to pretty quickly say, here's the code that did it, here's the part that did the filtering, and then here's the results of the people that got filtered out.

01:16:17 Daniel Chen
The way you can make sure that always happens in your document is there's another piece of metadata information called execute

01:16:28 Daniel Chen
And you can set that value to echo equals true.

01:16:32 Daniel Chen
You can see Copilot's going to try to tab complete stuff for you

01:16:38 Daniel Chen
But echo equals true. What this is doing is saying For every single one of my code blocks, that's what the execute portion is doing.

01:16:48 Daniel Chen
I want you to do something with it. Echo is the sort of computer technical term for saying it back to you. Think about an echo in a room. If I say something, there's an echo that comes back.

01:17:02 Daniel Chen
This is what this saying is, the code that I type. I want you to give me back the code.

01:17:08 Daniel Chen
And when it's at the top of the document, what this will do by default is that every single one of these code blocks, when the report renders, you will see the code, and that's the echo part. You will always see the code with the output.

01:17:24 Daniel Chen
You can always turn it off at an individual code block level. You can always see the format here says message and warning is false.

01:17:32 Daniel Chen
You can always say echo false as well. So that's really useful for if there is code that you don't actually need to run. It really doesn't matter, but it's code that needs to be run regardless. You can turn that off. In this particular class, there isn't really a reason why you would need that. So we're just also saying

01:17:53 Daniel Chen
Make sure that every single piece of output that is displayed has the code right in front of it, and you know that's really useful because you end up with a document where you can talk about the figure on its own.

01:18:08 Daniel Chen
If your colleague or even yourself asks a detailed question

01:18:15 Daniel Chen
You should be able to use the code that you wrote to answer that detail.

01:18:20 Daniel Chen
So one very big example that we have in this document is what were the ages that you looked at, and what were the age ranges that you looked at for this histogram. You should be able to look for an answer if it's not in the caption or your notes. Sometimes, if you are used to looking at code or if you wrote the code yourself, looking at this line is really easy. We're looking at people between twenty and eighty inclusive. That's why having the code along there is really useful.

01:18:53 Daniel Chen
Again, this is for the report.

01:18:55 Daniel Chen
We don't necessarily need that for the presentation because your presentation is for a non-technical audience, and the report is for like the technical audience. So we just want to make sure that every single code block ends up getting. Displayed.

01:19:11 Daniel Chen
If there is a lot of, especially the very first one, especially where you are loading up tidyverse, so you'll notice that if we open this document right here where it said library tidyverse, if we look down here, so far for the most part when you were running the library tidyverse code there's like a bunch of red text that gets dumped out to the screen.

01:19:41 Daniel Chen
The parameters that we put in here, message and warning faults. That is turning off all of that red text because nothing here is really outputting anything. It's just like all of these warnings and messages, and you can turn that off. So I would say be sparing, use that sparingly. But there are very valid reasons why you would end up doing something like that.

01:20:09 Daniel Chen
Okay.

01:20:14 Daniel Chen
If we also look at the report at the very bottom

01:20:18 Daniel Chen
It will dump out a reference section. This reference section, you can also have it here.

01:20:29 Daniel Chen
CDC and Haines.

01:20:33 Daniel Chen
If we look at the data source section

01:20:36 Daniel Chen
We can make a reference to one of the references in the Bib file by looking at the keyword that we give it. Here it says CDC - N Haines. This can be whatever you name it. It could be pizza for all I care.

01:20:54 Daniel Chen
Usually it follows some pattern of the author and a keyword around what you're looking for.

01:21:02 Daniel Chen
A lot of times when you are looking at Google Scholar and you're trying to get the reference for a paper, there's an export to BibTeX button, so you can always click that and it will give you literally the text that you need to paste into this particular file. Sometimes they have their own little key. You can always rename that.

01:21:21 Daniel Chen
In this particular class, we are essentially saying you're going to edit this file manually.

01:21:29 Daniel Chen
In actual practice

01:21:33 Daniel Chen
I would say you will probably have something like a reference manager. So here is Zotero, my reference manager, and this is like a little project for my actual dissertation. These are all of the references or some of them.

01:21:54 Daniel Chen
There's definitely a lot more than that. So I don't know why there's not that many. But here's the references for that particular part of the dissertation. Here you can always export it out into a BIP32 file, which is essentially this. So many different ways of how to create this file, but we're just going to edit it manually in this class, and then you're up.

01:22:20 Speaker 3
A little bit early today. Is that?

01:22:23 Daniel Chen
That's fine. You're good. Perfect.

01:22:25 Speaker 3
Everybody.

01:22:27 Speaker 3
You guys know the drill. If you guys could stand up and join me, that would be great. If not, we'll give some variation for you guys to be seated as well. And we're just gonna get started with the movement break. I've been with you guys since the beginning, but we have a new member here. Hi, my name is Sahi. My pronouns are she/her. And I just joined the movie crew, and this is gonna be my first movement break.

01:22:50 Speaker 3
I'm really excited to be with you guys.

01:22:52 Speaker 3
Yay! So be nice and participate, because that was always helpful.

01:22:57 Speaker 3
We'll get started here.

01:23:00 Speaker 3
Just find a little bit of room and do something inside.

01:23:17 Speaker 2
So take a deep breath while you're doing this. We're going to continue on with the next here. You're going to put your hands behind your head, kind of like this.

01:23:47 Speaker 3
Look up and arch your upper back a little bit.

01:23:51 Speaker 2
And then look down.

01:23:52 Speaker 3
Keep going back and forth for this one

01:23:56 Speaker 2
So just looking up and down

01:23:58 Speaker 3
Trying to get as much movement in your thoracic upper side.

01:24:03 Speaker 3
This is really hard to do.

01:24:06 Speaker 2
So open up your upper body and get those muscles wide. Abs some breath.

01:24:18 Speaker 3
One more. Reach up. Reach your arms.

01:24:21 Speaker 2
We're gonna reach up overhead as high as you can go. Side to side.

01:24:29 Speaker 3
Grab onto one of your wrists and pull it up.

01:24:48 Speaker 3
Side stretch along your full side body here.

01:24:55 Speaker 3
Deep breath in, then breathe deeply.

01:24:58 Speaker 3
My bad. Into that side body.

01:25:01 Speaker 2
Continue bending to that one side.

01:25:06 Speaker 3
But you're just going to bend your arm and pull down to your elbows. Bring your elbow over. We're going to get into the tricep.

01:25:20 Speaker 3
Come back to the middle. Then reach up, grab onto the other wrist this time, and pull it up and over.

01:25:26 Speaker 2
Create some space on that side of your body that you're stretching. Keep that bend in the side body.

01:25:42 Speaker 3
Hold on to your elbow now. Pull that elbow up and over. Try to get as

01:25:55 Speaker 2
We're going to get some movement in our arms and shoulders.

01:26:05 Speaker 3
We're just gonna do some arm swings. Alternate arms going up. Try to reach as far back as you can.

01:26:11 Speaker 2
Are you happy that you?

01:26:31 Speaker 2
All right

01:26:33 Speaker 2
Shake it out.

01:26:41 Speaker 3
We're going to get into our four arms now.

01:26:43 Speaker 2
So you're just pulling your shoulders back.

01:26:45 Speaker 3
Sending your elbows, whatever you feel stretched with. Keep the arms fully extended. Whatever you do, do that.

01:27:12 Speaker 3
This is good if you're doing a lot of tight finger forms.

01:27:26 Speaker 2
Never lose tight.

01:27:28 Speaker 3
Switch over to the other side.

01:27:46 Speaker 3
Away from you.

01:27:48 Speaker 2
Shake out those wrists.

01:28:01 Speaker 3
There we go.

01:28:03 Speaker 3
Thank you guys for participating today.

01:28:06 Speaker 3
And as always

01:28:10 Speaker 3
It's not up right now, but we have a QR code that you can scan and give us feedback.

01:28:14 Daniel Chen
And get a chance to win.

01:28:15 Speaker 3
Every time you do the feedback form, it's another entry, so you have more of a chance.

01:28:19 Daniel Chen
There it is.

01:28:21 Daniel Chen
For the recording.

01:28:22 Speaker 3
There we go. There we go. Perfect.

01:28:24 Speaker 3
There are people online.

01:28:26 Daniel Chen
But it's recorded, so they can watch it afterwards.

01:28:29 Speaker 2
Thanks everyone. Have a great rest of your class.

01:28:38 Daniel Chen
Bibliography is really important in the context of general research.

01:28:47 Daniel Chen
Skills and things you need to manage in this particular class. We're not doing anything too crazy, so you can get away with copying and pasting.

01:28:56 Daniel Chen
The only problem that you might run into with copying and pasting is squiggly lines and commas. They're really important, so you just be careful if that happens. Luckily, you do have a coding agent. So nothing stops your coding agent from being. Can you look at this file and fix syntax problems? That's probably one of the easiest things you can do right now. We talked a little bit about your thought process and using all of these tools. That's also why it's just given that things are going to work now.

01:29:32 Daniel Chen
Whether or not they're working the way you want. That's a totally separate problem. But stuff like that, when you're copying-pasting.

01:29:42 Daniel Chen
What's been really useful sometimes is that you can have the coding agent say, "Hey, can you go and create reasonable code names out of these things?" Because when you download stuff from Google Scholar

01:30:01 Daniel Chen
We can use this one. You can see there's a site button, and then there's a BibTeX entry.

01:30:11 Daniel Chen
So right now, this is what you would go and copy and paste. Maybe you like this format, maybe you don't, and that's something you can always figure out yourself. Sometimes it's automated by the system. So what comes out of Zotero is going to be. I think I have it set for something similar, where it's first author's last name, the year, and then some type of.

01:30:39 Daniel Chen
Some type of word for the actual project they're working on.

01:30:46 Daniel Chen
That's what you can do with reference managers, and it's really nice.

01:30:58 Daniel Chen
The way we use it again, same way that we talked about in the slide deck portion. Use a square bracket. Use the at sign. Make sure that this keyword matches the reference, and then it'll all link up together. What ends up happening at the end is clearly you saw when I rendered this, automatically it created a reference section that wasn't. I don't think that was a case for the actual slide deck. So just make sure you scroll to the bottom of the document and the last slide deck just to make sure that the references are on their own thing.

01:31:36 Daniel Chen
So it's not running off.

01:31:37 Daniel Chen
A slide deck like that. Keep that in mind.

01:31:41 Daniel Chen
Usually there is like the assumption that the references is the very last thing that ends up happening. So sometimes they're automatically added, but they might not have the right header going on there. In this particular example, when I rendered it

01:32:01 Daniel Chen
This horizontal line and references were automatically added.

01:32:06 Daniel Chen
See if what's going on with your slide deck or not. I believe like last week you needed a special hash references for the slide deck, so that's how you end up linking things together.

01:32:17 Daniel Chen
If you look at the data source, here is what came out of the little hash at symbol.

01:32:28 Daniel Chen
The other thing that you will be able to do.

01:32:35 Daniel Chen
Give me one second.

01:32:41 Daniel Chen
I'm going to pull up documentation for this, Cordo table.

01:32:51 Daniel Chen
So there is a page in the Cordo documentation for cross references

01:32:56 Daniel Chen
And the way you set this up.

01:33:04 Speaker 2
Yes, there it is.

01:33:15 Daniel Chen
If everything is in a single code chunk, so you have a piece of code that generates a plot, you can have a section at the top of the code chunk that provides the actual label.

01:33:33 Daniel Chen
And also provides the actual figure caption, such that when the figure gets generated, you have the actual figure caption right below. It's okay to have multiple code chunks in your report, where one code chunk is just the code for the table and the table output. That's totally valid. You don't want. I would say it's a pretty good practice, especially when you work in computational documents. It's okay to have multiple code chunks. You don't need to have all of your code run in one giant chunk.

01:34:04 Daniel Chen
It's also hard to run pieces of it. If you're thinking about needing to fix something, you want to look at an intermediate thing.

01:34:13 Daniel Chen
It's okay to have multiple code blocks. It's okay to save everything into a variable called plot, or in this case, called cars, and then just print out the cars plot. That's also a very valid thing. It's really clear where the figure, the caption, and the label are traveling together.

01:34:32 Daniel Chen
But I bring that up also because once you have the label

01:34:36 Daniel Chen
If in your text you need to refer to it and say, "Oh, in figure this," or you're making a claim like there is a positive relationship between these two variables, parenthesis figure blank

01:34:49 Daniel Chen
You can refer to the figure by the label you give it the same way you refer to a bibliography reference with the at symbol, and then Quarto will render the little.

01:35:00 Daniel Chen
Numbering the figure number right there. What's also really nice as well is you'll notice that all you have to do is refer to the figure label. The number gets recalculated on the fly. So if you again, if you think about what life was like if you were doing a word document or a Google thing, if you moved your figures around, you would have to like renumber everything.

01:35:21 Daniel Chen
No longer the case. The number is in order of what came first, and then everything will get updated as long as you have a unique figure label. If you don't, it'll throw an error in the rendering process and say something like 'multiple reference labels with the same name.' So you can't do that.

01:35:44 Daniel Chen
This is again one of the nicer benefits of having a tool that's built for code and reporting all at the same time, so you're not copying, pasting, and manually numbering figures.

01:35:55 Daniel Chen
And things like that.

01:35:57 Daniel Chen
And in the HTML view which is also really nice when you do that.

01:36:09 Daniel Chen
Where is it? When you do that, you get a little hover over for the figure or the reference citation.

01:36:30 Daniel Chen
Let me just make sure.

01:36:38 Daniel Chen
I think that's all of the technical bits that I want to cover.

01:36:44 Daniel Chen
Um.

01:36:58 Daniel Chen
One thing, sorry. One thing that we are asking you in this particular class is

01:37:04 Daniel Chen
Again

01:37:07 Daniel Chen
We are assuming you're using Copilot and one of the OpenAI models or whatever comes out of Copilot by default. I believe it's Haiku. In auto mode, it's sort of like jumping between Haiku or GPT Luna. I think that's what was happening in the past.

01:37:28 Daniel Chen
I think it's going to be hard to document the actual model you're using in this context because it's automatic in some capacity. So, we're not requiring you to do that. But one of the things that is part of the final report or part of the commit messages or the code comments that you're writing is we just assume you're using the model to do things.

01:37:51 Daniel Chen
All we're doing is please be explicit and talk about how you're using it or what you did to use it. It's almost as if you should have some comment somewhere around how did AI? What did you do to AI? How did you prove that this was working? Almost in every code chunk that you're writing, it doesn't have to be that extreme, but that's like a good rule of thumb in terms of what we're expecting. Just because I assume none of the code is hand typed, but we do want you to just report.

01:38:24 Daniel Chen
For our sake and for the purpose of this class

01:38:27 Daniel Chen
What tool are you using? It's going to be GitHub Copilot in ask mode, most likely, or doing mode.

01:38:38 Daniel Chen
Which I think is just the default.

01:38:45 Daniel Chen
So you're using GitHub Copilot.

01:38:52 Daniel Chen
You might be able to say which model you're using. I think sometimes when you type, it might just start flipping. So again, that's going to be hard. But you can talk about what the code was originally there, and then how did you modify the code? And then, like, if I'm trying to figure out the code, I need to see the original code and then how it was modified.

01:39:16 Daniel Chen
What you see here that we have is.

01:39:20 Daniel Chen
Again, it's an extreme example where in the past this was a sequence of different library calls. So this was like library depyre, I think, library readr, stuff like that. And then there was an AI pass that we did for the first time. We had to do some manual cleanup and also use the tool. So the idea is to make sure that the code is clean and readable.

01:39:44 Daniel Chen
In practice, if I see tidyverse in the real world, that's totally fine. Whether a machine wrote it or a human, I think you should use this almost like a reference. Yes, sometimes it's going to get annoyingly tedious to do like, but we need to make sure that the code is properly formatted and that the logic is sound. We just want you to pay attention and keep track of whether the LLM and the AI is writing or we assume is writing almost all of the code that you're working on.

01:40:10 Daniel Chen
And this is another small check to yourself: do you understand what's happening here? Again, that's the whole goal of this particular course.

01:40:19 Daniel Chen
Keep that in mind. Make sure you're documenting your use of AI, and for some of the results.

01:40:28 Daniel Chen
Document how you know or how you are checking that the code or whatever the AI is output is actually correct.

01:40:39 Daniel Chen
So again, we're always going to be in this cycle of double checking our work. It used to be.

01:40:48 Daniel Chen
You can even make the case that it used to be that you got the code working, but another human who is more senior is reviewing your code to double check because you're new to all of this. But again, because the code is so much easier to produce now, it should clear up some of your own mental bandwidth for confirming that the code that was generated is correct. That's I think slowly becoming a lot of the.

01:41:18 Daniel Chen
The coding cycle of what's happening.

01:41:21 Daniel Chen
So I said roughly halfway through class I'll stop so we can pivot towards you actually working on this part of your homework assignment. Make sure all the pieces are in place, and we'll just end the actual lecture there. I think I showcased all of the little technical bits you'll be working on this week, and you can start working on them.

01:41:45 Daniel Chen
The actual homework assignment starts off with copying over almost all of the template and then going through each section.

01:41:54 Daniel Chen
All right

01:41:56 Daniel Chen
I am going to.
