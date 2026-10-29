00:00:00 Daniel Chen
All Right. Cool. All right. Sorry. Sorry about that. The computer was not working until just now. All right. Let me just open my notes for today. Okay. So this week is pretty much the beginning of. All the small bits and pieces you need to start working on the actual project. I'm going to run today's class slightly different, hence why there's a bunch of t-shirts. And your size isn't here. We could figure it out. I have a whole stack where I'm sitting. So, today we're going to talk about visualization. We're going to talk about essentially how, and I'll run the class slightly different in the sense that I there'll be a lot of.

00:00:58 Daniel Chen
Audience participation; hence, why there's T-shirts to try to motivate you. We're going to run the class a little bit like how sort of like technical interviews are are being run these days, which is you have an AI agent or harness that you're working with. In this particular example, we're working with Copilot, and the goal is to No one these days. A lot of a lot of these technical interviews, they don't particularly care too much about the code that you're writing. In the sense that everyone these days will trust that you can write the code. It is some of the interviews that people are going through, and the way that they're being conducted now is: you have a problem, you have a coding harness, and then they sort of just watch you and ask you questions around how you interact with the coding harness or the agent.

00:01:53 Daniel Chen
So we're going to sort of run class a little bit like that today, which is paying attention to what are you looking for and follow-up questions, and in the context of visualization. So that's how today's class is going to be roughly run. We'll we'll see how well that works out. General announcements of things next week. So Monday of next week. You have your there's two assignments due. It is you have your individual assignment around visualization, and we'll go through bits and pieces of that in class today. And then we also have your first milestone one for your group project. So a couple there's two things due next Monday. Just to keep that in mind. Essentially, you're going to be planning out your.

00:02:52 Daniel Chen
Milestone project or your group project, and then hopefully by next week when we talk about more exploratory data work, you'll have even more of the bits and pieces that we need to go through an actual project. All right, that's right. Yes, assignment for you yesterday. The visualization is due next week. Milestone one is due next week. And we are good to go.

00:03:33 Daniel Chen
Okay, cool. So we are going to work on assignment five in class today. So if we kind of recap generally how we've how this course is structured. We started a little bit off with just this R in R as a programming language. Then we kind of went into this how you do version control, so you can get your code from whatever coding interface that you're working with to a location that is shareable. We introduced the group project then, where you can actually coordinate and work with another person. Last week we talked about Python as another language. It's.

00:04:17 Daniel Chen
You don't need to worry about coding in Python in this particular class. The main point there is, hey, the tools that we are working with, in this case, VS Code, can handle other programming languages. The other main takeaway is, you've sort of worked with R for a couple of weeks now, and all these other programming languages, especially in the context of doing data work, like we have been in this particular class. With the help of these coding agents, translating or moving to another programming language isn't as scary if you generally if you know the general steps of what you're trying to accomplish. And then if you kind of squint your eyes, a lot of the words or concepts are actually in the same. If it's not the exact same word, then the concept is exactly the same. So that was again a lot of it is.

00:05:14 Daniel Chen
Just being able to read through the actual code. Today we're going to start with visualization. So we are going to make a copy. What is that? What does that say? Going to make a copy of that homework assignment, which is what you've probably been doing for your homework assignments. And I'm going to rename this.

00:05:47 Speaker 2
Also realize I forgot to do this.

00:06:02 Daniel Chen
So we're going to go through bits and pieces of assignment number five today.

00:06:16 Daniel Chen
Copy some. I think the. Yeah, it's okay. We will we'll do this. I have some example code. All right. So we're going to talk up about the NHANES dataset again, and we are also going to open up Copilot off to the side. Cool. I think that's everything. So we're going to again, like all of our class demos, we're going to be working with the NHANES dataset. And if we go through generally what I just pasted, we have tidyverse as something that we're loading up. We're reading a CSV. Here's the location of the CSV. It's this NHANES equity, the actual CSV file. One of the things in this week's textbook is we also talk about, and in the past we've talked about loading this RDS object.

00:07:11 Daniel Chen
So instead of .csv, it says .rds. All that's doing is RDS objects are things that are saved directly out of R. So you can't necessarily double-click it and open it up in Google Sheets or Microsoft Excel or a normal spreadsheet program. RDS objects are essentially here's the memory footprint out of the computer saved to an object. So when you go and load it back into R, it's a little bit faster. Typically, the file size is a little smaller as well, so there are benefits of using other formats that are not plain text. Again, it depends on the language that you're working with. If you've worked with other statistical pieces of stats software like SAS or Stata, they all have their own data formats that they save out that you.

00:08:05 Daniel Chen
Probably won't be able to just open up into Excel, but they're there for like other like similar reasons, where it's optimized for the actual tool that you're working with. Sometimes they're just regular files that they kind of mangle, so you're stuck in these piece of software that they're working with. But typically, a lot of these open source tools they'll end up sort of allowing you to read other data files as well. So. R is able to read SAS files. It is also able to read data files. You're not limited to only working with SAS files in SAS and stuff like that. Okay, so we have our data set. I am going to. There we go. So again, visual cues are really important, especially you know just understanding the tool that you're working with.

00:08:57 Daniel Chen
So right now I pasted this. I see that there is a code snippet, which is good. Typically, when you, last couple weeks, when you're working with these QMD files, you'll sort of notice that like there's usually like a button or a way to run particular cells, which is what I was looking for. And then I realized that's not showing up. So there are a lot of checks along the way just to make sure you're in the right spot. So. Why do I not see any buttons here? And if I look at the actual file, it is being treated like a normal Markdown file, not a Quarto Markdown file or QMD file. So that is that is my bad. So once it's a proper Quarto file, like again, it'll syntax highlight a little bit better. I still don't know why. Yeah, and then eventually you'll get like the little run cell button, just to make sure that you can run things properly.

00:09:59 Speaker 2
I think that's right.

00:10:10 Daniel Chen
Cool. So we have our NHANES dataset. The first thing that I want to do is I'll talk to you a bit about the plotting library that we'll be working with. Just show you some of the very very basics of it. And then we are going to ask questions from our data set and and talk through the process of like what are you actually trying to explore or look at or trying to tell in a story from your actual data set. So here's the code that creates a plot.

00:10:58 Daniel Chen
And we will talk about it. So the first thing is, let's just read the code from top to bottom. There is this thing called ggplot. That's a new function that we haven't really talked about in great detail, if if at all, in this particular course. Ggplot is going to be the library that we'll be using to do the actual figures. The ggplot stands for Grammar of Graphics, and we'll talk about what that really means. As we go, the first function becomes the NHANES data frame. So really similar to all of the data cleaning code, where you're using the vertical bar and greater than to like pipe to the next object. The first object in a lot of the R tidyverse ecosystem is data frame is the first object. It makes it so you can pipe objects from cleaning straight into plotting a little bit easier.

00:11:56 Daniel Chen
So that makes sense. We're going to plot some data, so we need an actual data frame to plot with. The next part is where a lot of the code wording starts to come into play. We need to once we create a plot, we need a way to say what do you want to actually plot, right? Like, hey, you're going to make a figure, whether it's a bar graph, a histogram, a box plot, a violin plot. Whatever figure you want, you need a way to specify. Hey, this the column that I want you to plot with. Really similar to tidyverse or the data cleaning. If you want to filter on a parameter, you have to like point to a dataset or point to a column and say this the column I want to filter by. Or if you're filter parameters by. Or if you're trying to select, like only pull out or use certain columns, you have to be able to point to certain columns.

00:12:55 Daniel Chen
Same thing in plotting. We need to point to variables. So this is the notation or the syntax for pointing to variables in data frame or or data set. In this particular case, AES stands for aesthetic. That's what that's the shorthand for. As long as you see AES, you'll know that it is going to be using that column in that particular data frame. So here it's a little bit self-explanatory. We have x equals age, y equals weight. So here we're trying to point. We're going to create some figure that is trying to plot age on the x-axis, weight on the y-axis. And again, you can turn, you can move the variables around if you want weight on the x-axis and age and age on the y-axis. So that part should be.

00:13:45 Daniel Chen
If you didn't know anything about code, and I work to say this to you, even if you're in Excel, you still have to be able to like click and drag, like which variable you want for the x and y axis to make a figure. The next point in ggplot, there is a collection of functions that all begin with geom underscore, and I'll open and like later I'll show you the actual ggplot documentation. I really like the ggplot documentation because it's very visual. Once you know what type of figure you're looking for, you can. There's a lot of examples that you can work with. So there's a lot. There's a whole class of functions that begin with geom underscore. This part of the grammar of grammar of graphics, the gg part of ggplot. And this going to say, hey, you're going to make a figure of some kind, a scatter plot, or a bar graph, or what, or a line graph, or a histogram, et cetera, et cetera.

00:14:42 Daniel Chen
This part, the part that says geom underscore, is how you specify the figure that you're working with. It's not called geom underscore scatter plot. It's called geom underscore point because scatter plots are a bunch of points. You're essentially saying, what do you want drawn on the screen? You're drawing scatter plots, or you're drawing points on the screen. So geom point is going to say, hey, we're going to draw a scatter plot. So if I were to, Run this code in small pieces. So right now, if I were to just say ggplot on its own, and I think I have it set up. Uh oh. Don't know. I guess I don't have it set up that way. Why do I not have it set up.

00:15:36 Speaker 2
That way? One. One moment.

00:16:05 Daniel Chen
We're doing it this way because something's not working on my computer.

00:16:27 Speaker 2
Where are you? Why is this not working now?

00:17:12 Speaker 2
Oh man! This worked.

00:17:20 Daniel Chen
Has this been working for other people? I know I've like said I fixed it for a bunch of things. Where like if you run plots, it should be opening up in inside this window. Yeah. Okay. Why is it? What the heck?

00:17:46 Daniel Chen
Okay, hold on. I we can do this. I can fix this. All.

00:17:51 Speaker 2
Right, we're going to do it this way. Copy.

00:18:13 Daniel Chen
Copy this. We are going to make a new folder.

00:18:20 Speaker 2
New file and do this.

00:18:46 Daniel Chen
All right, class needs to go on. So, that's that's not true. Okay, cool. Okay, so if we were to just run ggplot, we end up with a blank square. So ggplot is a layering system. So all this saying, hey, you just have a blank canvas to put in your actual figures. We can give it. Here's the data set that we want to run. That this going to move very soon. We can give it a data set.

00:19:38 Daniel Chen
And you can still see it doesn't know. It's like you just gave me a dataset to plot. I haven't been given any more or new information to work with. We can in the next part of the function run the actual.

00:19:58 Speaker 2
Annoying. One second. Here, no.

00:20:18 Daniel Chen
Okay , So the next part is giving it the aesthetic mapping x and y, where we can say, " Hey, I want you to plot age on the x - axis, weight on the y - axis." And you can still see, you can see, it is now the axes and all those components are being added to the actual figure. But there's no actual dots yet. Why? Because we haven't told it. What you want to draw on that particular screen, so there is a adding. There's a literal plus because you're adding a different layer or an additional layer to ggplot. And like I said, there's a whole class of functions called geom underscore. And usually, if the tab complete is working, you'll see the all of the other.

00:21:02 Daniel Chen
Geometries that you can actual plot. So there are, you know, you can plot like error bars. There's a histogram right here. There's a lot of stuff that I haven't seen in a long time. Like geom smooth, we'll be able to draw like a line that's like a smoothed out part of the line. Geom sf is if you are trying to plot things on a map. ggplot can also pop plot maps and things like that. There's box plots, which is your more traditional type of figure, but in ggplot, the scatter plot is done by adding geom point. And if we run the code there, you'll see that now for every single thing on the x-axis, for age and weight, there's like a dot that represents that particular variable. So that's.

00:21:57 Daniel Chen
Useful. We're kind of like seeing like here is an actual figure. There's a couple of things that are, I would say, that are aren't very good about this figure because all of these things are sort of grouped together. We we lose complete. We lose all of the context around how many people are in a particular area, right? So this is an example of something being over plotted, which is there's just Way too many things happening on the screen. Where how do I know that there's like maybe there's a thousand people in this area, but only like 15 in this area? There's just there's so many points that are plotted on top of one another. We can't really tell like what's going on, right? So the whole point of scatter plots is yes, you you can try to use scatter plots to get a general sense of the overall pattern or relationship between these two variables. So you can see like.

00:22:51 Daniel Chen
It looks if we want to take a very very top level view of it, your weight in your earlier years tend to increase, and then it kind of just plateaus, and maybe you can say a fall it starts to drop a little bit towards the later years, and maybe that makes sense biologically, and then you'll have a couple of outliers in your data. So. Scatter plots are really good to just get a overall view of what's happening in your particular data set. Right now, we have something called overplotting, so that's something that we want to get work with. The easiest way to get through overplotting, or at least your first attempt at overplotting, is to provide this alpha parameter in your points or in the dots that are actually being drawn.

00:23:46 Daniel Chen
Alpha stands for alpha transparency. So you're essentially saying, "Hey, I want the points to be slightly transparent." So, you know, in theory, if we didn't have as many points as we do right now, in theory, we could say, "Hey, the darker regions are going to have more people because the points are slightly transparent, and if you have overlapping transparencies, it'll be darker in a particular area." So that's your sort of first line of defense. You can kind of see like that helped a little bit in the sense that we know that like hey these are people who or these are weights that are a little bit higher. I'm assuming this this is in pounds. These are values that are a little bit higher. So they might be they're not necessarily like outliers in a in the technical definition of an outlier, but they're a little bit more different from the rest of a population. And you can see that by those points being slightly.

00:24:45 Daniel Chen
Transparent, and over here we still have this overplotting problem. There are other ways you can deal with that as well.

00:25:00 Speaker 2
Do one more thing.

00:25:30 Daniel Chen
We'll Talk about this this part in a oh it's in it's in kilograms okay I guess that make that makes sense two hundred kilos is is a is a very big outlier okay one of the other things that as we were creating this particular plot so let me go and rerun this code again let's clear this down here and if I were to rerun this particular plot.

00:25:58 Daniel Chen
You can see that what ended up happening is it's still trying to draw those points, but the there was sort of a message that popped up from that R gave us, and it said it removed 1,690 rows because it's containing missing values of some kind, right? So again, this is one of those examples where yes, the code worked. That's fine. Even though the text is red, it doesn't mean that it errored. Like you still got a new figure at the end, but there is something like that you want to go and deal with in this particular case. So up until now, we haven't really worked with functions that sort of threw this type of message when it encountered missing values. When we were doing group by summarize, what ended up happening was when it encountered a missing value.

00:26:57 Daniel Chen
It was very obvious because the number that got shown or summarized onto the page said NA, and then we had to go and put in NA dot RM equals true or like don't count the missing values. That was a very explicit and deliberate way of saying, "Hey, I know that there are missing values. I'm just this is how I want you to handle it." And then in previous weeks, we also had some code where we that we wrote to sort of. Get a count of the missing values, but if you end up saying like, "Hey, these are two variables I'm interested in looking at," and the coding agent gives you this code, this—if you're not paying attention to the actual response from R, like outside of the figure—you may miss this portion right here, which is saying like, "Hey, yes, there is a figure, but it also dropped sixteen hundred rows of your data," and so this ends up being.

00:27:55 Daniel Chen
A question for you: When you are working through and exploring the data set, your next question should be something along the lines of, "Hey, why why is there missing data there?" Or not necessarily why, but trying to get a better sense of where the missingness is happening in your data set, or trying to get a count of the missingness in your data set. This 1690. Is essentially saying that if any of the values for age or weight—not age and weight—like if any of those values are missing, it could be one of them or both of them for whatever reason. It's not going to be able to plot it because it doesn't know how to draw one of the axes, right? So it kind of makes sense that the plotting library is not going to draw a plot. Otherwise, it's just going to have a bunch of dots on the bottom, and that's deceiving as well because if it's a bunch of dots on the bottom.

00:28:46 Daniel Chen
That means that there's a bunch of zeros in one of the other dimensions, and a zero again does not mean the same thing as an A. So, here's an example of okay, you made a plot. That's totally fine. There's a couple of things that you can go from here. You can sort of acknowledge the fact that there is missing and come back to it later, or you can start thinking about okay, wait, I didn't expect missing in this data set. If this was collected. If this was your own data or your own research project's data, you probably will end up in a scenario where you're collecting that data straight from like the medical record or through an interview. In which case, you probably wouldn't have missing. So that would be that's an example of something that might be alarming when you are working with your own data set.

00:29:47 Daniel Chen
Okay. The other thing that we can do is maybe we want to explore different parts of our our data set here. So in this particular case, we're looking at age and weight. So age is a continuous variable. So it yes, typically they're in whole number increments, but There is like a numeric range that age is going to fall under in this particular dataset. It is not like a category where you can say like cancer stages, but like stage zero, one, two, three, four. It's not like those. It's a number, but it's not like that type of number, like a categorical number. And then we have weight, which is, in this particular case, it's measured in kilograms. There's a decimal component to it. It is also continuous.

00:30:40 Daniel Chen
And so here is an example of picking the correct figure for the variables that you're working with. So in this particular case, if you're working with two continuous variables, scatter plots are like the first way to start working with them. Maybe you might end up in a scenario where, given this, you might end up grouping age into groups and then doing counts per an age group. Maybe that is a scenario that you might. Want to look into one of the other things that we can look into is let's say we want to only look at age from a particular section of our data or a particular range of our data. So if we look at this code here, what we're doing is we're taking our dataset, we're running filter, which means filter is going to.

00:31:39 Daniel Chen
Reduce the number of rows by doing some type of filtering or selecting a subset of our data. We're looking at the age column. We want it to be greater or equal to 80, and then we're going to count how many ages there are. So, we run that code. We can see that from the eight from our dataset, all the ages. Above 80, only go up to 85. So this particular dataset stops at 85. So that kind of makes sense. If we're looking at the figure right now, this does look like it's around 80 because we would expect 70 to be around here, around here. So we have this range. The figure does match what we see in this particular dataset. And here's the problem that we see with overfitting, where you can see like.

00:32:31 Daniel Chen
This column right here, which is supposed to represent age of eighty, there is two thousand points right along that column. Right, so we have an overplotting problem. Maybe we need another way to start summarizing this particular data set, and so maybe this isn't the best way to start visualizing this particular data set or trying to figure out what is happening in our data.

00:33:04 Daniel Chen
Okay, let's go back to our figure right here and look at the rest of the code. One of the other things that we're going to talk about this week or in this particular class is it's really important that yes, the LLM might end up giving you the scatter plot because you're trying to say, hey, I want you to visualize age and weight, and it might give you that particular code, and I'll run it in. The actual agent in a little bit, but what's really important for you that you need to do is you probably or you should have a reason why you're looking at this particular plot to begin with, and maybe this is a plot that you want to keep or put into some type of analysis, or when you're trying to tell a story, this figure is part of the way towards that story. So you're going to have to put in.

00:34:02 Daniel Chen
Different labels for this particular plot. So right now in ggplot, to add labels, you are adding another layer on top of your figure. It's called labs for labels. And then there's a couple labels you can add. There's a title, a subtitle, x and y. We can leave. I'll run theme minimal, and you'll see what it does right away. So if we add this code in.

00:34:37 Daniel Chen
It's still going to give us the removed portions, but you'll see that it's giving us the title. My computer is like super zoomed in, so it's like running off the screen. It's giving us the title. There is a subtitle, and then our x and y axes are labeled in in a little bit more detail. Certain variables like weight, it's probably really important to put in the actual unit. Age. You know, you can probably get away with not having gears in there, but as far as this class goes, depending on your school of thought, you we would say yes, put in the actual unit in there. If you're really constrained for space in some capacity, sometimes you will write the units or the labels like in the actual subtitle or in the title. So you can get away with certain things as long as it's.

00:35:35 Daniel Chen
Documented somewhere in the figure. So one of the other things that we want to work with, especially in this particular class, is when you are writing up and creating a figure, you almost want it such that someone can look at the figure, and the figure itself should be self-documenting. Like yes, you are going to write a figure caption that describes it in more words. The figures probably exist in a report where you're talking about what is happening in the figure, what what you're what they're supposed to see in the figure. That's all part of writing the actual report and what you'll be working on this week and for your group analysis. But if somebody is opening and looking at an actual research paper and you think about how you interact with things that you're reading, if you see a figure, you're probably just looking at the figure and.

00:36:28 Daniel Chen
You only really start looking at the text around the figure if the figure itself isn't enough, right? So, think about how you interact or react to figures that aren't labeled really well. You probably get really frustrated. There's a high chance that you just go to the next figure and you just don't even bother. So, it's really important that you actually start documenting or labeling your figures in a lot of detail, and this is. One of the things where yes, the AI can help you with generating the code for the figure, but there was I was trying to pull up the talk earlier before class started, but there was a talk from the Scientific Python conference out in July where yes, you can actually feed images to a lot of these AI tools. There's nothing that stops you from copying this figure because it's aggregate, pasting it into ChatGPT or using.

00:37:26 Daniel Chen
Copilot to say, hey, what do you see here? A lot of these models and agents can actually take in images as input. The problem with that, and this is one of the things that they talked about in that particular talk, NHANES is a very popular data set. There's like millions or thousands of papers that are written about this particular data set. We're even using it in class. So there's examples of the NHANES data and, Findings all over the internet. So in this particular data set, it might make sense that if the AI is "quote unquote" reading or looking at your image, there's a pretty good chance that it realizes that it's the NHANES dataset, and it's not really looking at your image. It is really just coming up with some finding from all of the other training data that that the model ends up working with. The talk that I'm.

00:38:25 Daniel Chen
Trying to find that I was finding, what they ended up doing was they took a really popular dataset, which was, I think it was the cars dataset, which essentially said, as the horsepower of the car increases, the miles per gallon or the fuel efficiency of the car goes down. Like that makes sense. Bigger, beefier engine car doesn't cars less fuel efficient, even though it it can go faster. What they ended up doing was they very purposely. Flipped one of the signs of the dataset, so the raw data they changed the sign. So the relationship in the figure actually said, as the number of horsepower increases, the fuel efficiency also increased. Right? We know that's not true, but they, for example, made that change to the data, created that figure in the data, and then told the LLM to say, "What do you see?" And the LLM actually just.

00:39:21 Daniel Chen
Reported the original finding because again these are things that it it expected to see. It wasn't actually reading the actual dataset. So it was what the model was doing was oh I know about the cars dataset. Everyone uses the car dataset. It makes sense to say miles per gallon and horsepower are inversely correlated to one another. So that's the finding that it found and that's the finding it very confidently reported. Even though you gave it the image and it. Said that like yo yes I totally see the image that you gave me, right? So, this is especially one of those places where you can have the LLM write the code. You can have the LLM maybe help you guide what you're seeing, but at the end of the day, you are looking or created this plot for a particular reason, and you need to go and document that yourself. That is part of the story that you're trying to tell.

00:40:17 Daniel Chen
So again, those. This is one of the more critical parts where you really do have to stop, slow down, and then you have to provide your own interpretation for what you are seeing. So in the title, typically in either the title or subtitle, you need to be able to talk about what are the two variables that you are working with. The convention is to say y by x. I guess like for the most part. It doesn't really matter too too much, but at least this is coming from the stats department. The way that variables are reported is y by x, which is if you've taken any type of sort of research related course before, the wording is going to be the dependent versus independent variables. Yes, so y by x is the reporting.

00:41:15 Daniel Chen
Is generally how that convention is reported. So somewhere talk about which variables you're using. You should also mention where this data set is coming from. Right now it's in the title, but a lot of times you might also see this as like a footnote or somewhere in the actual figure. It's always really important to know where this data set is. You can also shorthand it, like call it NHANES weight by age, and then the.

00:41:45 Daniel Chen
Sub dataset can be a footnote or in a subtitle somewhere. So you contextualize. Contextualization of your dataset is really important. The other thing that you'll see, especially in health-related topics, you do want to actually be really explicit in what you're actually measuring. These are points. Sometimes points might be. Colored by a certain variable, it might be sized by a certain variable. There could be a bunch of other things associated with a point, so it's also really important that you're really explicit to say what are your variables and then what is each thing supposed to go and represent. Like I said earlier, it's also really important that you talk about the actual variables involved and the actual units involved in the variables that you're working with.

00:42:52 Daniel Chen
Okay . So one of the other questions that we can work with here is, in a lot of health data sets, you could be you could have different opinions about how BMI exists or works as a variable. But what are some ways? And I'll sort of like have you think about before we go on a break. What are some ways that we can incorporate BMI into another variable, into the weight column? How would you go about and do that? The other thing that I want you to think about is here's the actual dataset. What other thing? What other variable might be of interest, given these two variables that you see right now? So I can give you the glimpse.

00:43:51 Daniel Chen
So let's take a five-minute break. Think about how would you go and incorporate BMI, which is you know there's an actual variable right there. But how would you go and calculate BMI if you have to go and calculate it? And what other variable would you think is useful to also overlay, and how would you overlay it in this particular plot? All right. So come back in 53 past the hour, and we'll get started on that particular question.

00:44:44 Speaker 3
Right.

00:45:15 Speaker 3
Talk to it. Right.

00:46:13 Speaker 3
Just like take that and put that into my laptop.

00:46:44 Speaker 3
Yeah. Exactly.

00:47:14 Speaker 3
Oh. Oh.

00:47:53 Daniel Chen
That's why I was like, why mine is not working? Because I think somebody else is using it.

00:47:57 Speaker 3
It.

00:48:15 Speaker 3
Yes. Sorry. So how do you feel about your principles?

00:49:14 Daniel Chen
Yeah. Okay. All right. So, your question was how would we go and incorporate BMI into this particular figure, and what other variable might you want to use for, and how would you go about visualizing another variable in here? So, this is where all these t-shirts come into play. Whoever, so I have a couple of shirts. They're from the Posit conference. Technically, they're from last year, but they're they're all new. They look like this. It looks like this in the front. In the back, it has like all of the R packages that you're working with. So that's kind of the fun thing about it. And I have them from extra small to large in front of me, but there are XL sizes. So, who wants to be the first person that we have a conversation with on this particular?

00:50:13 Daniel Chen
Yes. Your name, Lucas. Lucas, hi, Lucas. Okay. So, how would you go in and incorporate BMI into this particular figure?

00:50:23 Speaker 4
BMI should be just like a function of weight, so I feel like you could just set your y-axis to BMI.

00:50:31 Daniel Chen
Yes. Yep. So, in this particular case, BMI. So, if I was the interviewer. My question to you would be, yes, you could do this, which I assume that's what you're trying to say. Why does that work? Like, why are you allowed to do that.

00:50:52 Speaker 4
Because BMI is also continuous data, and I guess yeah, we would still expect to see kind of like scatter data, and as well, like BMI would be a function of not only weight, but then also some other metrics, which are also all continuous.

00:51:12 Daniel Chen
Yes. So the next question, assuming you know about health dataset, is there any benefit for using BMI overweight.

00:51:22 Speaker 4
I would say yes, but it would be most advantageous to have that figure alongside weight because then you can get a kind of grasp of more like BMI is more like an abstract of maybe. I guess you could debate. It's a more abstracted feature rather than just weight.

00:51:46 Daniel Chen
Alone. Yeah. Follow question, and you can say I don't know if you don't know the answer. Is do you know how BMI is calculated.

00:51:55 Speaker 4
No.

00:51:57 Daniel Chen
No. Okay. Yeah. Yeah. I think that's why like your wording is weirdly vague. BMI is a combination of weight and height. So BMI is a, It's not the perfect variable, but it is a useful variable because it tries to incorporate your height based off of your weight. So you could be, you know, seven feet tall, and it might make sense that you're over two hundred pounds. Says kilos. I have no idea what a hundred something kilos. It might make sense that you're over a hundred kilos if you're like seven feet tall. But if you're, you know.

00:52:35 Daniel Chen
One and a half meters, and you're 100 kilos is probably something different, right? So, BMI is a useful proxy because it tries to incorporate weight and height. It totally fails for athletes because athletes are, you know, these are proxies; they have problems. But that's one of the reasons why you see BMI used a lot in general population, because it tries to standardize weight and height together. There was a hand. Yeah.

00:53:07 Daniel Chen
The main question in terms of are you asking like how to use BMI or like why? The question I asked Lucas was well the first question was how would you switch switch to BMI, and then the second question was what might be reasons you would use BMI overweight or why would you use BMI overweight, right? And if this was an interview. Process. We're trying to think about your thinking. It would be well. BMI is a good. It's a proxy, so it's important that you're talking about proxies. It's a good proxy because it is trying to standardize based off of people's height. Okay, so let's run this, and we'll get the figure for BMI. The next problem is okay. This is by BMI.

00:54:00 Daniel Chen
What do you see as a problem with this figure right now? You know, and we're just gonna have a conversation with Lucas for for a little bit.

00:54:11 Daniel Chen
Yes. So our title and axes are kind of messed up. So we should say this is now by BMI, and we can call this BMI. And I'll I'll be a little quick on this. All right. Cool. So yes, we changed the variable. That changed. You can also see that the, I don't know. Like, you could make the argument that the shape is still following the same, like, very, very slightly increasing and then kind of dipping. But it also kind of is less dramatic compared to the plot before, right? Like, if you looked at the plot before, it kind of, like, it's looking at weight as an absolute number because it's incorporating height. It kind of things like kind of flattened a little bit, which.

00:54:58 Daniel Chen
I don't know if that's good or bad, but the figure shape itself has actually changed. So BMI isn't just a—it's not just shifting the the units. It's like actually accounting for something else, and that's one of the other things that's really important when you are visualizing or doing any type of data analysis. Is anytime you're trying to compare between something, you need to find a way to like try to standardize as many of the variables as you can.

00:55:29 Daniel Chen
Again, sometimes that's useful. Sometimes it's not useful. There's always going to be any type of transformation that you end up doing is going to have some pros and cons associated with it. So next question is: Are there any other variables in here that might? There's no right answer to this, but is there another variable in here that might be useful to look at at the same time.

00:55:53 Speaker 4
By looking at, Data types. I see that PIR is also continuous. Uh huh. And I mean, yeah, we're just doing like scatter plots and stuff. We can obviously do weight as well. Oh, waist. Sorry. Um, but and then you weight and MEC. But other than those, yeah, I feel like those are the only continuous data that we can kind of still just do scatter plots for.

00:56:22 Daniel Chen
What about categorical variables? This segues into the next thing when we're talking about visualizations. But what would you do with them?

00:56:34 Speaker 4
Consider a different type of plot,

00:56:36 Daniel Chen
Such as a box plot. Okay, yeah, we can totally do a a different type of plot for categorical variables. This is me now asking for your imagination. Like, if you didn't have to worry about code, if I was really gun ho to make sure that I was looking at. In this case, gender in this particular plot. How would how would you try to incorporate gender into this particular plot or or multiple plots? Color your points. Yes. So you would color your points by gender. So that thought process, that kind of conversation that we're having, that that's kind that's essentially what you will be typing to the agents, right? So like I I will do this in a little bit, but if for.

00:57:24 Daniel Chen
For example, your research study was around like, are there any physiological differences between gender? Then a lot of your figures or a lot of your analysis should probably incorporate the gender variable in one way, right? And so, like, yes, a really easy way is the in this particular case is to say, hey. Let's color our plots by gender. That might work in two things. That might you might actually see separation between plots. So think about what you might want to see, which is also a really good way to make sure that, as you are working with an AI tool, trying to predict what you might see, is a really helpful way to make sure that when the results come back, they might come back in a way that makes sense to you, or it might come back in a way where you're like, that's weird, or.

00:58:14 Daniel Chen
This is still not helpful, right? So there's always different ways that the figure might come back, but you want to get into a position where you can kind of anticipate what you might want to see. Sometimes that also means, and this will bleed into next week as well. Sometimes you might already know because you're already doing a lot of the data summaries, so you might already know that like men might weigh more than women or something like that. So think about what you might see in your dataset or what you're Assumption with your data is, and maybe that's something that ends up showing up when you're actually working with your data. So, and I say that because you don't actually, again, this whole course is premised around like you don't actually need to know how the code works. Like you have to think through that problem, right? Like you saying that, hey, go and color it by gender. The way the code actually works is literally in AES. You say color equals gender.

00:59:13 Daniel Chen
And the LLM will give that to you, but I will just go through that right now. So here's colored by gender, the alpha channel where the the transparency is sort of making the gender a little bit like faded as there. But we can eventually we can work with that. When it's about these like visual fixes around things like this this when I like full on just have the LLM like make the points darker, get rid of the transparency, move the, Legend to the bottom or to the top. Put a line break somewhere. A lot of those visual things, I would say, or you can get rid of these grid lines. The LLM is really good for that. Over time, you'll notice that you'll learn that it's all under like this theme parameter of, of modifying it. But I would hold off on those like fine tuning changes in a little bit. So here's points by gender. That's useful but not useful.

01:00:10 Daniel Chen
You can see one of the things that stick out is okay, like this, the the heaviest outlier somewhere in their forties is is male. I was like, okay, that doesn't really say much. For some weird reason, there seems to be more red dots up here, and then everything is really kind of just mushed together. It's hard to say what's going on here. Again, the problem with trying to make any conclusion here is there's so much overplotting that You have no idea how many points are underneath another point, right? So even though it might, you might say like, "Hey, there's more red here for some reason." Like you don't know how many points are behind my cursor. The other thing to keep in mind, or notice that the number of missing also sort of changed. So this this needs to be, I think before it was, what was the number before? It was a lot more, right? Or yeah, a lot less. Sorry.

01:01:09 Daniel Chen
Before it was one thousand six hundred ninety. Now all of a sudden we have like nine thousand rows that are missing. Why? Because we added another variable. So it's essentially saying like, hey, we also can't plot any points that have missing values of gender. Cool. What size T - shirt are you? You are a medium. All right.

01:01:30 Speaker 2
Cool. Okay.

01:01:45 Daniel Chen
Okay . One other thing that we can also do in this particular plot. Hold on. In here. Who wants to go next? I'll just ask you through this problem. Anyone? Anyone? Yes, no. Was that terrible, Lucas? I don't know. It was great. Yeah. Yes, your name, Vincey. Yes.

01:02:19 Speaker 5
Okay.

01:02:38 Daniel Chen
Yes. So yeah, correct. With any type of continuous variable, it doesn't have to be BMI. It could be weight as well. You can always bin, essentially. When you say categorize, I'm using the words for you. Bin your continuous variable. So you could have something that's like low, medium, high. I'm assuming that's roughly what you're getting at. Yes, and that's something that we kind of saw before, right? So there's this income group. Where we said where you see this variable called low income, medium, or just norm, medium income and high income, that probably came from a variable that asked for household income as a number, and then or you're you're either entering it as the category or sometimes it is like please estimate your your actual income and then they bin it together into different places. Yes, you can totally do that. My question to you and.

01:03:35 Daniel Chen
Again, there's no right or wrong answer. I'm going to totally walk you through this, but the whole reason about this is you are. I'm trying to get you to not think about the code at all, and think about the actual data and the problem that you have. If I wanted to, for example, we can totally do what you did.

01:04:05 Daniel Chen
I want to stick on scatter plot for one more thing. That's why. Okay, if I, for example, wanted to also look at another categorical variable, let's say it's income group. How would you? What is your first guess on how would you do that? Assuming that you want to keep gender. Assuming you want to keep gender, so you can't use color anymore. How would you? Think about using income group.

01:04:55 Daniel Chen
Yeah. Yeah. Yeah. So, you were talking about like, hey, if we really had another categorical variable, wouldn't it be nice to split? By the category, the answer to that is yes. There's actually a built-in way to do that. I'm glad that you thought about that. Okay, so the way we can do that is there's this variable called facet, or and I'll sort of give away this portion right here. There's two there's two versions of facet. There's a facet grid, so you can think about a grid as two-dimensional, so you can add two categorical variables, and there's also facet wrap, which allows you to add one categorical variable.

01:05:32 Daniel Chen
And oh, this this is where like me coding on the top of my head sometimes doesn't doesn't work out. Is that gonna work? No, because it's because.

01:05:48 Speaker 2
It's this. Or hold on, is.

01:05:56 Daniel Chen
It this.

01:05:56 Speaker 2
If this doesn't work, I think I'm gonna end up.

01:06:02 Daniel Chen
Okay, there you go. Okay, so that's great. If you have more categories, you could say, "Hey, break up this plot by the categorical variable." So now my question is, how would you describe what is happening in these plots? Yes, there's still a lot of overplotting. We can talk about. Different ways of working through that, other than overplotting. How would you say the if we're looking at high income and low income? If we're not trying to make a conclusion of the data, if we're just looking at the scatter plots, what what is the same between these two scatter plots, or what is the what is different between what is being plotted? If that makes sense.

01:07:20 Daniel Chen
Yeah , Maybe there's a bunch of. I mean, again, with the caveat that everything's overplotted, so conclusions are hard. There might be you might have a sense of like maybe there's more female in one group versus the other. Outside of, Looking at this particular figure because it's over plotted. If I wanted to sort of go through and test that hypothesis of like maybe there's more female in this particular group, how would you like show that maybe there are more women or more female in the low income group compared to the other groups?

01:08:05 Daniel Chen
How would you show that? Either as a table or as another figure, like, or as a number. How would you go in, like, show or try to show, like, hey, maybe there's overplotting. How would you go in, like, either visually or numerically, show that the that might hold true.

01:08:39 Daniel Chen
Yes, frequency distribution. But you remove BMI. That's okay. I would say if the question now is, are there just fewer, like, female in the low income group? I think that's okay because now you're doing like a sub analysis of or a summary statistic. What would what would you try to summarize in that sense?

01:09:17 Daniel Chen
Yeah, yeah. So exactly. So given here, if you were to look at if that was a question, they're like, hey, there might be more red points here. How ah how would I prove to myself that that is actually true? So you can actually make that claim in this particular figure, right? So if we're going back to the actual figure, I don't know if this answer is true or not, but let's say. You are trying to say like, oh, what's really interesting? Not about the NA. We can figure out how to drop the NA part later. But if if this spot of if this particular part of the figure looks more red for whatever reason, yes, you will end up doing some type of small sub analysis to prove to yourself that what you are seeing is true. And if it does end up saying like, hey, there are there tend to be more female in this particular category.

01:10:09 Daniel Chen
Then you would you might end up putting that into this particular figure either as a subtitle or something or maybe that's part of your study about gender breakdowns in these health metrics, right? Okay. What size shirt are you? I do have small. Yes. Okay. Cool. So a couple of things. Around there, I am. Let's go and not do this. Start a new one. All right. Am I in a file? Okay. I'm going to call this. Just give me one second. I need to pretend that this is Copilot.

01:11:18 Speaker 2
Where's my save window?

01:11:33 Daniel Chen
Okay, we're going to call this today. Qd. That's a terrible name.

01:11:44 Speaker 2
Why are you not letting me edit?

01:11:51 Speaker 2
There we go. Today.

01:12:00 Daniel Chen
Five. That's okay. Cool. Great. That is all set. Let's pretend that says Copilot.

01:12:24 Speaker 2
What is that?

01:12:29 Daniel Chen
Oh, that's new. Okay, that's fun. All right, I'm going to zoom out a little bit, and I'm going to say, " Hey, so this is Claude code. It looks slightly different from Copilot, but it pretty much is. You'll see roughly the same things. Right now, it's telling us here's the actual file that we have open. So we're looking at the today file." And what was the last question that we had around giving this count? So let's go and ask it because that was the actual follow-up question. So we can say something like, "Can we get a table of counts, female of gender? Sorry, it's gender by income group, and put it in line fifty-six."

01:13:23 Daniel Chen
Today, right. So I am asking it this particular question, and it's just going to go and sort of do its thing. Part of what I have set up, because I sometimes teach out of this, is you'll see the running cost of if you were to be paying for this at a per word or token level. This is how much this query is costing. So about twenty five cents U.S. Later. It generated this code for us. If you buy these things, just just so you know, if you buy these things on a subscription, you're paying like, for example, twenty dollars a month. This will probably end up overshooting your twenty dollars a month, but that's okay. That's sort of why you'll, if you ever look online, you'll see that people talk about AI usage being not sustainable. That's kind of why.

01:14:19 Daniel Chen
If you care, like my current month of October spend, if I were paying for the token, is like four thousand dollars. But I am not paying four thousand dollars a month, so that's why I don't know. One of these days, like some bubble is gonna pop, and companies are all gonna fail, and blah. It's because of this. Okay, so here's the code that it gave us. It gave us NHANES. It gave us count and And it gave us this portion right here. It also gave us pivot wider. We'll sort of talk about. We'll get rid of that for now because we don't necessarily need that. So if we look at this, this pretty much all of the code that we have seen before. Count is probably a function that we haven't explicitly seen, but this the this where sort of reading the code and learn and using.

01:15:18 Daniel Chen
AI to help you learn come into play, where you haven't learned about count as a function, but it's counting as as a function name. It's like a very good name. It's counting things. If I were to do this the other way, you can check your work using some of the code that you might have already seen, which count is doing essentially group by summarize with n. Essentially, that's what it's doing. Count does that under the hood. It just makes it a little bit easier. So that's what's happening. So if you want, you can actually tell the LLM, "Hey, can you do this as a group by summarize?" It will probably write that code for you. But now you've learned another function called count, which allows you to count categorical variables. So here you can see if we compare like high income groups, like those two numbers look roughly the same. If we compare the low income groups, like yes, there is like a 2,000 count difference. Is that quote unquote significant? Probably, maybe, maybe not.

01:16:15 Daniel Chen
And if we look at middle income, it's still in the seventeen thousand. So yeah, maybe that is kind of true. In that, like, are there more points in the low income group? I I would say yes, and you can prove it to yourself that there's two thousand ish points more in the female group compared to male group. And maybe that's a finding that you are in your exploratory data world work, where you're not trying to make any claims and you're trying to see like this is what is happening in our data. I think that is a valid. Distinction and point that you can make, right? And I would say that part, that other than saying like, "Hey, how would we use?" Sorry, how how would we use income group? I would say that wasn't really scripted. That was just me picking out a variable that we used like in the previous week. I didn't know that was what was going to come out, but I think that kind of shows the process that you are going to work with when you are working with any dataset, and it happens across.

01:17:14 Daniel Chen
Anything outside of this particular class as well, right? Like even if it's coding related or data related or not, you still have to go and think through. Like, hey, if I wanted to visualize this, if I didn't have any bounds of what I already know and I just want to start making stuff up, how how would I go and visualize that, or how would I go and prove that to be the case? You can see. That was part of the exercise and that conversation that we were having. It wasn't trying to write the code first at all. It was hey, let's just talk through the problem, and then once we roughly have the what we want to see, maybe there's a hypothesis of what we expect to see, and then the rest of it came into hey, let's just prompt the LLM this one very specific thing that we want to look at, and we get a small-ish chunk of code, and then we can go from there. Part of like data exploring, right? So.

01:18:12 Daniel Chen
The next part that came out of this code was, hey, there was this pivot wider thing. I don't think we talked. We definitely did not talk about it, but there's like some data cleaning steps that's happening, and one of the things that's really useful is if you have the prompt, or if you're thinking in really small questions, like, hey, just show me this particular account because that is the next thing that I'm interested in. You get, you're trying to get the model to give you. Smaller chunks of code. Why? Because smaller chunks of code is a lot easier to review and read and try to make sense of what's going on. Are there scenarios like that? I have. Are there projects that I have done where like I I don't really care. This isn't even a data project. This is just something I'm doing for fun and I just let it go. Yes, there are those projects do exist. But when you're working with data problems, it's also important that you understand what's in the data set, right? So.

01:19:09 Daniel Chen
Don't, and I don't know how much you're doing this for your actual homework. Don't just say like, "Hey, here's the homework assignment." LLM, like, go and do it. If you're doing that like for class, sure, that's not much I can do to stop you from doing that for class. But if this was something that was actually really important or a real life example, it's important that you are also working with the LLM or the AI to understand the data, because. Something like this, maybe it doesn't matter right now, but this one little calculation right here might come back later on when you end up working with the income group variable, and maybe you'll be, oh, why is why all of a sudden there's more women in this particular thing? It's like, well, okay, yeah, maybe the there's two thousand more points in here. Maybe that's something that actually does matter later on. Those are little things that the model might not actually pick up on, but it's.

01:20:09 Daniel Chen
Your own exploration, where these are things that you can start to learn about your data and start checking as you work more and more with your data. And the other thing is, this is how you sort of learn bits and pieces of the code as well. So, if we look at what this additional code gave us, this pivot pivot wider. One of the things I noticed is like, yes, it dropped the missing values, the missing counts. There's probably a parameter in here that, Doesn't drop the missing counts, but the other thing that it's doing is you can see here each row became one income group, and then we have a separate column for male and female. Versus before we had the variable income group, the variable gender, and then the actual count. So pivoting wider is literally like pivoting the actual data frame. So that transformation is done by this particular function. There's a pivot wider. There's also a pivot longer. If you've worked with Excel and pivot tables.

01:21:07 Daniel Chen
Or it's not necessarily transposing, but if you worked with pivot tables before, that's the function that's actually happening right there. And again, this is an example of if I were to now think about what is a good way to present this table in a report or something. You might actually say that this view of the table might be more space efficient in a report, right? So if we're thinking about data and what we can work with data and the code that produces that data set, yes, there's going to be code that comes and that creates output like this, and this might be useful for. We can use this, for example, to create a plot out of. Right, we have.

01:21:58 Daniel Chen
Two categorical variables with account, maybe that becomes like bar graphs or something like that, which I should have just used that as the next example. But you might visualize this in a certain way, and this is how the ggplot actually needs your code or your data set. Why? Because if we look at ggplot, all of the things that you want plotted have to be like variables that it can point to. So it's not necessarily pointing to a variable called female and a variable called male. It's really pointing to a variable called gender, and then does stuff with it. So you're going to have scenarios where there's a data set, there's a data format that is useful for the code part of your data, and then there's might be another view of your data that is oh yeah the name is right here. There's another view of your data that is probably useful as like the report.

01:22:56 Daniel Chen
The report format that you have in your report. So, if I had this particular figure, it would make sense. Or one of the things that, if we were just talking about this small exploration, is I might have a pretty form of this table, or as far as this class goes, like this table underneath or before this particular figure to sort of contextualize all of the actual larger story. So, but. This figure itself still needs to be kind of self-contained, so we can still say like, "Hey, this is BMI by age, colored by sex," and it's still one point per record, and then you still have all of your axes all labeled. One of the things that you could end up doing is.

01:23:49 Daniel Chen
Maybe find you can if it's a really simple conclusion. Maybe you can have that in here. Maybe you're really looking at low income groups, like the study that you're working with is purely on low income, and you can say, in our data set, there are two thousand more female in the low income group compared to other compared to the rest. And if that's the reason why you're showing this plot, then put try your best to have that final conclusion in your actual figure. So. When people are just quickly glancing through it, they see what you're trying to say, and then they they don't have to worry about reading all the text around it. Okay, so we'll take a break, and then we'll prep for and I'll prep for the next round of the class.

01:24:36 Speaker 6
Perfect. All right, there's more of you guys today. That's nice. If you guys would like to join me, we're going to start standing up. I'll give seated variations for those of you who wants to stay seated, but yeah, please stand up if you can, make some room, and then we'll get started. Amazing. Okay, we're just going to start with some neck circles, just going one way.

01:25:16 Speaker 6
And switch directions. Okay, we're gonna get into the shoulders. So you're just gonna take up to your ears and then relax and take a deep breath in and out. Do this a couple times. Okay. Reach up, stretch. Do a little bit of a back bend. Oh, I heard that crack! And then grab onto your wrist, and then bend over to one side. When I was doing the neck circles, I felt like maybe ten cracks. Grab the other wrist and go over to the other.

01:26:17 Speaker 6
Going for you guys. Not good. I feel like it's like right in the middle of it right now. It's kind of the worst. At least say so. Okay. Cross over. Switch. We're.

01:26:31 Speaker 2
Gonna.

01:26:45 Speaker 6
Keep switching those ones. Okay, we're gonna get our heart rate up, so we're gonna do something a little different. We're gonna do jumping jacks. If you guys... Oops.

01:27:03 Daniel Chen
Okay. Experiments are conducted in such a way where things are.

01:27:11 Daniel Chen
Typically, like a linear model. So, I don't know. We don't talk about stats in this particular course, but yes, one of your very first health quantitative health courses are going to talk about, like, you have your t tests, which is fine, but you'll end up with like here's a linear model, which is drawing a straight line, and then you end up with generalized linear models, which is straight lines, but you transform the straight line or you mangle the straight line into some other shape, but it's still a straight line. It still begins with a straight line, so be careful about that. The other thing you want to be mindful of, and this kind of has to do with what we kind of talked about in the beginning about standard using some type of metric that's standardized off of something. So we use BMI early on, which is like BMI is like kind of a good proxy because it tries to incorporate weight with height, but that's slightly different between that is using the concept of.

01:28:09 Daniel Chen
You're trying to combine like multiple variables together. There's this other way of dealing with variables, especially in surveys, which is weighted versus unweighted. So this is something that ends up happening where if you were to take a random sample, especially in health, where it's survey data around an area, you might not get a response from every single type of demographic. In the same response proportion, that's the same. In the same response proportion, yeah. What does that mean? If I were to sample randomly sample the students from UBC, it's very unlikely that across all of the income, gender, race, other demographics, that I'll get the same exact count across all of those groups, right?

01:29:05 Daniel Chen
There might some groups might get overemphasized because maybe there's more of them. Maybe they get overemphasized because I decided to do it early in the morning. There's only a certain type of students that do that. Versus like late at night, there might be a different demographic of students that do that. I don't know. So what ends up happening in a lot of survey data is they'll take, they'll essentially take the census data and say like, hey, this what you sampled. This the actual census data that we have. And let's boost the counts of the demographic that you have less of, right? So there's like different weighting that ends up happening with your data, and so especially in health data, you want to make sure it's health data, especially health survey data. You want to be very clear if you're using the weighted counts or just the counts or values from the raw data set itself. Things like NHANES, a lot of these.

01:30:03 Daniel Chen
Again, a lot of this survey data, there will typically be a column that says like weight, and it's up to you to. You can see right here, we didn't use the weight parameter in any or the weight variable in any part of this analysis. I don't even think it exists in the subset that we have. So, this is all unweighted data, which is essentially just saying we're just plotting exactly what we collected and we're not trying to make any Transformation that is representative of like the actual population according to like the census and and stuff like that. The other thing that you want to be mindful of, and this is why sometimes you saw this in this last figure, was we just went through an example where yes, we are trying to plot the different income groups.

01:30:56 Daniel Chen
By gender, but then you decided to say like, "Hey, the NA portion is taking up space. It's also a really low count. That's not the actual point that we're trying to make. Let's just get rid of the NA group. That's okay. But if you get rid of that type of count or that type of like sort of feature from your dataset, you do want to make sure, especially when you're writing up these technical documents or when you're going through and talking about your data." You actually do like a missingness analysis because you want to make sure that if things are missing from your data, there is essentially like a random reason why they're missing. You don't want to say like, "Hey, there's why are there no low-income women in this particular dataset?" That's a example of an extreme example of missingness that is not random because why didn't you? Why is this all not here? Is it because this.

01:31:54 Daniel Chen
Population doesn't exist, or something happened with your data collection. Like you just on purpose didn't select for them, or something happened with the data that got combined, and all of a sudden all of those values got dropped. You do want to make sure that you do a thorough count, or try to figure out like, hey, does this amount of missingness make sense? Sometimes you'll get columns where ninety percent of that column is going to just be NA. And maybe that's up to you to say, hey, this is not a useful column for this type of overall analysis. Maybe there's something else that we want to look at with just the people that responded to that particular question. So that's something else that you want to look into. Not every figure that you look at is coming from data that is complete. So you have to make sure that there is somewhere that's talking about like how many missing, what's missing, what got dropped out of your data, and that all needs to be.

01:32:50 Daniel Chen
That's typically something that ends up happening in the figure caption, where you talk about it. You don't necessarily need to show the missing count in the figure itself, because the figure itself you're trying to just say here's the main thing, here's the reason why this figure exists, and this is what I want you to look at, and then the figure caption can talk about some of the details behind the data, and if you need more words, then that's in the body of the text, not just the figure caption. Other things. Hidden hidden or small cell counts. So this is an example. Another example of like what did we do with the NA column? Sometimes the NA column, or it could in this particular in that particular example, it just so happens to be the NA column. But it could be in another group that's just really small. And maybe if this if that was no no, yep. So maybe this could have been.

01:33:47 Daniel Chen
Another like super high income group. I don't know. Maybe that's something that you actually care about. You can you can go and leave it. But oftentimes you'll have because of how the data was surveyed, you some people will say like, oh, there's not enough people in this particular data set. It's like you can barely see it because all the other numbers are much higher. Let's just get rid of it from the actual visualization. Be mindful of that as well. If you find, like for example, here we see gender that says male and female, and you know, like, why are there not like not other genders being tracked in this particular dataset? That could be something. Is it is it because the data was collected with only those two options, or all the other options were dropped? That's something for you to go and figure out, like what is happening in that particular period. If you were, if this was a research question around.

01:34:50 Daniel Chen
If this was a research question around like the LGBTQIA group, yes, that would be very concerning. Like, why why is this only two? This doesn't make any sense. Is there something wrong with the data, or when the data was imported, all of those low frequency counts were dropped? That is something that you might want to think of. So, also, it's really important to see what's actually missing from your data. Those are other ways that again visualizations can be. Misleading. Okay, so let's take another break. I'll sort of copy in the next couple examples, and then I think that'll be the end of today's class. So come back at twenty-five past the hour.

01:39:57 Speaker 2
Okay,

01:39:58 Daniel Chen
All right. So here's some code. Actually, let's let's look at. Actually, let's let's do it this way. Here's some code. It's running ggplot. It is using some particular dataset. It is going to be. Using columns from that particular dataset, so there's a variable called cycle mean BMI, and then we're coloring something. And then there's also grouping, which is related to the color, which is drawing the circles and stuff like that. But we don't have to worry too much, other than like yes, it's grouping things together. There's geom line and geom point, so it's going to be drawing lines and drawing dots. There is a color palette that's being used.

01:40:53 Daniel Chen
And then there is a manual setting of the y-axis, and then we have a couple of labels. So we have a title, the x-axis, the y-axis, the color for the particular legend. There is a theme where it's probably setting the font size to something, and then there's another theme change around the x-axis text. So something with the x-axis, the text is going to be doing something. Right here, like the word angle is involved, and then there's legend position. So the color legend is going to be moved to the bottom. So I read that out loud. If we look at the actual figure, there's a lot of visual tweaks that happen. So the font is yes, the font probably looks a little bigger than a normal figure. You can see that the x-axis text is rotated a little bit, so it's not just plopped on top of one another.

01:41:52 Daniel Chen
The previous example, I flipped the x and y axis, but nothing stops you from rotating the axis. So that's what's happening here. There's some text rotation. There's the title and all of those pieces there. So that's all the visual aspects. But then one of the things to that I the example I just went through was you'll notice that the x axis or the y axis doesn't really start from zero, right? So if we just look at this and we look at the mean BMI. You'll see that, like, yes, it looks like BMI is just increasing over time, which might be true. But if were to say, "Hey, like, there's something kind of weird with, like, why are you zoomed into this particular plot?" and were to actually just look at the plot without it zoomed in, would you still make that case around like, is BMI really increasing over time? Probably would say no. Like, this looks like a relatively flat line to me compared to something like that. So that's.

01:42:50 Daniel Chen
That's a pretty good example of visualization, especially that zooming ends up being something to watch out for because you really do see this almost in any non-scientific communications, mass general, like general public communication. Figures end up with zoomed-in legends, like very, very often. Again, to make this claim that hey, look, we have to do something because BMI is increasing and that's bad, and so you have to buy our product. So you can like whatever make get healthier or have a lower BMI, right? People or you'll see things, overexaggerate claims, and that's a very easy thing to do because it is literally happening, like with this one line of code, right? And be mindful of that. The other thing that's, I don't know if anyone's like actually looked ahead in the textbook, but.

01:43:49 Daniel Chen
Is there like other than the zooming part? Like we can even look at here if you want. Let's say we fix the zooming part. Is there anything else kind of weird around this particular plot? Does anyone notice? This will be like the one. Like if you answer correctly, you can get a T-shirt.

01:44:03 Speaker 2
Anything weird.

01:44:07 Daniel Chen
Go on once. Go on twice.

01:44:22 Daniel Chen
Uh, starting point of BMI, like the zero portion.

01:44:26 Speaker 3
No, I mean like where it says the groups under any discussion.

01:44:28 Daniel Chen
Uh, it's, yeah, yeah, that that that's something that comes up. There's a factor of that, yeah. Yes, no. It's very subtle. I I pretty much did not catch it, but it was like yes, this is why this is a great teaching example. Um. So what if you look at this particular plot? What's also missing is twenty nineteen to twenty twenty one is not on this particular figure, right? Like pretty much this figure drops COVID, like the COVID years, which is you know, that's great, but I don't. I would claim like this dropping n on equals thirty is probably not enough of a reason, or it's like not loud enough to tell you like, hey, there's a big chunk of data that's missing in here.

01:45:18 Daniel Chen
A couple ways you could fix this. It's a little bit harder in ggplot. What I've seen in the past was, you essentially use the facet principle, like the facet ability. You plot one, and then you literally have a gap or another facet for the other plot, or maybe it just ends up being like one point, which is kind of weird, but that ends up happening. That's also why in a lot of figures you'll see like a jagged line through it, and it's like a visual cue to say like, hey, there's like. There's a big space missing in here. Sometimes, what I've also seen in the past is you'll leave those. You'll definitely leave those years like nineteen to twenty and twenty to twenty-one, but you replace those with like a dotted line. So a couple ways you can do that, and again, you can prompt your way through it. The the break part, like.

01:46:09 Daniel Chen
The facet is relatively simple because you can do it as a facet. But if there's only one, it looks weird because it's just a dot on the other end. I don't remember off the top of my head if ggplot has the ability to do that like jagged line. So my next guess would be, hey, can you keep those COVID years and use a dotted line? That's probably the way to go, but. That at least like this is kind of documented. Like, hey, why is COVID missing, or why are those years missing? Maybe it has to do with the n equals thirty. It's very subtle. That's why I said it's like a very subtle thing. So that is something that ended up happening way, way higher up, right? There's nothing around this figure that would have suggested like, why did that get dropped out of my data set? It didn't even like show up at all, right? So.

01:46:57 Daniel Chen
That's a visual, or that's kind of a hint that oh, it happened before you actually went and created the plot, and so what ended up happening was yes, there's a literally a filter like you did group by summarize, so you're counting based off of something, and you're dropping something where the count is greater than 30. You'll see that, in a lot of, health or a lot of kind of, like t tests related.

01:47:27 Daniel Chen
Statistics where they they pretty much make try to make sure that in any type of group you have at least thirty people in it. It's a very it's like a very simplified version of like here's a good rule of thumb to make all the stats work down the line, where you're trying to get counts over thirty, so you don't have to do additional stats to account for like low frequency counts. You just try to keep sampling, get enough values until. Everything meets this general, overly simplified number of thirty. There are, I would say, take a stats class, or that's that's what you end up finding when you do like power analysis and all of those other things. Generally, people will end up saying like, "Hey, is it more than thirty?" So that's a pretty good common cutoff that you'll see.

01:48:18 Daniel Chen
That is something you want to be mindful of. Now that you know that this is something that could happen in your dataset, or when you're given data, you might even be given summarized data. So this isn't even like in your actual data code that you've written. But how would you go and discover something like that? Well, if you took the x variable, which is cycle, and you either took the unique values of cycle, or you can get it from counting. You should look at your data to make sure that, like, hey, this looks like it's a bunch of years. Does it cover all of the years? Are there particular years missing? If so, can you go and figure out why? In this particular case, yes. If we were to get rid of the n equals greater equal to thirty, you would get the COVID years back. But there's also a chance that you are getting data from somewhere else, and this is also very common.

01:49:13 Daniel Chen
Where a lot of the data around COVID ends up being all like a whole bunch of like asterisks or like hey something really weird happened here, and so there's all of these other confounding problems. So we're just not going to put COVID years in our data set because it requires a whole bunch of other adjustments if we want that data in there. So be very mindful. Like this is one example of like hey now that you know COVID is probably going to be a very common thing you look for, be mindful of that right. I would say this is a lesson that, like, I am able to tell you by just looking at code and looking right here. A lot of people end up finding that out the hard way, where they're just processing data and they come up with like some linear model, and then all of a sudden, like, it doesn't really work properly because there's there's values that the model was never even trained on, or it.

01:50:07 Daniel Chen
Or they have the COVID years in there, and then all of a sudden, like the model's actually off because they didn't adjust for COVID numbers. So again, think about what's actually in your data. Think about are there any external factors that would make this data behave differently during certain times, right? And again, COVID is a very big example of something where if I were to see differences from the COVID years. It's very easy, and it's a confounding problem of oh, is this a real thing that happened, or is it because there's also COVID that happened around that time, right? If you're looking, I think like someone in the class like works with insurance, like I I've worked with insurance data before, where yes, you're you're looking at life insurance policies, and you're like okay, there's a bunch of extra deaths that happen in 2020 to 2022. Does that mean more people were actually was the rate of death like.

01:51:06 Daniel Chen
Actually, like, is that a real rate, or is it just because yes, that was COVID? So now, how do you adjust for the extra deaths that came from COVID versus just treating those numbers as like the actual raw counts? So probably additional data processing that happens there. Maybe that is something that you definitely do need to talk about if that is related to your dataset. Again, something to keep in mind. Don't just take your dataset and treat it.

01:51:36 Daniel Chen
Blindly as is. Think about all the other external factors that can happen with your data. Last part, you kind of we kind of already talked through a lot of the things here. But again, here are a couple of templates that you can use as you are sort of vibe coding or light or using these AI agents to help you with your actual code. One of the things. That you'll see. Give it the actual dataset. Don't give it an image and be like, "Hey, can you go and recreate this image?" Try to be as specific as you can. So tell it the variable name. Tell it the columns that you want to work with. If you can, like, tell it the type of figure that you want to work with. Sometimes it's not always clear like what the data type is. So you can even say like, "Cycle is a categorical. Income group is a categorical. This is continuous."

01:52:35 Daniel Chen
Prompting all of those things does help you get a much better first answer, and sometimes, depending on how the harness is set up, the more context that you give it, it can. You can even ask like, "Hey, is there another way you can visualize this data?" You can actually ask that type of follow-up because it has, it understands or has some context around like the data type that's being stored. Right, so the more verbose that you can be, the better your results will be. But in order to be more verbose or more accurate with your wording, you have to understand like what's actually in your dataset, right? So that's why there's a lot of code that you might end up doing that looks at summary counts. Again, you're probably prompting for that anyway, or you're already prompting for it. But that's why we went through like that sort of those couple of exercises, which is think through the actual problem.

01:53:34 Daniel Chen
Versus just saying like, "Hey, go and write the analysis," right? Like that's a very general, broad way of working with with data. That you want to be as specific as possible. Again, you want to make sure that the labels all make sense. If you are filtering data because you're looking at a subgroup, again, make sure that the prompt understands that. Copilot. Is essentially reading your files, and it has to print things out in order to actually see that's what you're doing. So sometimes it may not see that particular piece of the code, or maybe you ask a question really out of context, and it doesn't know that. This ends up being really prominent if you are not using LLM harnesses, where it can't actually read your code from top to bottom. If you're just prompting it through like the web interface, it doesn't know that you just went and filtered.

01:54:32 Daniel Chen
Your data greater than thirty. It's just gonna. You're just gonna say like, hey, like here's the variable. Go and create this code. It can probably generate a really good piece of ggplot code that you can copy and paste, but it again won't know that you did all this data processing. So, the labels, the title, the legend, all of those things are going to be things that you actually should be writing on your own, or at least prompting in a lot of detail, and the LLM is essentially like. Just doing copy edit and fixing your English around making your wording a lot clearer. The other thing, again, that ties into the next point around making sure that any type of limitation is really clear. So, for example, the previous plot, one of the limitations around like, hey, the COVID years are missing. That is not very clear, and doesn't even matter how much text I would write to define the that the COVID years are missing.

01:55:29 Daniel Chen
A dotted line will do so much more work around, like, hey, there's something weird there, and if you combine that with, hey, we drop counts greater than thirty, those are also the COVID years, that will go a lot a long way in terms of making your actual figure work independently and also give it a lot more context, and if you think about. How you would react to something like that if this wasn't your own work? I know that we're all we all have like the IKEA effect, where things that we make are like so much better than if we were to objectively look at it outside. I would say if I see a figure where there are dotted lines and really emphasizes the limitations, but also tells me what I'm supposed to be looking at or the story that's coming out of it, it gives me a lot more confidence in the sense that.

01:56:18 Daniel Chen
Hey, this is something that is actually fact checked, or I believe I have a higher chance of believing what's happening here. If you're not doing weird things like cutting the access, you're making it really clear that certain years are cut off or the limitations are cut off, and whatever point you're trying to make, that would all be really good. You can also, I mean, again, for something like BMI, you could also make the case that there is almost no such thing as like a zero BMI. So sometimes it is valid to like truncate the axis if it's you know if it makes sense that you can do it, but only do that if you're trying to not overemphasize like a relationship that isn't there, right? So again, there are a lot of things. It's not always as simple as.

01:57:13 Daniel Chen
Oh, this doesn't start from zero, so this thing doesn't make any sense, right? So just keep that in mind. The other thing that ends up happening as well, you kind of saw that with. I mean, it's not the best example of this problem, but you kind of see that here between the n a and the number of records. Sometimes, if you have very big gaps between something, instead of truncating or dropping certain variables, you might say, "Hey, we're going to put this axis on like a log scale." So essentially, like if you are dealing with things that span multiple zeros, and you have values with fewer zeros and values with way more zeros, you end up with like a giant bar.

01:58:08 Daniel Chen
And then, like a very, very tiny bar, and it becomes really hard to actually see, like the the higher count, like completely over, like overwhelms the smaller bars. You'll see in a lot of like general public type of communications that they typically don't. They try not to log scale the x axis because that is a mentally more taxing jump for a lot of people to see. And so again, that ends up being maybe you split up lower versus higher. Maybe you end up creating facets of your plot just to be able to split those up because the bars are completely overwhelming. The the counts from one group to the other. So you'll see, like yes, why didn't they just log scale it? Everything could be on one figure. Log scales are a little bit harder to to see.

01:59:00 Daniel Chen
Sometimes, if your main point is to say, "Hey, this is a linear relationship," it just so happens to be on a log scale. Fine, that's the story you're trying to tell. But if you're trying, again, think about who is going to be looking at your figure, and that's also a reason why you probably don't see a lot of log scaling in the general public, because they try to format or represent or show that story without having to do that, because again, most people are not used to looking at log scale. Unless you're working, I guess, like the only group of people that end up log scaling everything is like the astronomers, which everything is in like distances in space are just so far and big that like they're already working with exponential notation, so everything's in log scale anyway. So again, pay attention to that. Pay attention to the axis values. Again, not everything begins with zero, but there there could be.

01:59:56 Daniel Chen
Exceptions to to why that's the case.

01:59:59 Speaker 2
All right, cool.

02:00:09 Daniel Chen
I'm just trying to get to the homework assignment. Right. Yeah. Okay. So. Your homework assignment. Remember, there's two due next week. There is the visualization homework assignment that's done by yourself, and then there is the project proposal with your actual group. Their proposal is just a proposal. You're not doing the full report. It's just you have like work on your data set, think through the problems, think through what you might expect to see. I don't remember off the top of my head. You might have to do like a yeah.

02:00:51 Daniel Chen
Like a very quick, like what is in my actual dataset, but again, that's just to make sure that you can load. Everyone has access to the data. You can load it. You can kind of think about what's in here. That's all we're trying to look for. The other thing that's important in all of your homework assignments is document the. We just assume that you're using AI for everything. But the important thing that we're essentially asking you for, part of your homework assignments, is writing down the actual prompt that you're using to get that particular piece of code. I know sometimes there's a couple of turns that happen between getting the correct code, and do your best to sort of document what the prompt that was being used in the real world, like.

02:01:48 Daniel Chen
Do we verbatim copy our prompt? Not necessarily, but we definitely do. Sometimes leave comments around like this is generally what I prompted for this particular class because coding is not really part of the thing we're trying to get you to write by hand. The prompts are the actual thing that we're trying to have you document. So just keep in mind you're really just documenting the prompts. That's also really helpful in the future because you'll see. If there's a piece of code that you don't fully understand, hopefully the prompt reading it will guide you towards like, oh yeah, this is generally what this part of the code that I haven't seen before is doing. So yeah, document that. Again, think about it in terms of if I were to try to reproduce this code again, what would I actually try to type in? So again, sometimes it takes a couple of turns or a couple of back and forths.

02:02:40 Daniel Chen
You don't need the whole transcript that gets very long very fast, so you can summarize what you're asking for, and that's okay. All right, so we'll end class there. And again, my office hours. If anyone has any questions around stuff, I am on the third floor, right in front of the elevator. So take the elevator or walk up the stairs. If you're taking the stairs, that's, Pass the double doors on your right, and if you're taking the elevator, just slightly walk left, and you'll probably see me sitting up there.
