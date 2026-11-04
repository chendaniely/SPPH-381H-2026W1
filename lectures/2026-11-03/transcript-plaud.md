00:00:37 Daniel Chen
All right.

00:00:56 Daniel Chen
Hello. Hello.

00:00:58 Daniel Chen
Can this hear me?

00:01:09 Daniel Chen
Cool. I think this is all right. Good.

00:01:13 Daniel Chen
A couple of logistics things. You should have gotten all of your grade for all of your past homework assignments in the last ten minutes.

00:01:24 Daniel Chen
If there is a problem with your grade, in the sense that there are a couple of people with zeros, but there were

00:01:31 Daniel Chen
It could be

00:01:32 Daniel Chen
We just didn't grade it because it was late. Let me know if it was late and you have an assignment. That's totally fine.

00:01:39 Daniel Chen
I will go back and we'll regrade it. It's totally fine. The class is small enough where it's not terrible. It only ends up being super problematic when there are 150 students and 20 late assignments. But there's only a handful of you. If you have a zero somewhere that you don't expect, that's totally fine.

00:02:01 Daniel Chen
Also, not every homework assignment actually has a grade. So if you have a zero somewhere,

00:02:08 Daniel Chen
There's no actual grade for it. You could just let us know and we can.

00:02:13 Daniel Chen
You can still do the assignment.

00:02:15 Daniel Chen
But if you're just focused on your actual grade, pay attention to what part of the homework assignment or which assignments are actually graded.

00:02:22 Daniel Chen
And then also know that as far as the assignments that are graded

00:02:30 Daniel Chen
We take the best four out of six. You'll have essentially two drop assignments for that.

00:02:37 Daniel Chen
The other thing is today we'll talk about dashboarding. The dashboarding assignment. I do not believe you actually go and create a full blown dashboard, even though I'll demo some of it. And if you want, you can go and explore that on your own. The issue with the dashboarding piece is

00:02:57 Daniel Chen
I don't have a good.

00:03:02 Daniel Chen
This might end up being another entire like.

00:03:05 Daniel Chen
Rewrite with the CodeSpace

00:03:08 Daniel Chen
But essentially, what is happening is

00:03:12 Daniel Chen
If you want a dashboard

00:03:15 Daniel Chen
You can totally prompt the AI to say, "Hey, can you give me this as a Quarto dashboard that renders like HTML?" And you can totally do that. It will probably suggest something that's not R or Python.

00:03:31 Daniel Chen
It'll probably suggest something in pure JavaScript, which Quarto can handle.

00:03:36 Daniel Chen
That's okay if you want to do that for this part of the assignment.

00:03:42 Daniel Chen
The main thing with this particular course is less your ability to produce a data science artifact because we're sort of saying, hey, you should always be able to produce something because you do have Copilot or an LLM that can help you at least get the work through. A lot of the especially for the final presentation

00:04:06 Daniel Chen
It's like, yes, there is the baseline of you do need a presentation, you do have a report, you do have a dashboard, you do have to talk through the problem and everything. But most of the grading is really about whether you're able to identify the entire process that you went through and the decisions you went through, and the rationale why you did certain things and what the limitations are.

00:04:29 Daniel Chen
Another way you can think about it is if this was a job interview, and we were asked, and you were asked to say, "Hey, what was the last project you've done?" and tell me about it. That's kind of how you want to be able to talk through that particular problem. Because in reality, the baseline is, "Hey, you made a Quarto dashboard, or you have a report. Great, it works. Things working is the bare minimum.

00:04:54 Daniel Chen
It used to be that the fact you had something working, especially in a university setting or a class setting, meant that you had something working was already like, 'This is great. We've never been here before,' and that's and you get a lot of leniency on

00:05:07 Daniel Chen
Hey, you actually have a data science artifact.

00:05:10 Daniel Chen
But I would say more and more these days, just having the artifact itself, like an artifact as in a document, a figure, a table, a dashboard, a presentation slide deck

00:05:22 Daniel Chen
Just having that artifact is essentially like not enough. So you are graded or evaluated on your ability to talk through the problem.

00:05:34 Daniel Chen
And I would also say another good way that people who are essentially interviewing, we get a good sense of how much you understand the material by how much detail you know about your own project. If this is something that is your own project, you should know it in pretty good detail, in terms of what was tricky, those things that you had to struggle with, and oh no, I first did it this way.

00:06:06 Daniel Chen
But then it was doing something wrong, so I made a turn and had to guide it that way, and that's what I ended up doing. Those are the little things that sort of cue up.

00:06:16 Daniel Chen
One, your understanding of the problem, because you're saying we ran into this particular problem, this is how I addressed it. Two, it's also another way to cue up that this is a project. In this particular class, it's also a group project, but it's also a way to

00:06:30 Daniel Chen
If you think about it from an interviewing point of view, it is also our way of assessing if you actually did the work.

00:06:38 Daniel Chen
That's where when I said last week, you're graded harshly, it's like that's actually where we're grading. The fact that you have a figure, it should make sense.

00:06:47 Daniel Chen
Again, those are very bare minimum things. Now it's the presentation, how you talk about it, and how you got to that point. That is essentially what.

00:06:56 Daniel Chen
That thought process is what you're graded on.

00:06:59 Daniel Chen
Again, everything is AI assisted. It's almost like I expect it to be. But just because something you're using an AI or an LLM like that for your work doesn't mean you can't talk about your work in a deep and meaningful way.

00:07:17 Daniel Chen
So this week we are moving to dashboarding prototypes. It's not an actual dashboard.

00:07:28 Daniel Chen
Be again, part of it is the limitation with CodeSpaces, and it has to do with ports. And we are dealing with all the weird things that happen with ports. I might give it another go next week to see if I can rewrite how the code space gets set up so the port forwarding for a shiny dashboard can actually work.

00:07:49 Daniel Chen
But you're not required to do that.

00:07:53 Daniel Chen
The other thing that I think I'm going to do

00:07:56 Daniel Chen
Go a little bit off script today and just teach you about dashboarding, at least in the R Python ecosystem and Quarto ecosystem. I'll probably just do a little lecture around it from another course that I teach that is purely on dashboarding. So we'll sort of do a little detour there, and then the last bit is.

00:08:21 Daniel Chen
I do want to make sure that people are able to go through this week's homework assignment. So we'll block off some time for you to actually go through the assignment, ask the LLM, and if you have any problems with your actual setup, we can go and deal with that in today's class. That's the goal we're working with.

00:09:29 Daniel Chen
So last week we ended up talking about tables.

00:09:38 Daniel Chen
The week before we ended up talking about visualizations. Today we are really going to focus around.

00:09:45 Daniel Chen
You're making tables. You're making visualizations. It's an exploratory data analysis process.

00:09:53 Daniel Chen
Essentially, in this week's assignment is how do you adopt or adapt bits and pieces of your code such that you can make the exploration a little bit easier, and then that becomes a precursor for hey, we've already the technical term is like refactor. We've already refactored our code, modify it to make certain to be able to make certain changes a little bit easier. We've already refactored some of the code, and that will play really well into if you actually turn it into an interactive dashboard.

00:10:24 Daniel Chen
And I'll go through that process.

00:10:33 Daniel Chen
So in this particular class, we're really working with this main way of creating almost like a precursor to a dashboard. That's the main goal for this particular class and this week's assignment.

00:10:49 Daniel Chen
You have a Quarto document. You have about seven weeks' worth of experience with.

00:10:56 Daniel Chen
Here's a Quarto document. Here's sort of a data science.

00:11:01 Daniel Chen
Question: I'm trying to answer with either a table or a figure

00:11:08 Daniel Chen
And we now want to say, "Hey, we have this figure. I want to look at multiple views of a particular figure." You could copy-paste your figure code and put three views of it if that's what you need. But you can also use the Quarto document to say, "Hey, I want to look at this view or this particular variable." I want to change this particular variable, and I want to look at a different view. How do we modify the code for that? And that's the pre

00:11:40 Daniel Chen
Like I said, the precursor of getting into an actual dashboard.

00:11:45 Daniel Chen
Once you have your code essentially refactored

00:11:48 Daniel Chen
Again, that's part of the exercise we'll go through today. Once you actually have the code refactored, you can.

00:11:56 Daniel Chen
You have all the bits and pieces ready. That if you were to tell the LLM, "Hey, can you design a shiny dashboard around what you've already done?"

00:12:08 Daniel Chen
You've essentially prompted and hinted and guided the LLM around. Here's all the targets that I want you to work with, and again, the main goal is trying our best to get a good first result out of our particular models.

00:12:25 Daniel Chen
And then.

00:12:27 Daniel Chen
One other thing that you can do

00:12:29 Daniel Chen
So that's using shiny. You could again, if you're trying to write a dashboard, then this might be if you want an actual dashboard within the GitHub CodeSpace system.

00:12:41 Daniel Chen
Then you might end up guiding the LLM to say, "Hey, we're not really using shiny, which is the package in R or Python that does dashboarding. We're going to be using Observable JS."

00:12:56 Daniel Chen
Which is

00:12:58 Daniel Chen
It is also

00:13:00 Daniel Chen
What is it? It's the what you type in the code chunk, the engine, like it's three backticks squiggly line R that you're used to seeing. It'll say OJS, and that is essentially saying, hey, we're not really using R or Python anymore. We're going to be using JavaScript to do all of the interactive components in a Quarto document. So that's a really, really big optional component again.

00:13:28 Daniel Chen
Whenever the way the internet works is, you're usually on a browser to look at particular websites.

00:13:36 Daniel Chen
The language that has essentially been identified as the language of the internet is a language called JavaScript. And so, anytime you are looking at a web browser and you need some type of interactivity to update when something else updates.

00:13:53 Daniel Chen
Typically, that will be JavaScript that is doing that set of changes. Shiny is essentially a package that will write the JavaScript for you, so you can essentially stay in your R and Python data science ecosystem and then have another tool write all of the JavaScript interactivity.

00:14:12 Daniel Chen
So that's how all these essential tools are connected together.

00:14:23 Daniel Chen
Okay,

00:14:25 Daniel Chen
So when we are working on a dashboard

00:14:30 Daniel Chen
You pretty much have a data frame or a data set that's already ready, and you're now your next question is going to be

00:14:38 Daniel Chen
I'm going to look at a table or a summary table, or I am going to go and create a figure.

00:14:45 Daniel Chen
Before you do all of that, or when you go and do that

00:14:49 Daniel Chen
There are a couple of things that you essentially want to think about

00:14:53 Daniel Chen
And that really just comes down to: Is this figure useful for yourself in any capacity? Like, there's this sort of one way you can think about it is like, one audience that can also be yourself. So it's really important to pinpoint.

00:15:12 Daniel Chen
If you were to present this to somebody, who are you actually presenting this to?

00:15:17 Daniel Chen
When you go and present this, what is the actual question you're trying to explore?

00:15:24 Daniel Chen
And when you do have that question that you're trying to explore, when you're thinking about dashboarding and interactive components, the question then becomes

00:15:34 Daniel Chen
What is at least one piece of interactivity that you want to give them?

00:15:41 Daniel Chen
So that could come from when you're working on your own analysis and you keep finding ways of copying this code. You're copying it twice because you want to look at both things.

00:15:54 Daniel Chen
Both subsets of this particular variable, then that's a pretty good candidate for maybe we should turn that into a dropdown or a radio button or some user thing that they can type in.

00:16:07 Daniel Chen
That becomes a pretty good candidate for that. So when you're thinking about interactivity, think about what is the one piece of interactivity you want to give the end user.

00:16:18 Daniel Chen
At the end of the day, a lot of dashboards you probably will have multiple controls like multiple dropdowns, multiple buttons.

00:16:25 Daniel Chen
Text boxes.

00:16:28 Daniel Chen
If it's a map, you're probably clicking on a map. If it's only a figure

00:16:34 Daniel Chen
You might have click events on like if I click on this bar, maybe it does something. Think about one piece of interactivity. That's where you start from. And then you can always add more as you go, but you definitely want to think about just one piece of interactivity.

00:16:54 Daniel Chen
That interactivity flows into the visualization that you're working with. Most of the time, that's probably going to be a figure, like a ggplot figure, but it doesn't have to be. It could be a table. We've worked with summary tables in this particular class, where you are using the summarize function. It's calculating the count, the average, the minimum, the maximum, maybe the standard deviation of a particular variable.

00:17:22 Daniel Chen
Maybe instead of just giving a table

00:17:27 Daniel Chen
A large table of all of the values, maybe your one control is selecting different income groups, and then your table is going to update based off of income groups. That's the example we'll be doing in class today.

00:17:40 Daniel Chen
And then.

00:17:42 Daniel Chen
It's okay. Every presentation that you have will always have a limitation, but it's always good to know and be really clear about what that limitation is.

00:17:53 Daniel Chen
When you are presenting anything, or when you're trying to build a dashboard, I would say this is a really good rule of thumb: build it for at least one person, even if it's for yourself. You're doing all of this work for a particular purpose. I know we're doing it in a class setting right now, and you have to do it for homework, but outside of this particular class setting.

00:18:18 Daniel Chen
You're going to be doing work for a particular reason. So it's really good to identify what that actual reason is. And if this ended up being something that you talk about at an interview or you're presenting to a group of people, these are questions that you should essentially know how to answer.

00:18:36 Daniel Chen
Especially the question piece, why did you build this thing, what are you trying to do?

00:18:43 Daniel Chen
That flows into how you use it. That flows into the control. This is the result, and then from this result, this is an interesting or something that we're seeing. So all of these come into how you even present a particular visualization.

00:19:00 Daniel Chen
And then, if you're thinking about it in an interview context, always know you don't always have to define the limitation right away. It's really important to know when this visualization doesn't work anymore. It could just be that it only really looks at this one particular variable, and that's about it.

00:19:22 Daniel Chen
Maybe it'll be useful if we looked at some other combination of variables. That could be a limitation. Then the question becomes: Why do you think you want to look at these other variables? There's a reason why you are wanting to do that. Maybe in a public health context

00:19:41 Daniel Chen
It's probably income group and age have an interaction effect because that's part of the socioeconomic factors in the research question you have. That is going to be a limitation of looking at only one variable right now. It would be good to look at another one because studies have shown that these two variables are related or interacting with one another. We want to expand the visualization to see if there is anything different between these two variables.

00:20:13 Daniel Chen
So there's always a next step when you're building something, even if it's a flat report. And again, this is we're mentioning this in the Dashboarding portion of the class, but it's not limited to this particular dashboard example.

00:20:33 Daniel Chen
So we'll hopefully go through bits and pieces of your homework. We are going to start off with the dashboard starter file that we have in our code space.

00:20:52 Daniel Chen
And one of the things that is going to be important, especially when you're doing a lot of AI-assisted code writing, which I haven't been doing a great job demoing as an AI-assisted piece of code writing.

00:21:11 Daniel Chen
But some of the examples that we'll be working around today is you should generally by the time you are Anytime you're working with data, you should have a general sense of what is in your actual dataset.

00:21:24 Daniel Chen
Meaning, you should have a general sense of what I am looking for. Even if I'm prompting the LLM to do this particular calculation, you might already have a ballpark idea of what is happening here.

00:21:36 Daniel Chen
So if I were to say, and we'll see this example.

00:21:45 Daniel Chen
If I was to ask the question, "Hey, I want an income group breakdown for a summary statistic breakdown for the BMI variable. Give me the mean, median, mode, minimum, maximum, broken down by income group," I should have a general sense of well, if I were to ask the LLM to write that code for me.

00:22:12 Daniel Chen
I should probably see a group by. Because I'm saying, hey, give it to me by income group, and hopefully by then, you might have the idea of well, I should probably expect around three rows like that.

00:22:28 Daniel Chen
If it's your first time looking at this variable

00:22:31 Daniel Chen
Maybe you already get a count of that particular income group. So you're saying, there's only three unique variables in here, or you just pass it into ggplot with geom_bar and plot all of it. Then you might see there's three variables plus a missing.

00:22:50 Daniel Chen
You should generally have a sense of what's going on. And if you were to ask that question of what is the BMI breakdown by income group, you should have a sense of what to expect. And again, that's really important because that's how you check to make sure the AI or the LLM is writing the code correctly. So don't be passive in how you are working with the AI in your data.

00:23:25 Daniel Chen
So let's.

00:23:28 Speaker 2
Oh no!

00:23:35 Daniel Chen
This is going to restart. I'm going to another lecture.

00:23:43 Daniel Chen
I'm hoping this doesn't take ten minutes.

00:24:16 Daniel Chen
So we'll be starting with this file in your code space. It says dashboard starter.

00:24:23 Daniel Chen
Like all of your other assignments, you are probably going to copy it into your submissions folder. The way that we have you go through it in this particular class is called dashboard. Qmd.

00:24:46 Daniel Chen
Okay.

00:24:54 Daniel Chen
Hopefully, we can scroll down a little bit and get some of the code running.

00:25:08 Daniel Chen
Okay.

00:25:11 Daniel Chen
If we scroll down a little bit

00:25:13 Daniel Chen
Here is some code we've seen before.

00:25:24 Daniel Chen
We are working with our NHANES dataset, so that's the dataset we have been working with this entire time. We have one hundred and five thousand rows in this particular dataset.

00:25:35 Daniel Chen
And if we look through this, this is the second code chunk.

00:25:40 Daniel Chen
If we go through the actual table that we're trying to calculate, you can see that there is a filtering step. So if I were to run this filtering step, it's not going to work right now. But if I were to go and run this filtering step, I would expect a data set that has less than one hundred and five thousand rows.

00:26:01 Daniel Chen
The things to keep in mind, especially when we are working with how we interpret a table or how we interpret figures.

00:26:13 Daniel Chen
There are a few constraints. Here in our dataset, we are saying, "Hey, we're looking at only ages between twenty and eighty inclusive." We've seen that last week, where we were trying to get the AI to write this type of filtering call for us. Again, be very careful that if you're wanting to include both ends

00:26:34 Daniel Chen
You're either prompting for it by writing greater equal to twenty, or using the actual symbols. This is what I want the filter to be. Or write something that says filter between eighty twenty and eighty, and then go back and modify that code.

00:26:53 Daniel Chen
We're also going to look at income group, but there's something a little bit different in this particular example, where we're saying income group is not going to be one of the low, medium, high values. At least in this part of the code, it's going to be a variable called selected income, and we'll use that as a placeholder.

00:27:14 Daniel Chen
In this particular bit of code

00:27:16 Daniel Chen
And then the other thing that we're doing is, since we're looking at BMI and cycle, those are the two variables that we care about, and so in this particular case, we're going to say let's just make sure that we drop the missing values in those variables.

00:27:40 Daniel Chen
Again.

00:27:42 Daniel Chen
You can choose to drop the variables in the filtering step.

00:27:46 Daniel Chen
Or you can make sure that when you make the actual summary statistic call, you're using na.rm equals true.

00:27:58 Daniel Chen
This piece of the code right here

00:28:01 Daniel Chen
Anytime you are filtering and dropping missing variables, it is also really important that you either document or keep track of them.

00:28:12 Daniel Chen
Where those missing values are being dropped, so this plays a role in the sense that I am saving well

00:28:21 Daniel Chen
Not saving, but if I was to just save this particular part of the data, hey, I'm just curating my dataset that I want to work with, where I'm filtering the rows and maybe selecting only the columns that I want to work with. I care about age, income, BMI, cycle, like those four variables. I'm selecting those four variables. I'm filtering down the rows based off of this and saving it to a new data frame. I save that out to a CSV or Excel file.

00:28:52 Daniel Chen
That's really important to note to the person that you're handing that CSV or Excel file to. It says, 'Hey, I have already dropped the values where BMI and cycle are missing.' You don't want to hand someone a data set and they think it's complete because the actual survey results are complete, or they think the table is complete because you actually dropped those values.

00:29:20 Daniel Chen
So it is really important that if you are dropping values in the filtering step, you pay very close attention. If you are saving it out or reusing it somewhere, keep that in mind.

00:29:32 Daniel Chen
There's no actual rule to it, and I would say if you're

00:29:38 Daniel Chen
If I am thinking about the code that I write, sometimes I drop the missing values in the filtering step. Sometimes I say na.rm equals true in the summary statistic. Sometimes I write it in both locations because I don't trust myself. I think that's okay, but you do have to keep track of when you do report the table or the figure. You do write, "Hey, we drop the missing values"

00:30:01 Daniel Chen
And that typically, if you're thinking about how to present data to a

00:30:08 Daniel Chen
If you're in charge of presenting this data set, once you start talking about missing values and you're dropping them, you should always have in the background as a backup slide or as some other comment.

00:30:21 Daniel Chen
Once you say, "Hey, I dropped the missing," someone's going to ask you how many people were missing, right? When we're thinking about

00:30:30 Daniel Chen
The final project that you're working on, and again, it's very queued towards the way we're grading it. It's very queued towards how you would present this in a job interview.

00:30:41 Daniel Chen
Those are the things that the AI might not necessarily tell you to go and make that calculation. You have to go through the thought process of if I were to go and describe what is happening here, how much of this do I actually understand? And you should be able to prompt the AI.

00:30:59 Daniel Chen
We dropped the missing in this table. You should pick up on the fact that you should also report and do a or at least have in the background. Somewhere around how many people are missing?

00:31:09 Daniel Chen
Maybe that ends up being a figure caption where you can say this the number missing, and that's totally okay and acceptable as well. But these are those little things where you can't just present a table and a figure and just say, hey, this looking at people aged 20 to 80, right? You can't just say that anymore. You do have to report what is actually happening with your data.

00:31:34 Daniel Chen
Then we have a group by and a summarize. The group by is okay. We're not looking at income group right now. We're looking at this variable called cycle, and cycle is essentially if we look at the actual dataset, there are years that are happening in here. We can again, if we need to, either write the code for it or ask the LLM how many unique values are there in cycle.

00:32:00 Daniel Chen
So you can ask it the question again.

00:32:04 Daniel Chen
How do I expect this to work? Maybe it's running like a count, so it's giving me the count with the unique values, or maybe it's just running unique.

00:32:12 Daniel Chen
I have a question on the missing values.

00:32:18 Daniel Chen
Just to confirm

00:32:19 Daniel Chen
You mentioned that in time you're dropping or filtering.

00:32:24 Daniel Chen
Do we want to document this and keep track of where the missing values are being dropped?

00:32:33 Daniel Chen
Maybe this is not the most accurate summary of what you said, but either you put a caption or a comment in your figure, or have some sort of prose, written thing. So we've talked about missing this table, I think, two weeks ago. If you're doing more of an academic presentation

00:32:57 Daniel Chen
Um.

00:32:59 Daniel Chen
It should be listed in the figure caption. You don't always have to present the missingness table, but if you're going to go through the trouble of calculating all of that stuff anyway, what you'll see a lot of times when people are presenting is what you should be doing when you're presenting.

00:33:17 Daniel Chen
Is you have your main presentation, which is I don't know, in this class, it's probably not that many slides, but if you have a presentation that's twenty slides.

00:33:28 Daniel Chen
You'll have a whole appendix backup slide deck after the main presentation. Part of that should be you shouldn't be doing extra work to make. It's not like the goal is to make extra slides, but it's trying to show that you've gone through this analysis and you thought through all of these different problems and sort of branches or small questions. You've already done that work, so you might as well put it in the presentation because it might come up when someone asks a question.

00:34:01 Daniel Chen
Yes. How many people are missing? In this particular case, I am dropping BMI and I'm dropping cycle.

00:34:09 Daniel Chen
If I were to really think about if this is my actual presentation for the week

00:34:15 Daniel Chen
I will probably have a table or figure that says, "Here's how many people are missing from BMI. Here's how many people are missing from cycle. Probably here's how many people have both missing."

00:34:27 Daniel Chen
And again, especially when you're looking at any type of clinical trials research paper, there we talked about Table One last week.

00:34:38 Daniel Chen
The next to Table One, there's typically a figure that says, "Here's how many people were in my research study, and then this many people got filtered out because they didn't meet this criteria, or this many people got filtered out because they did meet this criteria."

00:34:54 Daniel Chen
You'll see that in a lot of research studies, you can actually be too healthy for a research study.

00:35:00 Daniel Chen
You're not sick enough for this, or you could be too sick, and whatever treatment we're trying to work with isn't geared towards that.

00:35:08 Daniel Chen
So there's inclusion and exclusion criteria in a lot of research studies, and it is very common in medical

00:35:15 Daniel Chen
Especially clinical trials papers, where you have the demographics table, but you also have an entire

00:35:22 Daniel Chen
Like literally a flow diagram of how many people are leaving the study. And then you essentially read it from, oh yeah, we started with one hundred and five thousand, but by the time we got to the dataset that we actually care about, it's like ten thousand. And then people will be able to report and people should be able to see where the other ninety thousand people went and why.

00:35:48 Daniel Chen
If you think about the context of why we're even doing all of this, you're

00:35:53 Daniel Chen
In an ideal world, you're trying to make a claim or you're trying to say something about the population that you're doing research on.

00:36:00 Daniel Chen
And so you can only make a claim about the population of who you're actually did the research on, and that again is we'll go through an example again when you're working with LLMs, your mileage may vary if it's giving you the right answer or not, but these are things that when you're saying, hey, I have this figure, I have this table, can you help me write a caption for it, which is again totally fine. Have the LLM try to write a caption for it because sometimes it is a lot of text.

00:36:31 Daniel Chen
But it is really important that when you are writing a caption or reviewing a caption, it's not overclaiming.

00:36:39 Daniel Chen
Like the overclaiming the group that it's actually measuring.

00:36:43 Daniel Chen
And where do you

00:36:46 Daniel Chen
How do you define that? The people that are being dropped.

00:36:49 Daniel Chen
For whatever reason, in this particular case, it's just no value. But it's also, hey, we can't really say anything for people under twenty and over eighty.

00:36:58 Daniel Chen
These are things that are going to be really important when you are looking at any type of analysis. That's also why if you've worked in research before and you've submitted a paper

00:37:15 Daniel Chen
Depending on who you've done research like paper journal clubs with

00:37:20 Daniel Chen
People don't really read like the actual text. When I get a journal paper, the first thing we really do is go from figure to figure. We'll just look at table one and then try to figure out what's happening in table one by looking at the table and the title, then we look at the caption and go to the next figure. After we review all the figures, maybe if you're new to the topic, you'll read the introduction. If you're not, then you'll look at the methods and results. You're typically reading a paper multiple times.

00:37:53 Daniel Chen
Why did I bring that up?

00:37:54 Daniel Chen
Oh 

00:37:58 Daniel Chen
When you're doing a lot of research studies

00:38:01 Daniel Chen
Actually, figures and figure captions are not part of your word count as well. So you do have a lot of leeway to explain what is in here, and that's where you dump in, hey, here's all of the we talked about limitations. Here's all the limitations of what you're looking at.

00:38:16 Daniel Chen
Those have to be spelled out really clear.

00:38:18 Daniel Chen
Clearly, the limitations are important because it affects how you draw the conclusions for what you're looking at. One of the things I keep pounding on in this particular class, or really any coding related course, is the actual code itself.

00:38:43 Daniel Chen
No one really cares anymore. You should be able to generate the code or get something working. That is no longer the really hard part about doing all of this. Getting something that works without running and without actually having red text and an error message is essentially the default now. We don't really expect you to struggle too much with that portion.

00:39:10 Daniel Chen
But the work now becomes okay now that everything actually runs.

00:39:15 Daniel Chen
Is this actually correct? Now you have to do the analysis and thinking around

00:39:20 Daniel Chen
Is this actually correct? I think

00:39:24 Daniel Chen
Even in some of the courses that I've taught, there really is a change with all of the LLM tools. It used to be that we were just grading to see if your code worked and if you got through the whole assignment because you essentially coded through it yourself.

00:39:43 Daniel Chen
You pretty much got most, if not all, of the points for the assignment. Even if some of the interpretation was slightly off, it was an acceptable amount.

00:39:51 Daniel Chen
Especially for grading. Because you did the actual hard part of getting the code to run. These days, getting the code to run is like go fix it and it will run. The bar is not higher or lower. The expectations are okay. We expect the code to run. Now it's all the other stuff around the code that actually has to be correct.

00:40:14 Daniel Chen
That's what I meant last week when I said you're going to be graded a little harsher because, as students, you're probably not used to being graded that way. We're really trying to get you to think about the problem because the mechanics of doing it is supposed to be a little bit easier. You could, in theory, just prompt your way through.

00:40:37 Daniel Chen
So here, for example, I'm running. I'm going through this group by process and you can see here it's it.

00:40:48 Daniel Chen
I believe it is.

00:40:58 Daniel Chen
Interesting. It didn't even use R.

00:41:01 Daniel Chen
Nope, it didn't even use R to read to answer this question. So again, you can see the LLM is going to do what it does to try to give you an answer.

00:41:11 Daniel Chen
What this particular question did was ask how many unique values there are.

00:41:16 Daniel Chen
In R, there's a function called unique. Maybe in R, you can use the count function so you get the number unique with count.

00:41:26 Daniel Chen
The LLM, or in this case, GPT six Luna, just said, "Oh, okay, it's a CSV file. I'm just going to read the CSV file, get the first column and then I will unique it myself."

00:41:41 Daniel Chen
I think that's what's actually happening.

00:41:44 Daniel Chen
I think this is like

00:41:46 Daniel Chen
Get the first column. I think it's get the first column of unique.

00:41:50 Daniel Chen
But essentially, it is going to write its own little piece of code to go and make that calculation.

00:41:59 Daniel Chen
And so now that I have eleven unique values, if I'm looking at this particular piece of code. I should expect around eleven rows in this particular dataset. So again, this is how you don't fully. Essentially, what I'm trying to show you is you need to put yourself in a position where you don't really trust the LLM, even though it's giving you the actual code. So how do you test yourself that this thing is actually correct? And again, you can test yourself by asking it other follow-up questions.

00:42:31 Daniel Chen
That's totally fine.

00:42:32 Daniel Chen
There's a reason why sometimes grading coding assignments is very difficult because there's multiple ways of approaching the same problem. But you can always use that to your advantage by saying there's multiple ways of solving the same problem. So I'm going to ask the same question a slightly different way to make you recalculate it slightly differently, and maybe that'll give you. And if you get the same value, you're a little bit more confident that you did it the right way.

00:42:57 Daniel Chen
So if I did it this way and I said I saw that.

00:43:01 Daniel Chen
I got eleven unique values. Can you make that calculation in R?

00:43:08 Daniel Chen
Maybe it didn't actually dump out the code in R. Let's see. I can read R code a little better than Bash code, and it's going to say, and distinct. If this is the first time you're seeing this particular function, that's a really good use case example for you to say, hey, I'm going to go read what this function actually does. And here it's saying, okay, I'm using the cycle. That's what I asked for, and a triangle is true. That's good. And then it's saying that R also gives me the same exact answer. So I would probably expect 11.

00:43:40 Daniel Chen
But if I don't, then maybe there'll be some other reason why.

00:43:44 Daniel Chen
Then we have summarize. So again, summarize is we're going to be calculating some summary statistics.

00:43:50 Daniel Chen
We're using n, so we're getting the number of rows for each of the 11 cycles. We're going to get the average BMI.

00:43:59 Daniel Chen
And then the way the LLM is starting to write code these days is dropping the groups after each group by summarize cycle. I know I've very briefly mentioned this a couple of weeks ago, but the reason why you see this dropping of groups, or the way I used to write it, is I'll say ungroup right there.

00:44:26 Daniel Chen
Is what ends up happening is once you use this group by statement

00:44:33 Daniel Chen
The data frame that you're working with stays in this grouping mode. So if you were to accidentally take this variable and make another calculation from it, it might do a grouped by cycle when you don't necessarily want that to happen. And that has hurt and bitten people in the past.

00:44:51 Daniel Chen
I think over the years enough of this type of code has been written.

00:44:58 Daniel Chen
The LLM is just starting to write that in now.

00:45:00 Daniel Chen
So that's this particular analysis. That's what we're expecting. But if we're thinking about the whole point of this particular class that we're in, we are in the state where I want to look at the cycles and I want to look at these summary statistics, but I want to filter them by income group.

00:45:25 Daniel Chen
A couple of ways we could have solved this problem is we could have said group by cycle and group by income. We know that there are three income groups, 11 cycles.

00:45:38 Daniel Chen
We can group by both of those variables, and we'll get three times 11 equals 33 rows of data. But again, if we're thinking about presenting it on a dashboard or on a report.

00:45:50 Daniel Chen
Or in a figure.

00:45:52 Daniel Chen
We probably don't want 33 rows of data, just filling a page, and so maybe we're trying to say, hey, I want to give the user an interactive filter so we can hone in on one particular group at a time.

00:46:07 Daniel Chen
So that's what's happening here.

00:46:11 Daniel Chen
So I'll run all of the code, and then we'll take our first break. But the way that that's happening is we are essentially.

00:46:19 Daniel Chen
So before, where we might have said low income, that was the actual text that was happening. Here, if this was the actual text that was happening

00:46:32 Daniel Chen
It's running it as hold on

00:46:35 Daniel Chen
It's printing it in pretty print. I actually need it in the less pretty print.

00:46:41 Daniel Chen
If we were to do it that way, you can see that we did get eleven rows. That's what we expected. We have eleven cycles. And then we have our three columns for the things that we actually cared about calculating: the number and the actual BMI, and then the actual cycle value itself.

00:46:58 Daniel Chen
So this particular table is just looking at low income, less like that particular strain. That's what's actually written in that column.

00:47:08 Daniel Chen
And that's okay. Maybe that's what you're looking at, but you might end up in a situation where you want to look at all the different values. So maybe the medium income and high income. Do you copy paste this code three times to look at those three separate tables, or can you pull out this particular filter that you're using?

00:47:31 Daniel Chen
Save it to a variable, and then it becomes a really simple and clear location. Hey, I'm putting a placeholder for a type of filter.

00:47:42 Daniel Chen
And this is something that I want to modify. You're giving yourself an easy place to make changes to your code. The main takeaway here that I'm trying to show you is I can have a variable called selected income.

00:47:56 Daniel Chen
And then I can use that variable to do this particular filtering.

00:48:00 Daniel Chen
And that's what makes your code a little bit nicer because if I wanted to use a different income variable

00:48:09 Daniel Chen
All I have to do is find this particular line here and change that value, because what ends up happening is sometimes the filter part of your code is really complicated and you want to

00:48:22 Daniel Chen
If you know this is a variable that you're going to constantly be changing, then pull it out of the complicated part of your code. So then all of your controls, essentially the things you want to tweak, are in one place and separate from where it's doing all of the calculations.

00:48:38 Daniel Chen
So take a five-minute break. We'll come back. I'll review the whole.

00:48:44 Daniel Chen
Control leaving breadcrumbs portion.

00:48:49 Daniel Chen
When we come back, so come back at fifty-four past the hour.

00:49:43 Speaker 3
Yes. I was wondering if I was ever sent to whoever is the leader.

00:49:51 Daniel Chen
Did you wait? I thought I sent it.

00:49:55 Speaker 3
You sent an email, but you only said to add myself.

00:49:59 Daniel Chen
Because I don't know the rest of your group.

00:50:04 Speaker 3
I sent you an email giving you my username, but I didn't want to.

00:50:09 Daniel Chen
I have no control over that. That's sort of the problem. Because it's not my repository.

00:50:19 Speaker 3
Just for the assignment, I was gonna do what I did for a milestone, but then I didn't want to. I wanted to switch groups.

00:50:27 Speaker 3
So I wanted to see what the actual project was and not what I did.

00:50:31 Daniel Chen
Before. I would.

00:50:35 Daniel Chen
Yeah.

00:50:37 Daniel Chen
They're right here.

00:50:39 Daniel Chen
I don't know where your fourth group member is, but he was here last week. Yes, I think they're the other two group members. If they're added, they can add you.

00:50:51 Daniel Chen
I'm hoping that works.

00:50:55 Speaker 3
So not sure.

00:50:57 Speaker 3
On my tablet, it still says that the mouse is missing.

00:51:00 Speaker 3
So I

00:51:02 Daniel Chen
That's hold on, let me just double check because milestone two is missing right now.

00:51:10 Daniel Chen
Because you just submitted it last week.

00:51:19 Daniel Chen
Milestone two hasn't been graded yet.

00:51:21 Daniel Chen
I'm just not sure, but your last name is Jessa.

00:51:27 Speaker 3
J-E-S-S-A.

00:51:31 Speaker 3
Because I didn't submit anything, I didn't have.

00:51:34 Speaker 3
Cool.

00:51:37 Daniel Chen
Okay.

00:51:42 Daniel Chen
Where do we leave off? We left off on this giant block of code.

00:51:48 Speaker 2
Let me make this a little simpler.

00:52:14 Daniel Chen
In reality, you could write your code like this, which is here's the little placeholder that I want in my variable. I'm calling it selected income group, and then down here you're essentially using it as a placeholder in your filtering code.

00:52:31 Daniel Chen
This is totally acceptable, a way of doing it. The reason why all of this other stuff exists is essentially we're saying

00:52:41 Daniel Chen
If we look at it, drop all of the missing income group values because we know there isn't an A value in there.

00:52:49 Daniel Chen
We're getting the unique

00:52:51 Daniel Chen
The unique values from the income group: low, middle, high.

00:52:59 Daniel Chen
So if I were to go and run this code piece by piece

00:53:06 Daniel Chen
Here's all the income groups, like the entire column. That's all of the 105,000 values, and it stopped printing it out. That's the entire column of values.

00:53:17 Daniel Chen
We are then saying, "Hey"

00:53:19 Daniel Chen
You can see a bunch of missing values in there. Give me the same column of values without the missing. We should expect less than 105,000 values in there.

00:53:28 Daniel Chen
And then from there, the code is going to say, "Give me the unique values from that." So all that's doing is, "Okay, here are the possible values that exist in this particular column."

00:53:40 Daniel Chen
And then it's saying, let's go and sort it. Again, sorting doesn't mean anything in this case because it's not sorted.

00:53:47 Daniel Chen
It's sorted alphabetically, not sorted by the actual low, medium, high.

00:53:53 Daniel Chen
So that's creating this particular variable of saying here are all of the possible valid income groups in this particular column.

00:54:03 Daniel Chen
The code right here is saying.

00:54:06 Daniel Chen
You gave me this income group that you're trying to save to a variable is what you typed in here.

00:54:13 Daniel Chen
One of these three possible values. That's all that's happening in this particular piece of the code here. It's checking to make sure that whatever you typed in already exists.

00:54:27 Daniel Chen
Could you get away with code like this? You absolutely could, but nothing stops you from writing code like that, which says low with a lowercase l instead of a capital L, and if you were to run that, you'll end up with an empty table because it was string matching off of a lowercase l instead of a capital L. So a lot of the code that you'll see, especially a lot of the code that the AI will generate, will be code that looks like this. One of the telltale signs is if you see an if word.

00:55:02 Daniel Chen
All it's saying is, you have all of these income groups. Is the value you just selected one of the possible values in that list of income groups? If that's true, then set that actual variable.

00:55:17 Daniel Chen
So that's what's happening. And then you could write other code, if the value I have is not in there, just throw a big red error and stop the code. That's very defensive programming. That is the type of code a lot of the AI will start writing if you start prompting for these things. I'm guessing it's because the training set that all of these LLMs are trained on is when it's trained on our code. It's probably trained on our package code, and our package code has a lot of testing checks in there.

00:55:51 Daniel Chen
So again, if you get confused why all of this stuff exists, copy paste it into

00:55:59 Daniel Chen
Copilot and have it explain to you why this exists. The short answer is it's really checking to make sure that you're giving it a valid set of values.

00:56:10 Daniel Chen
But if we really want to simplify it, you can write your code this way

00:56:14 Daniel Chen
And hopefully it's a little clearer. That's saying hey, I'm just pulling out a value out of my filter process and using it as almost a convenient place where I can make changes.

00:56:29 Daniel Chen
Other places where this could be used is you can say age.

00:56:35 Daniel Chen
And then again you can say you can create a variable called age lower gets twenty, and now you have a somewhat more convenient place to say to change the lower bound of age.

00:56:49 Daniel Chen
So now I can you know maybe I want to look at age thirty and to eighty.

00:56:55 Daniel Chen
Hopefully, if I run this, the values will be a little bit different.

00:56:59 Daniel Chen
So the first value said twenty eight point eight, and now it's twenty nine point three. That is a different underlying data set that we're working with.

00:57:10 Daniel Chen
And so again

00:57:11 Daniel Chen
A lot nicer if you have code that has something like change your filter values here. You can have a piece of your code that sets all of the little knobs that you might want to tweak.

00:57:26 Daniel Chen
And as long as you update or run that piece of the code, all of the code below can update along the way.

00:57:33 Daniel Chen
And again, the way that works is you first have to make sure that the code here works the way that we expect. It is filtering based off of some things. Maybe as you start working on it, you're going to have questions around what happens if it's just the twenty year olds or just the thirty year olds?

00:57:52 Daniel Chen
Maybe people who are retired, which is greater than .65.

00:57:59 Daniel Chen
You can leave those placeholders for yourself in your actual code. And again, if you think about where we're going in today's lecture, this becomes a placeholder for a larger dashboard. You can have a dropdown that says, 'Hey, I'm only going to let you toggle and pick the valid income groups,' or maybe this becomes a slider that has a

00:58:24 Daniel Chen
Let's set the lower and upper bound of something.

00:58:30 Daniel Chen
So if we keep going through this particular example, here's our table.

00:58:35 Daniel Chen
Right now, our table is. Let me just don't want to accidentally not run code.

00:58:49 Daniel Chen
So this table represents our low income.

00:58:55 Daniel Chen
Low income, what is it? Income group, and age from twenty greater equal to twenty and less than equal to eighty.

00:59:05 Daniel Chen
So for each particular cycle, that's what we have.

00:59:10 Daniel Chen
We can also now that we're working with the same dashboard summary dataset, we can also make a visualization for it.

00:59:19 Daniel Chen
And I'm hoping it shows up.

00:59:24 Daniel Chen
So here's the actual visualization. We are looking at cycle. We're looking at mean BMI. We're having a line. So here's the actual line. The lines have these nodes on it. There's a point, and then we have all of this other stuff around the data set.

00:59:47 Daniel Chen
So first thing

00:59:51 Daniel Chen
When we are looking at this particular data set, one thing we want to watch out for is whether the title represents what we're actually measuring. One of the really important things now is since we've taken out and made the income filter sort of like this parameter that we can change.

01:00:17 Daniel Chen
Low, medium, or high.

01:00:19 Daniel Chen
We have to make sure that there's a piece in the code for the visualization that also matches that output.

01:00:27 Daniel Chen
So we talked a little bit about titles last week.

01:00:35 Daniel Chen
Two weeks ago, in our visualization lecture.

01:00:39 Daniel Chen
It's not just mean BMI for low income group anymore. There is a way to say mean BMI for whatever that particular variable value is.

01:00:50 Daniel Chen
This is nice because whatever this value was is also the same exact value in the actual data set. So sometimes you might have to create a new column that says, especially when you're recoding values from a codebook.

01:01:06 Daniel Chen
This might actually be low in the income variable. It might be coded as the value of one, so you don't really want your code or your title to say mean BMI for one.

01:01:19 Daniel Chen
You want it to say mean BMI for low income like that.

01:01:22 Daniel Chen
So you might need to do some variable or new columns or recoding such that you can take the actual text directly from.

01:01:36 Daniel Chen
From your dataset or the variable that you're using, and you plop it right into the title of your figure.

01:01:47 Daniel Chen
What that also means is if we take a look at this, and we're saying actually I don't want to look at low income anymore. I want to look

01:02:00 Daniel Chen
Let me just for my sake, I'm going to.

01:02:17 Daniel Chen
So here are all the three different values that we can use. For example, we want to look at middle income.

01:02:23 Daniel Chen
I can replace this part of the code and run it, and then again make sure that you run through all the other pieces of your code. In this particular case, if we run the figure, you'll notice that the figure actually changed. It jumped a little bit, and then the title is actually correct. So this is again. There's a couple of things going on. We have our original code. Make sure that this works for one of the variables that you care about. If it's a variable that you want to change

01:02:51 Daniel Chen
This process of creating a variable, like extracting the variable, so you have a nice convenient place, like a parameter that you can quickly change. This is what I meant by refactoring your code. Whereas before, the word middle income would have been here. And the word "middle income" would have been

01:03:12 Daniel Chen
Been here. You can see, it's now hard coded, like it is exactly that text in multiple places in your report that you're trying to generate.

01:03:22 Daniel Chen
But if you have this feature where you want to change a variable and then generate a whole another report depending on what you're looking at, you don't want to do a find and replace through your code. That is one of the worst ways of making sure that.

01:03:37 Daniel Chen
Your code is actually up to date for what you want. So anytime you feel like you now have to do this whole find and replace process, that is your cue to make sure that whatever code gets generated

01:03:50 Daniel Chen
The find the words that you're using for find and replace all get filled in with a particular variable

01:03:57 Daniel Chen
And that way, when you make the change in one place, it automatically fills in the places for everything else.

01:04:05 Daniel Chen
So that's refactoring your code. This part right here becomes the precursor, and that's the goal of this week's assignment. This right here becomes the precursor for all of your dashboarding needs, and I'll show you all of the other components that we can use for a dashboard in a bit.

01:04:22 Daniel Chen
So now that we have this particular figure, we're looking at middle income. I'm making sure that the title is using a variable, so it's up to date. I'm making sure that I'm rerunning all of the code, so all of the changes that I've made are.

01:04:36 Daniel Chen
Is saved

01:04:38 Daniel Chen
Save the actual file, and then rerun all of the code. Whatever set of checklists you need to make sure that whatever changes you've made is up to date.

01:04:55 Daniel Chen
So a couple of things with this particular figure, and this is where an AI can go through this process very quickly. This is where you need to be very careful and really evaluate what is happening in the output that's going on. I'll have the table down here along with the actual image.

01:05:22 Daniel Chen
Is there anything that might be deceptive in either the table or the figure? They both represent the same thing, but sometimes people see things slightly differently.

01:05:33 Daniel Chen
Is there anything that might be deceptive?

01:05:40 Daniel Chen
The y-axis is not starting from zero. We've talked about that. Is this a change in BMI for middle income? Is this a really big change or a really small change? It is exaggerating the BMI changes. Yes, we did talk about that.

01:05:56 Daniel Chen
So that's something we might want to think about.

01:06:00 Daniel Chen
And again, it is very deceptive because it doesn't start with zero. So we definitely want to keep that in mind.

01:06:07 Daniel Chen
Is there anything else that might happen? Even if we change the values

01:06:13 Daniel Chen
You're missing the COVID years. So there's a giant set of years that are missing right here. That is another problem with the visualization. It might not be a problem necessarily with the table. But if you're trying to present this as here's the changes over time, and you have it looks very clear that each one of these lines each one of these dots is one year apart.

01:06:38 Daniel Chen
This part right here ends up being very deceptive because it just seems like oh yeah, it's just slightly going up over the course of three years, versus oh no, you just don't have that data. It is very deceptive because the line segment looks like it's one year when it's really like three years.

01:06:55 Daniel Chen
Couple ways of dealing with that.

01:06:57 Daniel Chen
In the past, what I've done is I've put in

01:07:01 Daniel Chen
I've inserted empty rows. That's a cycle.

01:07:06 Daniel Chen
What would this say?

01:07:10 Daniel Chen
Nineteen twenty one, and I will leave everything as N A. And then essentially, when this figure gets drawn, it just becomes a dotted line. But you have the empty space.

01:07:21 Daniel Chen
In there to showcase hey there was a span of time that we have missing values

01:07:26 Daniel Chen
So that's something that I've done. Again, you can prompt the AI to say hey we're missing some years here, they're missing. Can you insert the missing years or the missing cycles, and then in the figure put in a dotted line, and then in the table put in NAs in there as well? So again, just because you drop the NAs doesn't mean that NAs are.

01:07:47 Daniel Chen
Don't belong in some of the tables that you report. Here's an example of even though I dropped NAs for the mean BMI count and the cycle

01:07:59 Daniel Chen
Maybe you want to put it back in, and maybe that's because the cycle actually does have the COVID years. And when we said drop the NAs, something happened there. So filtering your data whenever you end up in a scenario where oh wait, what's happening here?

01:08:17 Daniel Chen
Couple of reasons. It's because it's not in your dataset. Why is it not in your dataset? Is it because you dropped the missing values, or did it not actually make it in there? Those are two fairly subtle things that are happening with this particular figure.

01:08:32 Daniel Chen
The other thing that's also a little bit.

01:08:43 Daniel Chen
So if I were to go and rerun all of this.

01:08:46 Daniel Chen
The numbers are going to change, and if I run this, you'll kind of see

01:08:51 Daniel Chen
The other thing that's kind of deceptive when you're doing this type of reporting. This is why you want to make sure that the y-axis is fixed. If it's not at zero, then make sure that it's fixed within a certain range.

01:09:02 Daniel Chen
It's because when I switched to a different income group, the line did change, but so did the axis. So it's hard to tell. Is this even though both were on this somewhat overexaggerated increasing slope over the years?

01:09:23 Daniel Chen
You don't know if this increase was over 10 BMI points or 2 BMI points for the variable you're looking at.

01:09:33 Daniel Chen
Because the y-axis not only isn't starting at zero at a common point, it's not even starting at like.

01:09:40 Daniel Chen
A fixed common point. It would even work better if this was fixed at twenty. And as I change the income group

01:09:50 Daniel Chen
At least the bottom is not moving. So the general trends of the lines, you can actually compare them. Right now, all you can say is that it's kind of deceptive because it's not starting at zero, and they all look like they're trending up, and they all look like they're trending upwards at the same amount. The y-axis range is changing as each figure is getting updated. So you end up with this other problem in terms of it looks like the general trend is in the same direction.

01:10:25 Daniel Chen
But you completely lose how much of the magnitude is actually changing over the years. And again, if we ground this all at BMI zero, it's almost like the BMI is not changing at all. Because twenty to thirty is a very small change throughout the years.

01:10:52 Daniel Chen
So let's.

01:11:01 Daniel Chen
This is where I'm doing a slight detour.

01:11:10 Daniel Chen
Okay.

01:11:18 Daniel Chen
So you have the option. This kind of did update. That's fine. Did my update in here? No.

01:11:25 Speaker 2
So this is something you can aim for.

01:11:31 Daniel Chen
It again. This is not going to work as expected inside code spaces. The reason we refactored those variables out is that it essentially sets your code up where you can create a proper dashboard.

01:11:46 Daniel Chen
So what was one of the variables that we refactored out? We refactored out this income group.

01:11:54 Daniel Chen
And there's a couple of things we can do with that refactored out variable. Maybe we can have it set up as a checkbox group, and there is another one like a select or select multiple. We can select multiple things.

01:12:08 Daniel Chen
So

01:12:10 Daniel Chen
One of the things you want to work towards is get your code working. If you go back to that part of the textbook where we talked about one, what is one of the controls you want to go and modify?

01:12:24 Daniel Chen
Think about I want to change the income group.

01:12:28 Daniel Chen
Refactor out that variable so it's one variable. When you manually change the value, the rest of your code can update.

01:12:39 Daniel Chen
Once you get everything working in that state, it becomes really easy to say, "Hey, I want all the unique values of income group to show up as different options that you can select." And what this gives you is now the user has instead of having to change the actual code to look at some of your output, they can say, "Oh, I want the low income group," and now the text for low income group can automatically get inserted into the rest of your code.

01:13:11 Daniel Chen
Do we have a bigger example?

01:13:14 Daniel Chen
So that's an example of a checkbox group. Now this becomes this whole other discussion around what do you want the user to actually interact with your visualization?

01:13:28 Daniel Chen
A checkbox group I would say works pretty well when you have about three options. You might have seen checkbox groups when you're

01:13:36 Daniel Chen
Online shopping, and you're trying to say I want to filter on brands, and it's a big checkbox of brands that you can go and select.

01:13:43 Daniel Chen
That's one way of doing a particular filter. That's essentially the same thing that we're doing here. Here is a checkbox group of all the income groups, and I want to filter based off of those income groups.

01:13:55 Daniel Chen
What's nice about Shiny and a lot of these dashboarding platforms is you're not limited to just checkbox groups. The problem you have right now is you have some options and you want to present those options to the user, so the user doesn't have to type in that field. Because again, what happens if the user types in low income with a lowercase l instead of capital L? The word is not even low income on its own. It's low space income parentheses less than one point three.

01:14:25 Daniel Chen
And then middle income is middle space income without a number, and then high income is high income parentheses like another number. So it's not even consistent, and you don't want the end user to manually type that in. You can imagine if you were online shopping, and instead of a checkbox group, it was just a text field where you wanted to sort on brand. If you wrote Lululemon with a lowercase L, you got no results, and then you put a capital L and then you get the correct results.

01:15:02 Daniel Chen
I'm trying to think of a brand that might have a capital letter in the middle of a word. You can imagine that would be absolute havoc if you actually have to write exactly the right string that exists in the dataset.

01:15:16 Daniel Chen
And so these user interface pieces

01:15:21 Daniel Chen
Help with essentially making typos for the user.

01:15:28 Daniel Chen
Other things. So again, you're bringing. These LLMs. Once you give it, hey, I want to make a shiny application. Here's the documentation for the shiny application.

01:15:41 Daniel Chen
You can start using the documentation site to help you plan out how you want your application to look and feel. Here's an example of a dropdown. Instead of a checkbox group, you have a dropdown.

01:15:54 Daniel Chen
This is really useful if you have.

01:15:56 Daniel Chen
Honestly, a lot of options that you don't want the user to scroll. So what ends up happening if you really think about the online shopping experience, it's not necessarily that you do have a checkbox group

01:16:10 Daniel Chen
But they don't always immediately list out all of the brands. It's probably collapsed somewhere, and it helps your experience where you don't have to constantly scroll. If you don't care about the brand, you can directly go to a filter that you care about, like maybe it's cost, and you care about the cost slider, and so you don't need to sift through or scroll past the hundreds of brands as you are doing online shopping.

01:16:37 Daniel Chen
Checkbox groups are select. Dropdowns are useful if you have a bunch of options.

01:16:44 Daniel Chen
You're giving the user the ability to click a particular option, so they don't spell anything wrong.

01:16:50 Daniel Chen
But if you have a lot of options and you don't want them all immediately displayed on the page, you might want a dropdown.

01:16:58 Daniel Chen
And dropdowns work in multiple ways. So maybe like a checkbox group, you can have a dropdown that allows two selections.

01:17:04 Daniel Chen
The code we wrote only really works for a single income group. You could modify it so it can take one or more income groups. In that case, you need some type of input component that allows you to select multiple things. A check box group allows you to select multiple things. You can have a special type of select dropdown that also allows you to do that.

01:17:29 Daniel Chen
For some

01:17:35 Daniel Chen
And for some dropdowns, if you really have a lot of things to pick from

01:17:44 Daniel Chen
There is another type of dropdown called a selectize dropdown. What this allows you to do is it actually has search built into it. This is the example I usually use if you're trying to filter based off of U.S. States, there's like 50 U.S. States plus the territories.

01:18:07 Daniel Chen
And you don't necessarily want someone to scroll through the whole list of 50. You can make life a little bit easier by having a search feature on it.

01:18:20 Daniel Chen
One of the places that I wish this was applied more around the internet is when they have that little drop down for the country code for putting in your phone number. Sometimes you might get lucky where it's auto plus one is the first one that shows up, but sometimes it's sorted by the country, and so you have to scroll down to the C or the U just to get to the plus one portion. It would have been nicer if I could just type in Canada and hit enter.

01:18:50 Daniel Chen
So these are sort of like little visual UI things

01:18:55 Daniel Chen
Once you know these things exist, you get annoyed about how certain things are implemented on the internet.

01:19:02 Daniel Chen
And again, for selectize

01:19:05 Daniel Chen
The searchable dropdown, you can

01:19:09 Daniel Chen
What is it?

01:19:11 Daniel Chen
You can have it select multiple options as well.

01:19:18 Daniel Chen
So how does that fit in to what we just talked about? If you did the work to make sure that your code works where you have these parameters, you can see.

01:19:46 Daniel Chen
If I were to replace that part of the code with one of those user interface dropdown buckets

01:19:56 Daniel Chen
It can essentially fill in that string for me.

01:19:59 Daniel Chen
And then you are slowly working your way up towards an interactive report or an interactive dashboard.

01:20:09 Daniel Chen
So the first step again comes down to being able to identify your research question. Why are you doing this? We're trying to look at BMI trends over time, so that's our research question. Make sure that the table and the figures are correct. We probably have to fix something up with the axes on both x and y.

01:20:33 Daniel Chen
And then here is an example of, I want to be able to toggle between the different income groups. Let's pull that out as a variable, and this becomes a really good placeholder.

01:20:44 Daniel Chen
If we want to go and build an actual dashboard, the way this will look in code is there's a select input. There's a bunch of stuff around here for doing shiny things. But fundamentally, it is here's the drop down that we have.

01:21:04 Daniel Chen
Select options below that ends up being this piece of the text there. Here of all of the options. So when I click, when I have choice one A

01:21:16 Daniel Chen
The code itself is going to be like one A. So you can control what the user sees and what your code sees.

01:21:23 Daniel Chen
And then down here, all this is doing is whatever I selected, just print it out onto the screen. But instead of printing it out on the screen, you can save it to a variable and then reuse that variable.

01:21:41 Daniel Chen
This piece right here is the fundamental part to getting all of that working.

01:21:47 Daniel Chen
Again, code spaces doesn't necessarily make running shiny applications very easy for you. Our next break, I'll demo what this will look like if you had the

01:21:59 Daniel Chen
If you were to run it locally on your computer with shiny. But there's a lot of internal moving components just to get it to this point. And once you get it to this point, you can. As far as this class goes, that's where we're essentially stopping.

01:22:14 Daniel Chen
But it sets you up for doing all of this other interactive work if that's the route you're planning on taking, like a particular visualization or interactive piece.

01:22:28 Daniel Chen
Cool.

01:22:40 Daniel Chen
I think I am.

01:22:43 Speaker 2
Give me one second.

01:22:53 Speaker 2
All right.

01:22:56 Daniel Chen
This is what it looks like if we were to make this an actual dashboard.

01:23:04 Daniel Chen
Without looking at the code

01:23:07 Daniel Chen
We have.

01:23:09 Daniel Chen
Here's our little dropdown. So if we think about the code that we were just working with, we refactored where we put this income group variable. It has all of the unique values in here.

01:23:22 Daniel Chen
Again, we can fix the low

01:23:24 Daniel Chen
Middle, high ordering

01:23:28 Daniel Chen
But we have a visualization and we have a table that is associated with whatever we have selected. Essentially, this dashboard view is what you just saw in the Quarto document, except now instead of manually changing the string for the income group

01:23:48 Daniel Chen
We have a little dropdown for it.

01:23:51 Daniel Chen
If this is what you're trying to present, maybe this is a little bit easier to present at a meeting.

01:23:56 Daniel Chen
Go for it. But you'll see that there is a lot of other interpretive text with the figures and tables and things like that. So even in a lot of dashboards

01:24:11 Daniel Chen
Do think about where would be a good place to put in findings and where the data source is coming from.

01:24:20 Daniel Chen
Always think about that. Sometimes it might just be another tab up here. If you're thinking about how websites work, there might be an about page where you can click on about and then list all the limitations there. That's one way.

01:24:33 Daniel Chen
We're not really doing a dashboarding course, but that's one way you can handle that type of problem if there's a lot of text you want to write.

01:24:39 Daniel Chen
But if we look at the actual code

01:24:47 Daniel Chen
The parts that are there's a bunch of stuff in here that we've seen before. All of this.

01:24:58 Daniel Chen
All of this what we've seen in our Quarto documents. This loading up the actual dataset.

01:25:06 Daniel Chen
We even have the same group here, where give me the list of unique income groups. So that part of the code is exactly the same as before.

01:25:14 Daniel Chen
There's a couple of stuff now that is shiny specific. So there is a website. This website itself has a user interface. This is known in the shiny world as a sidebar interface, where you have something on the left hand side that collapses and something on the right hand side that shows figures.

01:25:36 Daniel Chen
Think of this again as a Quarto document. When you hit render

01:25:42 Daniel Chen
And you get the HTML document, it's just the HTML document formatted slightly differently. That's probably the easiest way to look at it. So in Quarto, you have the YAML header at the top that gives you the title.

01:25:54 Daniel Chen
Shiny has a slightly different way of writing it, but somewhere in here you'll see select input.

01:26:02 Speaker 2
And that corresponds to where to go.

01:26:10 Daniel Chen
Zoomed in a little too much.

01:26:14 Daniel Chen
We have a section here called select input, and it's the income group. That is the text that's here. The choices are the unique values.

01:26:25 Daniel Chen
When the application loads up, we say just start with one of the options loaded up. The reason for that is if our data is depending on a value for a particular variable, if we don't select anything, the variable becomes NA, and then nothing renders because you told it to filter on nothing. So typically, you want the application to start up with something loaded, and sometimes you can be really specific or strategic with what that something is.

01:26:53 Daniel Chen
If you've discovered something interesting about your dataset, you can make that initial state.

01:27:02 Daniel Chen
That interesting thing that you found, or if you're going to be specifically talking about the low income group

01:27:08 Daniel Chen
You can just set it up where the first thing people see is this low income group.

01:27:13 Daniel Chen
So there is this option for what gets selected when things first start up, and then you can see there's ways to put in arbitrary text. In here, you can see adults 20 to 80 in the prepared NHANES data set. That is literally here in the actual code.

01:27:29 Daniel Chen
So there's a bunch of other stuff here. Cards is how shiny lays things out.

01:27:36 Daniel Chen
But if we look at what the actual calculation is

01:27:40 Daniel Chen
Minus this other set of words that are happening. If we look at this block of code, that is exactly the same code we just had in our Quarto document. This is fundamentally.

01:27:49 Daniel Chen
What gets computed?

01:27:51 Daniel Chen
There's other new words that you probably haven't seen before. That's shiny specific. That's okay.

01:27:58 Daniel Chen
But as far as what we've already covered in class, we've covered this part of the code you've seen for a couple of weeks already.

01:28:11 Daniel Chen
With the help of LLMs and AI

01:28:14 Daniel Chen
The most important thing for you right now is to find the parts of the code that you understand, and then branch out from there. I understand what's happening here, or maybe you don't, and you need a refresher. That's okay. But then you can also say, okay, now that I understand what's happening here, what is happening with this new word I haven't seen before? And that's how you can slowly start learning new components as you go.

01:28:37 Daniel Chen
But if we look at the code here, this is exactly the same code, or almost exactly the same code that we had before. The only difference is now we're using input selected income instead of the selected income variable.

01:28:50 Daniel Chen
And it's input dollar sign because it's part of the shiny interactive component. The main takeaway is exactly the same. We have this dashboard summary data set that we want to calculate. It's based off of something that we're getting from income group

01:29:11 Daniel Chen
And that's how the

01:29:13 Daniel Chen
Base data frame is getting changed, and if we look at our code here, we have some type of dropdown, or in this case, I call this a very manual dropdown.

01:29:30 Daniel Chen
We have a dropdown, and here's all of the filtering code we have, and this is where that gets inserted.

01:29:39 Daniel Chen
The other way that this works is. We are doing all of this data filtering. We're saving it to a variable called dashboard underscore summary because we use it for the table and the visualization.

01:29:55 Daniel Chen
So we have the same thing that's happening here. We have this variable called dashboard summary, and there's an output for a summary table, and we're using it. There's also an output for plot, and all of this code for the plot is exactly the same plotting code that we just saw.

01:30:11 Daniel Chen
On the Quarto document

01:30:14 Daniel Chen
We're using Dashboard Summary. There's a little bit of difference in the syntax because it's shiny. It's Dashboard Summary with round parentheses. But again, those are much smaller details. If we're just looking at how this is all pieced together.

01:30:29 Daniel Chen
This is exactly the same code as the Quarto document down to the variable that's being used for the title. It's still able to pull from what the user selected.

01:30:42 Daniel Chen
Again, how do we get to here? There is a whole course around Shiny. How Shiny works. I can talk.

01:30:50 Daniel Chen
We're supposed to have another break, but I can give a little lecture about how all the Shiny components link up.

01:30:59 Daniel Chen
But you still have to get to this initial state of I still have a research question. I still have to process my data. I still need a table. I still need a figure.

01:31:09 Daniel Chen
Things still need to make sense. I still need to know why something's happening. I need to make sure that the figure is actually not misleading in any way. You still start off in this mode before you slowly migrate to an interactive dashboard. Assuming that's even what you want, right? Sometimes it's totally valid to say, "Hey, this is a report for low income, and that's it. That's all I care about, and that's all you need, and you don't need this to be an actual."

01:31:39 Daniel Chen
Interactive dashboard.

01:31:42 Daniel Chen
Okay.

01:31:45 Daniel Chen
There's a chance that I screwed up the break thing, but let's come back at forty past the hour. So let's take five minutes. I'll do another recap. We'll talk a little bit more about Shiny. I'm going on a small tangent, and then we'll work on the actual homework summit for this week because there is some code refactoring stuff that's happening.

01:32:21 Daniel Chen
Correction for the recording

01:32:28 Daniel Chen
And this got brought up, which is actually like reading code and thinking about and not paying attention to what I'm reading. So if I go here

01:32:38 Daniel Chen
So I refactored out just the really simple part of the placeholder. If we go back to the original code.

01:32:49 Daniel Chen
When I talked about this, I actually misstated something. If we come here

01:33:01 Daniel Chen
Isn't there an uncomment remove comment?

01:33:09 Daniel Chen
If we come here

01:33:10 Daniel Chen
And you can see, if I run this block, we have all of the possible values.

01:33:17 Daniel Chen
The value that I pick.

01:33:20 Daniel Chen
There's some type of check in here, and this is what I misread.

01:33:23 Daniel Chen
And then we get to see what the value is picked out.

01:33:26 Daniel Chen
If we change this into something that doesn't exist

01:33:30 Daniel Chen
You can see that it doesn't. I said that there's checks and it should error. What ends up happening is you end up with this value that just says high income.

01:33:41 Daniel Chen
And the reason why that works is if we go through the code here, and we can even say it, and then we'll see what the AI gives us.

01:33:50 Daniel Chen
We have all of the possible income groups: high, low, middle.

01:33:57 Daniel Chen
And we human typed something, save it to a variable called selected income. So this part that I have selected here is if what I've typed exists in this list.

01:34:10 Daniel Chen
Does it exist? Yes or no? True or false?

01:34:14 Daniel Chen
In this particular case, what I just have selected, the answer to that is false. It does not exist in that list.

01:34:20 Daniel Chen
But the code actually has this exclamation mark in front of it, so does it exist? I'm going to flip it from no to yes.

01:34:31 Daniel Chen
And the reason why I'm flipping it is because I want to do something special if you don't find a pre-existing valid income group.

01:34:42 Daniel Chen
And what's happening here is if I type something that doesn't exist, like isn't a valid piece of code.

01:34:49 Daniel Chen
Then, what I'm going to do, or what the code here says, is you have all the valid ones. Take the first one. The first one just so happens to say hi.

01:35:00 Daniel Chen
So that's what's happening here. If I misspecify what's happening here, it's not really stopping and throwing an error. It's pulling out the first value.

01:35:10 Daniel Chen
So that's why if I were to type something wrong and go through this entire process.

01:35:18 Daniel Chen
Nothing is failing, which is kind of good. The default option is essentially high.

01:35:25 Daniel Chen
And I was mentioning during break. There's, is this good or bad? It's kind of like

01:35:33 Daniel Chen
Where do you want things to stop?

01:35:35 Daniel Chen
If this was not a dashboard and this was an actual report where I had to type something in, I would absolutely write my code in such a way.

01:35:48 Daniel Chen
If this, if you don't find this

01:35:58 Daniel Chen
If I had misspecified something, what I actually want is for the code to just stop. If this was a report, that's a pretty reasonable ask out of a report.

01:36:10 Daniel Chen
If this was something that was on the internet, this is probably not a reasonable thing on the internet.

01:36:16 Daniel Chen
You can imagine if.

01:36:17 Daniel Chen
You were trying to type in any type of e-commerce website, and you mistyped something. All of a sudden, the entire site crashed. That is like a terrible user experience, where you would have to spell Lululemon wrong with a lowercase l. Now you have to refresh and navigate back to the page. You don't want that to happen. So there are cases, especially if it's a user interface or a web interface, you want a default value so things just don't completely break on you.

01:36:45 Daniel Chen
That's what's happening here.

01:36:47 Daniel Chen
It's setting a default value. Because of this square bracket, we're pulling the first value out as the default. Maybe you're picking the middle, and you can do that as well. You can set that to three, and that'll pick the middle value out because the middle is item number three in this particular list.

01:37:07 Daniel Chen
The way you can check that is

01:37:14 Daniel Chen
The way you can check that is okay. I typed something wrong here.

01:37:19 Daniel Chen
And I get rid of this stop feature.

01:37:23 Daniel Chen
It defaults the middle.

01:37:25 Daniel Chen
Your code goes through the entire flow. But again, this is why looking at your reports and figures is really important because you should be able to catch that the title or figure is not what you expected. If I typed in low and you verify you.

01:37:44 Daniel Chen
Remember hitting the L key for typing that parameter, and all of a sudden, why is it still saying middle? You come up here and you're staring at your code, and it clearly says low income. Why is it still saying middle?

01:38:01 Daniel Chen
Hopefully

01:38:02 Daniel Chen
The rest of your code, and this is why refactoring and pulling out variables is so important, because you shouldn't have a hard-coded low income.

01:38:12 Daniel Chen
Variable in the title, right? There should be when you're refactoring all of your code.

01:38:17 Daniel Chen
Hopefully, all of those variables are getting replaced, and so you could check your work in. I picked the wrong option, and that's why you might end up using dashboards and dropdowns because you're not relying on the user to type in the right spelling or the right case for everything.

01:38:35 Daniel Chen
Again, think about your e-commerce experience if you have to properly type out exactly the way.

01:38:41 Daniel Chen
The user the database is set up. Sometimes it might be lowercase, sometimes it might be uppercase.

01:38:50 Daniel Chen
Some brands are just all lowercase.

01:38:53 Daniel Chen
And if you don't type that correctly

01:38:55 Daniel Chen
What do you expect? You should still expect a result to come back. So that's what's happening in this particular piece of code and why dashboards help with this particular problem of yours.

01:39:09 Daniel Chen
Not relying on the user to manually type the correct string.

01:39:17 Daniel Chen
And in general, if you're asking even yourself to correctly type something

01:39:22 Daniel Chen
And it's going to be an interactive component.

01:39:26 Daniel Chen
Try to find a way where you can preset those values so you're not relying on your own typing and the user typing.

01:39:49 Daniel Chen
敏感。

01:40:33 Daniel Chen
So let's use the LLM for some of the examples and then see what's coming back out of it.

01:40:43 Daniel Chen
So let's set this to low income.

01:40:52 Daniel Chen
Which it's set to low income. I'm going to trust that this is low income.

01:40:59 Daniel Chen
And what I can do is maybe print this just for my own sanity.

01:41:06 Daniel Chen
It is low income. This is the table for low income.

01:41:09 Daniel Chen
And then this is the visualization for low income.

01:41:14 Daniel Chen
And just to make sure my notes match twenty eight, twenty eight, three, four.

01:41:20 Daniel Chen
So.

01:41:23 Daniel Chen
For example, this is analysis or this is code that you have

01:41:29 Daniel Chen
And you need a way to sort of

01:41:33 Daniel Chen
You need a way to interpret some of the results.

01:41:40 Daniel Chen
Okay,

01:41:44 Daniel Chen
I think I'm just going to copy all of this.

01:41:50 Daniel Chen
So here's an example of how having a fairly large prompt to guide the LLM, so it's not like going too crazy.

01:42:01 Daniel Chen
What are you doing? I'm going to adapt a Quarto dashboard for an audience. This is who it's for.

01:42:10 Daniel Chen
Here's the table of results that I have. What's nice about the LLM is you can pretty much just copy paste the raw text table and it.

01:42:20 Daniel Chen
It in general knows that this is a table, and it can figure out that it's a table. So you don't have to worry about if you're trying to paste in a table of results, does it have to be really nicely formatted? As long as it's in some type of plain text format, even this type of table would be okay.

01:42:40 Daniel Chen
Right here

01:42:42 Daniel Chen
I can just paste that in there and say hey, here's the table of results that I have.

01:42:48 Daniel Chen
And I'm going to say here, your mileage will vary. I have no idea what's going to come out of this.

01:42:55 Daniel Chen
We can say this is aged twenty to eighty. It comes from the NHANES dataset. It's not weighted. These are things you should know. You're trying to prompt as much or give as much context to the actual model, and these are things the model doesn't necessarily know. It's important you know these things.

01:43:17 Daniel Chen
That's happening with your data, and you are typing these words into the actual model. I would go one further in saying that you probably don't even need to type all of this most of the time. If you know that you're going to be giving a very long description of something, I actually have on my computer. I have a shortcut that just turns on my microphone and I just start dictating to my computer.

01:43:44 Daniel Chen
Which is

01:43:45 Daniel Chen
A very interesting way to go through coding these days.

01:43:49 Daniel Chen
There's a way on a Mac to turn on speech to text. I will turn on speech to text and give it the entire big giant description of what I want you to do. That's because there are so many things I need to give context to the actual models, such that I have a higher chance of getting the result I want.

01:44:14 Daniel Chen
So it's unweighted. It's just a descriptive table. We're not trying to say one thing causes another. We're not even trying to say they're correlated. We're just saying here are some mean BMI values.

01:44:31 Daniel Chen
And if you want, you can put in if you know what the limitations are. You can say that there's no COVID cycle.

01:44:44 Daniel Chen
You can say the figure, what's happening with the figure. Although what might end up happening, it might generate its own code to run the figure to look at it itself.

01:44:54 Daniel Chen
What you can also do, I don't know if it works for the copilot version here.

01:45:01 Daniel Chen
But what you can also do is, if your code generates a figure, you can copy the figure and paste it into the actual chat. And a lot of these models can take images as input. Not all models can generate new images, but a lot of models do take images as input as well.

01:45:20 Daniel Chen
What I would say is also really good, and it's a good practice for you: write your own version of the description first. You should always know what you're doing before you're telling the AI or the LLM to create something. Here, how would I describe what's happening? This is a descriptive, unweighted classroom summary. Missing BMI, income group, cycle.

01:45:50 Daniel Chen
And out-of-cohort ages are excluded. That's just my description. Tell the AI, hey, what do you?

01:45:59 Daniel Chen
This is what I think is happening here.

01:46:02 Daniel Chen
Can you make it better? It's always much easier to give as much context to the model and say, given this as a starting point, make it better.

01:46:11 Daniel Chen
Roughly the same thing when you're writing your own reports.

01:46:14 Daniel Chen
It's much better if you

01:46:17 Daniel Chen
In bullet point form, get all of the text of what you have, what's in your mind, down on paper, and then ask the model to

01:46:29 Daniel Chen
Improve it or tell me where you want those changes to be.

01:46:34 Daniel Chen
There's a couple of good reasons for that. One of those reasons is the more of your own writing it exists in a particular document.

01:46:44 Daniel Chen
The model will.

01:46:46 Daniel Chen
You can even say, "Hey, please use this as my writing sample."

01:46:50 Daniel Chen
One of the nice things

01:46:52 Daniel Chen
For teachers or instructors, before the AI world, we actually had to write all of this text ourselves. I actually have a huge body of writing that I use as a sample to create other things. It's just recopying my old materials, but it saves me a lot of work finding everything and copying things over. It's still written in my own voice. When you start using these particular AI models more and more on your own

01:47:26 Daniel Chen
It's kind of obvious, and it's one of those things where it's hard to pinpoint exactly why something feels AI written, but it is obvious when you're reading AI written work.

01:47:37 Daniel Chen
As a student, if you're not working with these models on a regular basis, it might just seem more like a "Oh, this is amazing! It's giving me all of this text, and at first glance, it looks like it's all really correct." It's probably because you haven't really used these models that often, and it's probably writing more than you would have ever written for a particular homework assignment or particular answer to a question. But it is really obvious to people who use this on a regular basis that no one writes like this.

01:48:07 Daniel Chen
And so you do want to make sure that you curate a lot of your responses.

01:48:13 Daniel Chen
I would even go one further

01:48:16 Daniel Chen
In sort of like the professional world, or definitely in the open science, open source world. We see this stuff so often that if you just give us unedited AI output, we just don't even read it. We just close it and say, or your responses. Can you tell me what's happening here?

01:48:38 Daniel Chen
Because clearly you didn't read its own output, because otherwise you would have edited it.

01:48:44 Daniel Chen
Again, the way you combat that is to write your own explanation and have it do the edit from your own explanation.

01:48:51 Daniel Chen
And the more of that you have your own sort of writing sample, so it can actually write more like you, or write more like a person.

01:49:05 Daniel Chen
I do this as well in you'll probably see in some of the.

01:49:17 Daniel Chen
In my own open source work outside, I literally will have two sections. This is the AI dump of what it's writing, and then I will summarize it myself. This is what I was trying to do.

01:49:30 Daniel Chen
I only read the part for the human, even for myself, because that's much shorter, and then I typically try to keep the rest of it because if I'm doing more AI work.

01:49:40 Daniel Chen
I will just have the AI read its own stuff to fill its own context. This type of prompting is a lot of typing and a lot of prompting to tell me what's going on. Again, that's what's happening a lot with all of this AI work. The code you're writing, you're probably writing less of the code, but these prompts are getting longer and longer. You're reading a lot more of the AI output, and you're also putting in a lot more of the AI.

01:50:12 Daniel Chen
You're putting a lot more text into the actual LLM.

01:50:16 Daniel Chen
So if we run through that

01:50:19 Daniel Chen
I told it, 'What did I tell it? Write three alternative captions.' And so let's go through these alternative captions. It's unweighted. That's true. Descriptive mean BMI by enhanced cycle for the low income group. That's true. Values are broadly stable early on and higher in later listed cycles. That's kind of true. I would say this is one of those things you have to be very careful of because again, our y-axis is.

01:50:52 Daniel Chen
Let's look at the actual figure.

01:51:04 Daniel Chen
This one.

01:51:11 Daniel Chen
Our y-axis is truncated, and so like yes

01:51:15 Daniel Chen
The values are lower compared to later. This is pretty much like a one BMI change, which is really a big difference? It's probably not. These are going to be statements that yes, the AI is going to go and do this because empirically

01:51:35 Daniel Chen
This number is higher than that number. But you want to be very careful if that's the actual claim that you're having the model spit out. And I would say this is technically correct. But if you're trying to report this as part of what's happening in a socio-economic group, you might get into a lot of trouble by overclaiming something. That's what's happening here. Again, I have no idea what's going to come out of this, but yes, that is an example of something that might show up.

01:52:07 Daniel Chen
So this unweighted descriptive summary shows mean BMI for the low-income group ranging from 28 to 34 across the listed NHANES cycles.

01:52:18 Daniel Chen
It's even giving us the actual empirical means here, and I would say this is a much better way of describing what's happening than just trying to make a claim about the trend. This is just saying, hey, here's the range. Take it as it is. That's probably good too, because you can see here, a one or two BMI change over a couple of years is probably not that big of a change.

01:52:41 Daniel Chen
And again, it's not even saying this is. It started off at 28 and ended at 30. It's just saying between the years you have, here's the minimum and maximum. So you don't even know if it's just fluctuating, which is totally valid. Things can fluctuate.

01:52:57 Daniel Chen
So I would say this is a pretty good improvement to what we wrote.

01:53:04 Daniel Chen
And then unweighted and descriptive mean BMI cycle for the low income group

01:53:09 Daniel Chen
And then twenty one to twenty three has the highest listed mean. I would say that's also totally valid. All the reason why you would report this is maybe if you're just trying to look at what's happening in this particular year, or you're trying to build a case that things are increasing over time.

01:53:33 Daniel Chen
This might be something that you might want to focus the user towards. So there is both of these statements. I would say they are acceptable.

01:53:46 Daniel Chen
They kind of do different things. They're both true. They're not overstating anything. But if you're writing something like this, there's probably a bigger reason why you're focusing on a particular year. I'm just going to report the actual mean. And you can see these little wording changes.

01:54:03 Daniel Chen
If you go back and look at the figure here, they focus your eyes in different ways.

01:54:07 Daniel Chen
And again, that's part of the interpretation that feeds into the larger story of why you're doing all of this.

01:54:16 Daniel Chen
Nothing wrong with starting off with.

01:54:21 Daniel Chen
Here's what. Sorry.

01:54:23 Daniel Chen
Keeps jumping.

01:54:25 Daniel Chen
Nothing wrong with saying here's what I want to report. And is there anything else that I can report? You can see here the other thing that you have to give the model is that you have to actually just give it all of the actual context. So yes, these agents can read your report. The way it's reading it is if it needs to pull out values you've seen in the past, it's going to generate its own code.

01:54:53 Daniel Chen
Run that code, and then see the output of that code. If you already have validated and checked all of the code here, you might as well paste in those tables into the actual AI. Because if I were to ask a very generic question

01:55:12 Daniel Chen
Sometimes I don't really have the opportunity to check the code that it's writing to do that calculation. So again, I've already done this type of filter and this type of group by statement. So might as well just paste this output into the LLM so I don't have it try to regenerate its own code.

01:55:36 Daniel Chen
What it might actually do is I see that you're looking at dashboard QMD. Let me just copy all the code you have written, which is probably something that it will do.

01:55:48 Daniel Chen
Sometimes the behavior you're getting from these models, especially in agent mode, you don't know. It might go and copy paste the code that you have and run it, or it might just say, "Oh, I know what you're trying to do. I'm just going to rewrite my own code." And when you're working in very large AI blocks, you might not catch that, and it might start.

01:56:10 Daniel Chen
It might give you these might be the wrong numbers, or what ends up being the highest might be wrong because of something that it sort of coded on its own.

01:56:20 Daniel Chen
So if you've already checked this code and you're comfortable with the output here, even if it's AI generated, at least you've looked at it.

01:56:28 Daniel Chen
Paste in those tables so you can essentially guide the AI from doing something that you don't expect.

01:57:05 Daniel Chen
In the textbook, we do have a couple of.

01:57:08 Daniel Chen
Let me paste it in here.

01:57:14 Daniel Chen
One of the other things you can do is part of how to start creating good prompts.

01:57:26 Daniel Chen
If there are visual checks that you want the AI to do, because again, you should not trust that it's doing the right thing

01:57:37 Daniel Chen
You really do have to guide it towards ways of saying, 'Hey, don't just tell me it's twenty one to twenty three has the highest mean. Go and confirm it. Those are things that you pretty much have to tell it to say, 'Hey.'

01:57:52 Daniel Chen
Essentially, rewrite your own code to make sure that what you're reporting back to me is actually true. One of the talks that I went to in July, these models and all of these frontier models are moving so fast that there's a chance that even next week, what I'm telling you right now is going to be outdated. One of the things that happened in the talks that I attended in July was they took a very common Dataset problem.

01:58:23 Daniel Chen
And they on purpose flipped a lot of the inter flipped the correlations between variables and said, "What do you see here in this plot?" It was giving the wrong answer because there was so much training data that said horsepower and miles per gallon in a car was negatively correlated. Like a bigger car, a bigger powerful car, would have poorer fuel economy.

01:58:50 Daniel Chen
That's all in the training data. That's all in every single data science example. It's going to just make that claim, even though you gave it a figure and said, 'Look at this particular figure and tell me what you see.'

01:59:04 Daniel Chen
It found out that it's a very common data set, and this is the relationship that it has, and then it just gave the wrong answer. So you really do need to make sure that when you are in this prompting mode.

01:59:19 Daniel Chen
Tell it like, hey! Make sure that you're confirming things in the actual table.

01:59:26 Daniel Chen
If you have a plot, make sure that it's validated against the plot. Think of all of the ways that this thing can go wrong.

01:59:33 Daniel Chen
And say, I want you to make sure and check that this actually exists that way.

01:59:39 Daniel Chen
You could say yes.

01:59:47 Daniel Chen
I know that this is an unweighted data set, so make sure that you actually very explicitly say that this is unweighted. This is important, especially using these countrywide longitudinal surveys, because those always come with a survey weight.

02:00:03 Daniel Chen
So you do have to make sure that it does say unweighted, because for anyone else reading this claim that you're making or the report that you have

02:00:13 Daniel Chen
You don't want them to assume that this is weighted when it's really unweighted, and that again will come with different ramifications on how something is interpreted. Again, you can prompt it towards don't report cause or correlation. Just report the descriptive statistics if that's the part of the project that you're working on.

02:00:36 Daniel Chen
The other thing around here is it comes from NHANES, so you don't really. You should probably end up framing it around the actual words and description from the NHANES data, but even though this is coming from NHANES.

02:00:51 Daniel Chen
This is also a preprocessed version of it. You really can't make claims around the U.S. population, or it's definitely not the Canadian population. You can prompt or put in things that you do or don't want to see.

02:01:06 Daniel Chen
Again

02:01:08 Daniel Chen
Don't say anything significant that usually is.

02:01:13 Daniel Chen
Emphasizing the fact that this is descriptive, don't make any claims. We saw an example of this borderline trying to make a claim somewhere that we want to avoid.

02:01:26 Daniel Chen
You can put that in the actual wording.

02:01:28 Daniel Chen
And then depending on who you're writing it for, you can add additional things like this, which says

02:01:35 Daniel Chen
Please keep the wording simple. You do want to be careful when you simplify wording.

02:01:42 Daniel Chen
I don't.

02:01:43 Daniel Chen
Think we no we don't we're not actually fitting statistical models in this particular class and whenever you are working with statistics and you're looking at the output of statistics you do have to be very careful when you oversimplify the interpretation of statistical models.

02:02:08 Daniel Chen
I say that because.

02:02:10 Daniel Chen
If you've ever taken a stats class before, especially any non-Bayesian stats class, which is a lot of almost all of the stats classes

02:02:18 Daniel Chen
If you take a stats class, they are probably going to be very strict in the way you construct a sentence when reporting a model, and that is for very technical purposes.

02:02:36 Daniel Chen
Reasons because very small changes in words actually will completely change how the statistical model gets interpreted, so sometimes it is really clunky, and I know I have the same problem of why is it so hard to say the sentence when I can just say blank, that's sort of the downside of that's sort of.

02:03:01 Daniel Chen
You're going to be working in a technical field, so at some point you're going to just have to rely on the fact that the people you're working with are at the same technical level.

02:03:10 Daniel Chen
And you have to be very careful with wording.

02:03:13 Daniel Chen
If you're in the descriptive portion, you have to be careful as well. Again, you're not going to say anything causes anything or things are correlated when they're not really correlated. Or if you're going to say correlated, please report a correlation number. But you do have to make sure that.

02:03:31 Daniel Chen
You don't overstate anything, and especially when you work with statistical models and you're reporting on coefficients.

02:03:37 Daniel Chen
Sometimes you just copy and paste the sentence you get in class and put your number there, and that's how you report it. That's okay. So I gave it a checklist.

02:03:51 Daniel Chen
It checked them off, and then again, you're going to go through the process of making sure you read through some of the options or read through the results it's giving you, so it's an unweighted descriptive summary.

02:04:03 Daniel Chen
It moves up and down. So this isn't even saying what the minimum maximum is. It's definitely not claiming the overall pattern of anything, and I think that's okay and that makes sense because again, there's only a two BMI change over all of the years.

02:04:18 Daniel Chen
Unweighted descriptive summary highest in this particular cycle. That's exactly what we got in the last option before, and that's good. And again, that changes where the eye focuses, and then we can give it the lower and upper bound of something, and that again is okay as well. This gives it a little bit more context.

02:04:38 Daniel Chen
And it's not really talking about any particular trend.

02:04:44 Daniel Chen
So let's take a break at forty, and then we'll spend the last thirty minutes.

02:04:54 Daniel Chen
You're actually going through this week's homework assignment, which is going to be this dashboard prototype assignment. Essentially, what you're doing is copying the dashboard starter and then going through and refactoring some of the code there, and going and typing in an example audience. What is the research question you're trying to answer? What is the result?

02:05:25 Daniel Chen
And that's the assignment for this particular week.

02:05:28 Daniel Chen
So come back at 20 past the hour. If you want to leave, you can also leave, but I'll be here to make sure that everyone's code and submission are okay, and if the refactoring is confusing, we can also talk about that.
