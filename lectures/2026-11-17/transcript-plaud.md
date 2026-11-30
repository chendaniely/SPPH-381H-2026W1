00:00:06 Daniel Chen
Share.

00:00:29 Daniel Chen
Cool. I am ready.

00:00:32 Daniel Chen
So we actually get to

00:00:36 Daniel Chen
Go towards some of the more fun stuff. I think fun stuff, as in being able to take the actual work that you are creating and actually creating something that you can present with. This is also important because your final project is like recording yourself doing a presentation. This is going to feed in. This process is going to feed into that. I think there's enough time and I again might go off script, and luckily this is all recorded.

00:01:07 Daniel Chen
There's a couple of really cool things around the tooling that we're using

00:01:15 Daniel Chen
Tooling, not in the context of CodeSpaces, because I'm sure we all have a love-hate relationship with CodeSpaces. But the reason why we're using CodeSpaces again as sort of

00:01:28 Daniel Chen
I apologize. It is right now because of the way tokens and AI stuff cost.

00:01:39 Daniel Chen
We're using Copilot, and you can see this list is always changing every week. It is really the only way we can get some amount of free credits to use the actual frontier models, which are Claude or GPT or ChatGPT.

00:02:01 Daniel Chen
And that's really it. There's almost no other provider these days. Every month, it's probably something different. I would not be surprised if CodeSpaces shuts down this time next year.

00:02:13 Daniel Chen
But it really is the only way we can have a proper coding agent without forcing everyone to pay for a subscription for the length of this class. It's what, like twenty dollars plus tax. Twenty dollars U.S. So it's like twenty-seven, I think, close to thirty Canadian a month for what three months is not really something.

00:02:36 Daniel Chen
Especially as an instructor, we're going to say, in order to take this class, please go and spend ninety more dollars. It's not something that we want to do, even though that ninety dollars will bleed into all of your other courses.

00:02:49 Daniel Chen
Depending on who you are, that might be worth it.

00:02:52 Daniel Chen
But that's again, that's sort of the economic limitation that we're working with. CodeSpaces is one of the sort of workarounds. We can actually show you how agentic coding harnesses work, or agent working with an actual agent.

00:03:10 Daniel Chen
In some capacity, used it enough to actually see that it is. I would say it's pretty cool in the sense of you can ask it questions. It can literally go and modify your work, not just say.

00:03:21 Daniel Chen
Here is the code that I think you need to write. It can actually say, "Here's the code. Here's the actual code you should have." The other nice thing, again, that these harnesses allow you to do is you can ask questions directly as you're coding along. So if it's giving you an answer that you don't fully understand, you can very quickly write a follow-up, and it has all of the context of the code that you're working with.

00:03:50 Daniel Chen
Again, be careful of the code you have and what it could potentially read.

00:03:58 Daniel Chen
I do have some instructions on how you can set up a local model, but again, this stuff is going to be so dependent on the actual computer you have. I know some students show up to the campus with just an iPad.

00:04:16 Daniel Chen
I didn't know you could do that, but they just show up with an iPad and it's like I can't do anything that's not on the web with you. We have to work around all of these different compute resources. But I think there's totally a way where I can show you what a local-ish model is. It'll be really bad, but you'll see how really bad models perform and how that works. But you can totally have this kind of experience on your own computer if you want as well.

00:04:42 Daniel Chen
So that's CodeSpaces.

00:04:43 Daniel Chen
That's one of the pieces of tooling that we're working with

00:04:47 Daniel Chen
But the really important thing we've exposed you to Quarto for this particular course, and Quarto is a really cool

00:05:07 Daniel Chen
Scientific and technical publishing system.

00:05:10 Daniel Chen
So far.

00:05:12 Daniel Chen
The course textbook that we're working with

00:05:18 Daniel Chen
Data science. This course textbook is written in Quarto. It's using Quarto to create this website that is the actual textbook. You can totally create something like that on your own as well.

00:05:36 Daniel Chen
I use it for here's my personal website. This is built on top of Quarto, and what's nice is because you can have code in here.

00:05:49 Daniel Chen
I think I have. I don't think I have code. Do I have code? I think I. I think I hit all of the code.

00:05:57 Daniel Chen
Yeah.

00:06:00 Daniel Chen
Nope. This one has code.

00:06:03 Daniel Chen
So again, you can write things that have regular prose text, actual R code and actual R output. This is really similar to the actual homework assignments that you're working on. You're working on a QMD document. It renders the whole benefit and one of the things you've been working on in class is that you need to communicate and write something in English. You also need to write code, but you also need to talk about the output of the code. How do you string it all together?

00:06:32 Daniel Chen
Quarto is doing something like that. This is an example of one of those Quarto documents.

00:06:39 Daniel Chen
Shoved into the Quarto website interface.

00:06:43 Daniel Chen
Each one of these chapters is a Quarto document shoved into the book website interface.

00:06:51 Daniel Chen
I use this pretty much for almost all of my classes that I teach at UBC.

00:06:59 Daniel Chen
This is another class I teach for the master's program. This is a website that also looks like a book. We're putting these two things together. Here's the actual course textbook for this particular class. It's all written in Quarto. Why are we using something like Quarto?

00:07:21 Daniel Chen
Again, if you're in a data science program or some type of data science program, you're probably writing R code. You're probably writing Python code.

00:07:30 Daniel Chen
You need to have the code with the output in order to talk about it. That's why we end up using Quarto.

00:07:38 Daniel Chen
One of the many other things that Quarto can do, and this is where we're heading today.

00:07:45 Daniel Chen
So I told you about documents. That's the actual thing that we've been working with this entire time. Your normal single QMD file that you put into the submissions folder that gets graded.

00:07:55 Daniel Chen
That is the HTML and PDF version of a Quarto document.

00:08:00 Daniel Chen
What's also cool is if, for whatever reason, you just need a Microsoft Word document. Quarto can also export out to Microsoft Word documents.

00:08:10 Daniel Chen
That's sometimes really important for publishing. Some publishers only take Word documents, which is absurd and crazy. But sometimes they only take Word documents.

00:08:20 Daniel Chen
Each one of these things also has template files. So if you have a Microsoft Word document that has to have a certain font and a certain color for headers and things like that, there are ways of doing that. But usually HTML and PDF are easier ways of generating those types of reports or documents, and Quarto can do that. We kind of talked about dashboards a little bit from last class. Quarto can.

00:08:47 Daniel Chen
We did a fake dashboard where we're refactoring our code, making changes to some of the code base, so we can work with changes to a visualization and quickly explore. Quarto can formalize that, and you can actually have buttons and widgets. That is also something that Quarto can handle.

00:09:13 Daniel Chen
Websites and books; those were the two examples that I just showed you about. Today we're actually going to talk about this other format called a presentation. Quarto can actually dump out presentations.

00:09:25 Daniel Chen
If you really need a PowerPoint file, yes, Quarto can do it. I would say don't expect.

00:09:30 Daniel Chen
The PowerPoint to have all of the fun, crazy animations and things like that. I know that is a really cool thing.

00:09:38 Daniel Chen
The way I like to think about it is, if you're giving a data science talk, it's very technical. It's kind of boring, but you can still make things look a little bit nicer. The nice thing about this ecosystem

00:09:51 Daniel Chen
And this might be where the tangent will go next week.

00:09:56 Daniel Chen
It's because you're using Quarto and because you're using Jupyter. You're using GitHub.

00:10:02 Daniel Chen
It gives you these are all the pieces like websites

00:10:07 Daniel Chen
Presentations, documents. Those are all the little pieces you can start putting together to create a personal portfolio. So even if you plan on doing data science or not, if you actually want to work on code or not, if you want to start a cooking blog.

00:10:25 Daniel Chen
These are all the pieces that you can do to just start any particular website that has a blog format, or really anything that you can think of. With agents, you can have it update the HTML, CSS. Quarto does. It's not as pretty as the really big JavaScripty ones. It's less animation focused. But if you need something that's relatively simple

00:10:49 Daniel Chen
This is a pretty good starting point. And again, if you especially if you end up needing.

00:10:55 Daniel Chen
To capture R or Python code.

00:10:58 Daniel Chen
These are all the pieces that you need.

00:11:02 Daniel Chen
The pieces of my actual website. A lot of

00:11:07 Daniel Chen
The setup here, the way it looks, is kind of just with an AI. Like, like this little animation thing. Like, I don't know. This is

00:11:16 Daniel Chen
Go do that. Make it look a little less boring. That's what I've done.

00:11:20 Daniel Chen
You have all of those pieces, and I would say

00:11:24 Daniel Chen
Even for me, I have a little project section. These are my main projects that I'm working on or want to showcase.

00:11:36 Daniel Chen
And then here are other resources around talks and things like that. The reason why I mention portfolios

00:11:44 Daniel Chen
If you do want to get into data science, these are things that are probably really useful to put on a resume. You can have a link that says I gave a talk around this. Here's the actual link to the talk, and you can literally access the presentation online. It's no longer a presentation that only exists in a PowerPoint. The only way you can get access to it is if you email me somehow and I email it back to you.

00:12:18 Daniel Chen
This is just a thing that exists at this URL.

00:12:21 Daniel Chen
It's using the GitHub infrastructure, and you can literally send a link to your mom and be like, "Look what I made!" Right, and she can look at it on her phone.

00:12:32 Daniel Chen
More and more, this used to be a thing that back in ten years ago was if you can get something on the internet, it's amazing. It's almost like more and more, this is becoming the.

00:12:46 Daniel Chen
The standard of what people are expecting in some type of data science communication thing, like you should know how to put a presentation online, and we're going to get through the presentation part this week, and then I'll figure out some time on how to get it online. But if we can get through this week, it's actually not that difficult. If you can trim it down, or it's not that difficult to get something like that. Here's a talk that I gave earlier in the year. Here's a cherry blossom talk.

00:13:17 Daniel Chen
And you can add colors if you want. Again, it's not that pretty, but the main thing that makes this work is you can see this is a very technical talk where I actually have to show you R code and the output of R code. Right? And so that makes things like PowerPoint will not work in PowerPoint. The amount of copying and pasting if you have to make a change to update something is not going to be a very feasible way. So if you ever have to deal with code.

00:13:45 Daniel Chen
And presentations and communicating results from that comes from code.

00:13:51 Daniel Chen
We've been working with Quarto documents. We're going to migrate towards the slide presentation, and that's essentially what's happening. That's all coming from Quarto. One of the things I know is this is a very agentic focus, like just throw it at the AI kind of thing.

00:14:08 Daniel Chen
Which is totally fine.

00:14:10 Daniel Chen
The reason why I want to make sure you know the actual words. It's because when you are going to talk to ChatGPT or when you're going to talk to any of the Anthropic models or Copilot

00:14:24 Daniel Chen
If you know the ecosystem of tooling that you're working with. In our case, we're working with Quarto. Nothing stops you from saying, 'Oh, we're making the Reveal JS HTML slides. That's what we're actually going to make.' You can give it this URL and say, 'I am making a Quarto Reveal JS presentation. Here's the link to the documentation. I have a question about'

00:14:47 Daniel Chen
That's a lot of times when I

00:14:50 Daniel Chen
Even with my master students, they always ask me this question, like, "Hey, can you teach us more about coding with agents?" A lot of it is, "Do you know the right words to type in?"

00:15:01 Daniel Chen
You can very easily type in, "Make me a presentation," and it's going and it will make you a presentation. It might use a whole entire tool stack that you don't really know how to navigate, which, if your goal is just to play around with Copilot and make something as pretty using English words only.

00:15:19 Daniel Chen
Go for it.

00:15:21 Daniel Chen
But if you're in this realm that we're trying to get you in, which is you are now responsible for the work that you're presenting, which is always the case, but now we have this like I don't know if you actually know what you're doing. There's because of the AI layer. You're still responsible for those bits. So knowing the words, knowing the jargon, knowing where to find the documentation, is really important. I also wrote a couple of blog post entries around knowing where the documentation is or knowing what the thing is called.

00:15:53 Daniel Chen
Is these days like that is almost the entire problem? If you can give ChatGPT this documentation page, chances are, it can solve your problem in a much better way than you just saying fix it or I don't know what's happening. I had a student who needed to make the slides, the text on the slides just a little bit smaller.

00:16:24 Daniel Chen
And it's literally like you just add this dot smaller tag to the slide title, and it will make the font smaller.

00:16:32 Daniel Chen
Because they didn't know about that, they didn't know how to guide the LLM. It ended up writing like this whole rework around all of Quarto's export how it makes a slide deck.

00:16:42 Daniel Chen
I don't know what's happening

00:16:45 Daniel Chen
But it's literally like, what is this? Less than ten characters. You just need to type that in, and then it will fix it. So those are going to be things that sometimes you might get the end result, but it's in this whole crazy Rube Goldberg way of getting it. And again, that's going to be a problem with a lot of AI tools.

00:17:05 Daniel Chen
The first way you combat that is to know where the documentation is for the tool that you're using, and literally give it the URL as you're asking your question.

00:17:15 Daniel Chen
A lot of these open source tools, or sometimes if the actual website is blocked, you can always use them.

00:17:23 Daniel Chen
Here's the actual GitHub repository of the code. Go look there to help you answer the question.

00:17:32 Daniel Chen
Those are very valid, and those are things that I do all the time.

00:17:37 Daniel Chen
And that is

00:17:41 Daniel Chen
How when people talk about how do I do prompting, that is how you are prompting.

00:17:47 Daniel Chen
Give it the context it needs. Don't assume that it knows what you're talking about. You should know enough about what you're doing that you can at least pull up the documentation to go and read it.

00:17:57 Daniel Chen
That's why sort of where we're headed. Today we're going to be talking about Reveal. Js. Reveal. Js is a JavaScript library, so it's not really a Quarto thing. Quarto just builds on top of it. But this slide deck that you can see, like that, this presentation kind of looks like my cherry blossom one.

00:18:20 Daniel Chen
This presentation thing is its own tooling.

00:18:24 Daniel Chen
Quarto is built on top of it, so we can do all of we can write the slide deck using the markdown tags and syntax that you've been using for your Quarto documents.

00:18:37 Daniel Chen
And it's actually, you'll see the way you turn a document into a slide deck is like a two-word change, and then you get a.

00:18:46 Daniel Chen
A slide presentation. That's going to be the plan for today.

00:18:50 Daniel Chen
Which is I'm going to walk you through a lot of some of the things that we've been talking about, like communicating results, and then have you start working on getting the slide format set up in your actual group project because there is a peer review thing happening this week. Just to have that foundation ready when you leave class, that'll be a good way to tie everything together.

00:19:49 Daniel Chen
So this week we've had this idea. We've mentioned this concept before, especially with the dashboarding thing we did last or two weeks ago. The whole premise of a dashboard is to make it useful for one person to answer one really specific question.

00:20:08 Daniel Chen
And document the dashboard or the refactoring of your code to answer a really specific thing. If it's not useful to anything you care about, why would it be useful to anyone else?

00:20:25 Daniel Chen
So this week we're going to expand on that a little bit. Your main task is trying to identify just one thing.

00:20:35 Daniel Chen
Write to the writing for one set of audiences.

00:20:40 Daniel Chen
To answer one particular question, you're going to have a table, figure, or dashboard output, like some type of visual component.

00:20:49 Daniel Chen
But then the other thing is

00:20:52 Daniel Chen
Because we're in a public health program and it's primarily guiding you towards some type of research path

00:20:59 Daniel Chen
You do need to be able to write down essentially the caption of what you are presenting. So if it's a table, you still have to say what is happening in this table. If there's anything interesting happening in this table, point it out.

00:21:14 Daniel Chen
If it's a figure, again, maybe you have annotations on your figure, so it's even more clear. But again, you still need to have essentially a caption or a blurb. This is a very research-focused way of thinking about it. On the internet, when you're just blogging and things like that, you might not need a caption. It's still useful to say what figure one is doing. On the internet, a lot of your description might actually go into the alternative text of the actual figure.

00:21:49 Daniel Chen
Which is the text that gets read when a screen reader is navigating the website. So you might end up writing two.

00:21:59 Daniel Chen
Blocks of captions, especially if you're doing internet communication, which is you have maybe a blurb around what a normally sighted person would need to read to understand what's happening, and then there's the description of

00:22:15 Daniel Chen
There's like in actual detail. How would you describe this figure to someone who can't see?

00:22:20 Daniel Chen
So that's called an alternative, an alt text.

00:22:23 Daniel Chen
That is something that Quarto can do. It can handle it. It's one of those things that if you're thinking about having a good website or some presentation, you should probably think about doing that.

00:22:38 Daniel Chen
I might not be the best person. I'm pretty sure if you look at my last thing, this might not hold up.

00:22:50 Daniel Chen
I think this one does it.

00:22:55 Daniel Chen
Nope.

00:23:01 Daniel Chen
Do I have it?

00:23:03 Daniel Chen
Yes. Here's an example. I'm trying to define what vibecoding is. Here's a screenshot for a normally sighted person. You can read the screenshot, and here's the figure caption of what is happening. You can see there is a giant wall of text here.

00:23:25 Daniel Chen
That's right here. And this is under a tag called alt text equals. And I literally told Claude, I think can you take the text from the image and turn it into text so a screen reader can actually read through all of this? Because it is a picture.

00:23:39 Daniel Chen
So different forms of communication depending on what you need.

00:23:44 Daniel Chen
Right now we're mostly focused around.

00:23:49 Daniel Chen
Let's just describe the actual figure. As you move forward or as you get things in the Depending on where your audience exists, you might need an alternative caption text as well.

00:24:02 Daniel Chen
The other thing, because this is a somewhat research-related course, always be really clear about where there might be a limitation.

00:24:14 Daniel Chen
You don't want to hide away with fancy wording around, hey, this is what's happening, but you're writing and presenting it in a way where you're kind of.

00:24:25 Daniel Chen
What you're saying is true, but there's a giant caveat that you're not mentioning.

00:24:31 Daniel Chen
Be really upfront around those caveats.

00:24:34 Daniel Chen
We've been using NHANES. We've been using BMI as one of the main examples.

00:24:41 Daniel Chen
And again, everything that you work with is going to have some limitation.

00:24:46 Daniel Chen
The very easy one with BMI is it doesn't work with all bodies of people. So if you're looking at different subgroups of a population, BMI might not be the best marker for something. And athletes or people who are athletic are the first group of people that don't look at their BMI or their BMI is not going to say anything about their actual fitness because they're just going to weigh more.

00:25:11 Daniel Chen
So again.

00:25:13 Daniel Chen
There's always going to be a limitation. The limitation also affects when you're presenting this work, and if you're trying to generalize it to a larger population, the limitation is really going to factor in how much you can actually generalize your findings.

00:25:30 Daniel Chen
And again, we're mostly focused on a research component, but if it is data, do mention where that source is. Sometimes it might be really clear.

00:25:49 Daniel Chen
In some of my blog posts, data isn't really used, so I might not have a source note. From that last screenshot I gave

00:25:57 Daniel Chen
I actually just said, "Oh yeah, this is just from Karpathy's X post, right?" That was the source note.

00:26:06 Daniel Chen
The one thing I would say, especially if you're thinking a little bit more about scientific communication or communication in general

00:26:15 Daniel Chen
Especially in this world of AI and LLMs, and really social media, you want to also think about whatever you're presenting. If somebody were to just take a screenshot of your thing and put it on social media because they want to talk about it

00:26:31 Daniel Chen
Is there enough context in that screenshot just to say this is what's happening? Is there a limitation? Where did you get the data from? I'm sure you've seen some. Depending on your algorithm, occasionally I'll see the person who says here's this research paper, here's Figure One, and they're

00:26:47 Daniel Chen
Poorly green-screened over like the findings. They're just talking about it. That's fine, but you can see that's kind of how one form of scientific media communication is. And you want to make sure that your image, when it's screenshotted and when it's poorly or well green-screened over, all of the context is there. If I'm looking at an image, maybe it's really clear where the data is coming from. Maybe it's really clear what a limitation is, just so things don't get misconstrued as people are talking about things, or if it gets shared out of context.

00:27:20 Daniel Chen
So that's another thing that you might want to think about. Again, that comes with

00:27:23 Daniel Chen
An audience, but it's always a good idea to try to self contain.

00:27:28 Daniel Chen
Especially figures and findings that you have.

00:27:31 Daniel Chen
For some of you who are doing research

00:27:35 Daniel Chen
And you've read your fair share of research papers, or if you've done journal clubs and things like that, I will pretty much.

00:27:45 Daniel Chen
I'm pretty sure a lot of the ways these journal clubs go is they don't even read the paper; they just go straight to figure, whatever the item number one, if it's a figure or table. They're just going through the figures and tables because everything should

00:27:59 Daniel Chen
If you kind of know a little bit about the field, everything is going to be self-contained in those figures and captions and whatever is happening with a figure or table there. And then again, if you need a little bit more context, you find this is table one, and you're essentially looking in the text what references table one if you need a little bit more detail about what's happening. Most of the time

00:28:22 Daniel Chen
When you're talking through a paper with other people.

00:28:25 Daniel Chen
They're just going through the figures and captions. A lot of the prose text, even though you spend a lot of time on it, there's a pretty good chance that no one's reading that. But they are reading all of the prose text that you're writing around figures and captions.

00:28:37 Daniel Chen
Figures and tables, and outputs like that. You need to make sure that stuff is all self-contained.

00:28:51 Daniel Chen
Audience, again, this is going to be our audience right now. For the most part, it's going to be the general public. That's the context we're going to be writing in this particular class. There are other reasons why we're focusing on that way. One, not everyone here has probably worked with the NHANES dataset before, or whatever dataset you're using for your actual group project.

00:29:15 Daniel Chen
So you are essentially the general public for your own project. That's one reason why. The other reason is our way of forcing you to simplify things so you can easily describe it to other people. Because that kind of shows your understanding of something.

00:29:35 Daniel Chen
If you're new to a topic and you jump straight into all of the technical language and jargon

00:29:41 Daniel Chen
It's really hard to know if you're just using those words because you actually understand what's going on.

00:29:48 Daniel Chen
You're just using those words because that's what

00:29:51 Daniel Chen
That's what's being thrown at you. And sometimes, if you use the word incorrectly, that really shows that you probably don't know what's happening.

00:29:58 Daniel Chen
We're trying to force you to write things in a simpler manner for multiple other reasons. In this particular class, we are generally writing for the general public.

00:30:09 Daniel Chen
But there are things that you can learn from other types of writing. One of the things that I like to do when I'm writing, especially blog posts for the general public, is to write as if everyone is a policymaker or someone you treat like a high-level executive. You set things up so that you mention the most important findings first.

00:30:39 Daniel Chen
Right? I'm sure we've.

00:30:44 Daniel Chen
Found on the internet, our fair share of cooking recipes, and it's like why can't you just give me the cooking recipe and I have to deal with all of this stuff? They have a reason and that's for copyright reasons. They have to have enough text to claim copyright on things. So there's a reason why cooking recipes are like that. But if it was written where if you didn't actually care about copyright and this wasn't your actual job, the most important thing at the very top should probably be the actual recipe.

00:31:10 Daniel Chen
That's kind of how I write. My livelihood isn't based on me blogging, so I have different incentives to write the way I do. But again, the way I try to do things is just to put the most important things at the top. Put the most important findings at the top.

00:31:28 Daniel Chen
That also includes potential limitations, and you can write everything in detail afterwards.

00:31:42 Daniel Chen
What was I going to say? That's essentially the type of writing style that I've inherited.

00:31:49 Daniel Chen
So we are going to go through work together, sort of work on your own machine and we'll sort of like this will be.

00:32:04 Daniel Chen
No! Don't start over.

00:32:07 Daniel Chen
We are going to work through.

00:32:12 Daniel Chen
This set of examples together in our actual workspace

00:32:16 Daniel Chen
We are currently on assignment number eight this week.

00:32:26 Daniel Chen
We have an example file called the starter slides, and you are going to copy it.

00:32:36 Daniel Chen
Copy it into your submission folder.

00:32:40 Daniel Chen
This is the actual starting slide that we'll be working with in class today.

00:32:50 Daniel Chen
We are going to be working with a reveal. Js slide in Quarto, so here's the documentation for that.

00:32:58 Daniel Chen
And we've kind of talked a little bit about the YAML header at the top. If you haven't used it, some of the things are fairly straightforward. There's a title, maybe there's an author. That's roughly most of the stuff that we've been working with up until now. The format that I had set up is probably HTML, or typst, or PDF. And when you click on the render project, that is the format that's getting written.

00:33:29 Daniel Chen
To turn a Quarto document into a Reveal.js slide, all you need to do is change the format to Reveal.js. Now, when you render this particular document, it's going to render. The output is going to look like this type of slide deck output.

00:33:51 Daniel Chen
In terms of switching formats, one of the nice things about Quarto is that it's completely dictated by a line that says format colon something. Look for it, and you turn it into Reveal JS. The starter sample that we have.

00:34:07 Daniel Chen
It's still format reveal JS, but there's a couple of extra settings that we want to set. One of them is the slide number for true. This is one of the things that I've learned presenting to other people: always put a slide number into your slide decks. Whenever you're presenting or whenever I'm watching presentations, especially if it's a

00:34:34 Daniel Chen
Format for the presentation where I can ask questions afterwards

00:34:39 Daniel Chen
Or if I'm trying to take notes for myself

00:34:42 Daniel Chen
Having the slide numbers is really important because when I'm trying to ask you a question, I can literally say, 'Hey, can you go to slide whatever?' and I have a question around that slide.

00:34:52 Daniel Chen
It's really hard for me as the person trying to convey to you. It's like, "Hey, there is this slide with that pink circle on it," and even if you know what slide it is, you still don't know what slide number it is. So everyone's just scrolling and looking for the actual slide number. So put the slide number; it's really helpful. I forget.

00:35:13 Daniel Chen
I'm trying to think.

00:35:18 Daniel Chen
Yeah.

00:35:21 Daniel Chen
If you're using PowerPoint and a lot of the graphical

00:35:27 Daniel Chen
Even in Google Slides. Having slide numbers is really nice too because if someone can give you the slide number, like 43

00:35:33 Daniel Chen
You can literally if your slide is in full screen mode

00:35:37 Daniel Chen
You can literally just type 43 enter and it will jump you to slide 43. So if you're also thinking about how presenting the flow of a presentation

00:35:47 Daniel Chen
Having the slide numbers there is also really nice because then you're not just scrolling back and forth through a bunch of slides.

00:35:53 Daniel Chen
Which again people do. It's totally fair.

00:35:58 Daniel Chen
I'm sure you've almost gotten a bunch of flashes at your eyes that you don't necessarily appreciate all the time when people are sliding through slide decks like that. I would also say if you are ever giving extremely formal presentations, not that you need to do it for this particular class, but when I know this is the presentation of my life that I have to really nail and actually practice really well.

00:36:26 Daniel Chen
The other thing that I'll do is I'll have about what is it like six by seven.

00:36:34 Daniel Chen
I'll print out a small thumbnail of all of my slides, and then make sure that the slide number is listed on it. Just because sometimes when you're giving a presentation and you need to respond to an answer or a question from someone, you might know which slide you want to present. And you can use your thumbnail view, like oh yeah, it's slide number forty three. You can type forty three enter and it'll just jump you straight there. So slide number is really important. The other thing in this particular assignment is embed resources equals true.

00:37:06 Daniel Chen
This is important because when you are generating figures

00:37:11 Daniel Chen
Tables are a little bit different, but there are packages that give you really pretty tables.

00:37:17 Daniel Chen
And those tables are going to be they still come from code and you can use code to write a really pretty table

00:37:24 Daniel Chen
But it output still ends up being an image. And so embed resources a lot. What this is doing is all of the bits and pieces of code that make this toggle happen from this slide deck view. You might have a color palette.

00:37:44 Daniel Chen
All of those things are going to be stored in your one output file. That's what the embed resources are. The resources are going to be things like the actual font and the color palette that you're using.

00:37:57 Daniel Chen
It also includes if you are trying to report something and your code generates an image

00:38:03 Daniel Chen
It's also the image. All of that gets stored in the actual output file. In this particular case, it's a reveal. Js HTML file.

00:38:18 Daniel Chen
There's a couple of benefits of that. The main benefit is when you generate the slide deck from this, and it says embed resources equals true, you get one file back. So you can imagine if I had to give you a PowerPoint presentation.

00:38:33 Daniel Chen
And every time I gave you a PowerPoint presentation, it's really a zip file that you have to unzip because all the images in the presentation are in a separate folder that the presentation has to look up.

00:38:46 Daniel Chen
That's kind of annoying. It adds a lot of friction to things, and same idea when we're working with Reveal JS Quarto documents. Embedding the resources essentially says all those images and all those external resources are going to be saved into the file. I can essentially email you an HTML file. It's kind of weird. Just getting an HTML file and here's my slide deck. It's an HTML file, but when you open it in a browser, all of the stuff is in that particular file.

00:39:16 Daniel Chen
You don't have to worry about missing fonts or missing images or sending you all the images that come with my presentation. It's all in there.

00:39:27 Daniel Chen
The reason why this is also important is when we want to take our presentation and put it on GitHub so it gets served on the internet.

00:39:39 Daniel Chen
Embedding the resources is the easiest way where you can just tell GitHub, "Hey, everything in here is a website. It just so happens to be a website that behaves like a slide deck. Can you just put it on the internet?" Having the embedded resources here just makes life easier when your main goal is, "I have a presentation. It's already working as is. I just need it on the internet, not just emailed around."

00:40:06 Daniel Chen
That's also going to play a role in that.

00:40:09 Daniel Chen
This is one of the other things about Quarto. If we look at the official Quarto documentation

00:40:19 Daniel Chen
It is a scientific and technical publishing system.

00:40:23 Daniel Chen
And what that also means is you're probably doing some type of scientific work, which means that you need references to things, which means that Quarto can also support bibliographies or reference files.

00:40:34 Daniel Chen
This is an example of what a reference file looks like.

00:40:38 Daniel Chen
If you've ever used Zotero or heard of BibLaTeX, I don't know what other citation managers are used. I just use Zotero.

00:40:51 Daniel Chen
But if you use Zotero and you need to export out a bibliography, this is one of the plain text formats that bibliography information can get exported into. That is also really nice because as long as you know here's the list of authors. Here's the title, the year, the whatever.

00:41:11 Daniel Chen
This allows you to change the citation format on the fly. Depending on where you're trying to publish, they might say this needs to be an APA format citation, or this needs to be in Chicago citation format, or this needs to be an MLA format.

00:41:29 Daniel Chen
If you have the citation file itself.

00:41:33 Daniel Chen
All you need to tell Quarto is, given the citation format file, can you reformat the output such that it follows this standard? And that's all you need to do. Then your citations are all handled. So as long as this metadata file is correct and has everything you need, you don't have to worry about the output of things.

00:41:53 Daniel Chen
This ends up being, I would say

00:41:57 Daniel Chen
Talking to a couple of committee thesis reviewers when I was in grad school.

00:42:04 Daniel Chen
This is like one of the things that they would essentially delay your graduation or pass date because your citations are all wrong. One of the ways you can make sure they start nitpicking at it is if the format you give them is a Word document. They're more likely to say, 'Hey, you probably typed this by hand, which means you're gonna have a bunch of citation reference mistakes in here,' and so they're gonna pick at it. They just start. They have a red pen and they just start marking down where your citations are incorrect.

00:42:38 Daniel Chen
Versus when you give them the LaTeX PDF version of it, it's really clear that they don't need to worry about that because the citation format's all handled.

00:42:49 Daniel Chen
Quarto is really nice. It can do a lot of really cool things outside the context of this class.

00:42:54 Daniel Chen
We're just showing you all the little bits and pieces. References and citations in any research context is one of the things that you will get really frustrated because it's like this isn't even the point, right? So that gets handled really easily when you're using this type of system. The only time when things go wrong is if you actually didn't put a year in. If the value's not there, that is a problem. You should go fix it. But at least the formatting is correct, and the formatting is literally like you put two spaces after a period instead of one.

00:43:28 Daniel Chen
Or there's no period here, and there needs to be a period after the date, or it needs to be the first initial of the author, comma

00:43:36 Daniel Chen
Like the first initial of their first name, like that. That stuff is what the citation bibliography system is going to handle for you. Even things around how you're citing things in the document.

00:43:52 Daniel Chen
Sometimes it's a short code. Sometimes it's the last name of the author.

00:43:59 Daniel Chen
Et cetera. That all gets handled that way. So again, really nice thing about Quarto, and this is all kind of handled with just a YAML header at the very top.

00:44:11 Daniel Chen
I've been rambling for so long. I'm going to take a five-minute break.

00:44:16 Daniel Chen
You can also take a five-minute break, and then we'll talk more about the actual slides.

00:44:22 Daniel Chen
But if you haven't opened up your actual code space and copied the starter slides into your submission folder, because this is just what we will be working through today.

00:50:33 Daniel Chen
All right. Okay,

00:50:37 Daniel Chen
So we have our starter slides. Qmd. It is in the we've copied it from the assignment eight communications file into the submissions folder. Now it's here.

00:50:52 Daniel Chen
We have our YAML head at the very top. The most important thing right here is the format is going to say Reveal Js.

00:51:01 Daniel Chen
There's a link to a bibliography.

00:51:05 Daniel Chen
We've talked a little bit about working directories at the very beginning of class in terms of how to go and point to a data set from code.

00:51:15 Daniel Chen
The way we're reading this, as a small review, is that the dot means one folder up.

00:51:22 Daniel Chen
So if I'm in the submission folder, one folder up is going to be the communications folder. The assignments are in a communications folder.

00:51:30 Daniel Chen
And then another out is going to be assignments folder.

00:51:36 Daniel Chen
Sorry, hold on, I miscounted.

00:51:40 Daniel Chen
One folder up from the submissions folder, that's where we're currently in, is going to be the assignment eight communications folder.

00:51:48 Daniel Chen
One folder up from that is the assignments, and one folder up from that is the main project folder, and that is where the references bibliography file exists. So that's how we read where the file is. If you end up in a situation where it says bibliography file not found, it is some combination of these dots. The full file is in the wrong location in terms of where the files expect. So that's going to be a pretty big problem that you end up running into.

00:52:21 Daniel Chen
I'm getting this error message from the bibliography.

00:52:26 Daniel Chen
And Copilot might end up finding out, it is a relative pathing problem. But again, it's going to propose a solution. The solution might still work, but it's still again

00:52:37 Daniel Chen
As these solutions that are being proposed to you, and if they're working, you should still use it as a learning opportunity. You're just not actually typing in the parts to get it to work. But you should still be able to recognize what is happening and why.

00:52:59 Daniel Chen
So again, if things go wrong

00:53:03 Daniel Chen
You still have to know enough about what's happening to navigate your way out.

00:53:08 Daniel Chen
A lot of times, it is just copying the entire error message, but the error message sometimes does have a lot of context in terms of how to fix something.

00:53:18 Daniel Chen
Okay.

00:53:33 Daniel Chen
The way we render this is just like every other piece of our homework assignment.

00:53:41 Daniel Chen
We can say command shift P, and then look for Quarto and render.

00:53:49 Daniel Chen
There is a command called Quarto render document. We're going to render this document. I ran it during break, so there might be some time before this button pops up.

00:54:02 Daniel Chen
For the most part, we've been used to saying render to HTML, render to types for PDF. That's been probably the main ones, and most of the homework assignments had two of them located in the same format. So there was also a button that said render all.

00:54:20 Daniel Chen
Right now, the render says 'render to Reveal. Js,' and it's going to be format Reveal. Js. So that's what we're going to do.

00:54:27 Daniel Chen
It's essentially reading the YAML header at the very top and saying I'm going to hint you towards that type of export.

00:54:35 Daniel Chen
The terminal at the bottom is going to do its thing.

00:54:38 Daniel Chen
Essentially, the magic command is Quarto render. So when you tell VS Code, I want you to use Quarto to render a document

00:54:49 Daniel Chen
It's essentially typing in this command for you. So nothing stops you from manually typing in this command yourself to render the actual.

00:55:00 Daniel Chen
Report. If we look at what's happening in here, the command is called `quarto render`. This if we look at what's here. This like the files from the code space ecosystem, like the code space computer. This all the folders it needs to double click through to get to the starter slides Qmd. So if you look at like the little the last bits of the assignment, this looks like the actual folder structure that we're working with. So that's what's going on in that particular code. And then there's this --to reveal. Js right.

00:55:33 Daniel Chen
So there's this format right here, which is saying I want to force the output, the render output, to Reveal.js. That is what Quarto defines as the slide deck format. Compare that to --to PDF or --to typst or --to HTML.

00:55:52 Daniel Chen
One of the things that trips people up

00:55:55 Daniel Chen
Sometimes you'll, depending on what you want to do with Quarto, you'll hit this limitation as well.

00:56:01 Daniel Chen
The format is Reveal.js

00:56:05 Daniel Chen
But the actual file is still an HTML file. So even though it's an HTML file, it is very different from the HTML file output. This is the Reveal. Js output. It just so happens to be an HTML website-like thing.

00:56:24 Daniel Chen
I don't know if there's another good analogy other than the document that's HTML opens up in your browser. It's just the format of how it's getting rendered or the visual aspect of it is changing.

00:56:42 Daniel Chen
If we look at the file that gets rendered, it will show you right away what's different.

00:56:49 Daniel Chen
This is the slide deck view of the actual document. One of the things you notice right away is

00:56:57 Daniel Chen
This doesn't look like a linear document that you can scroll up and down, which is the type of output you've been used to this entire time. It literally does have slide numbers on the bottom right.

00:57:11 Daniel Chen
There's a little options menu, so you can actually see all of your slides if you want. You can click on tools. There's a speaker view. We'll cover bits and pieces of this as well. There's a slide overview mode which lets you scroll through all of your slides as well. These are all features of Reveal Js.

00:57:31 Daniel Chen
Even though the format output is HTML, it is like a different view of the same thing.

00:57:37 Daniel Chen
So in this, we're going to spend some time for you to fill this out

00:57:43 Daniel Chen
You're going to take one of your previous homework assignments and extract that particular image.

00:58:00 Daniel Chen
Before I say that

00:58:07 Daniel Chen
You're going to look at one of the images from your previous homework assignments.

00:58:15 Daniel Chen
And you're going to walk through the questions that we're asking. What is the audience? What is the question? Why does this particular thing matter? Here's the evidence where you'll pull from your prior.

00:58:29 Daniel Chen
From your prior homework assignment, and then there is the note on a little where the thing is coming from. You can see that we do have a little code here for the bibliography, and we'll talk more about that in the second part of class. But you'll see the way it shows up is this right here as a little link. This is part of the bibliography citation. It is the author and year for the default view of this, and you can see when it hovers over

00:59:01 Daniel Chen
This is the actual citation piece that's coming from it.

00:59:04 Daniel Chen
In the raw code, I didn't have to type all of that. It is referencing the bibliography file, and that's how it knows to insert that all in there. So that's one of the nice things that's happening with bibliography files. You can also do this for your normal document exports as well.

00:59:22 Daniel Chen
And then the last thing is from that same image you've done in the past, talk about the actual limitation.

00:59:29 Daniel Chen
That might happen, and fill out this particular slide deck, and render this actual deck. So I will take five to ten minutes. We'll see if this is rendering for people and if things are working, and then we'll work through how to create more slides and how to get more pieces of information in here.

01:01:01 Daniel Chen
It has to be.

01:02:35 Daniel Chen
Sure.

01:02:41 Daniel Chen
Is yours the group two and five that like all hang together?

01:02:47 Daniel Chen
It's funny because there's always a different permutation of your group in class. I don't think I've ever been able to talk to you in person that much. I would say that's okay. It's not the worst thing yet. It's annoying that if you just do it, it's fine.

01:03:09 Daniel Chen
I would say when you do it

01:03:11 Daniel Chen
Make sure that everyone else knows where the like that's where the project is at. Because I know like there was a lot of confusion on like whose project are we?

01:03:22 Daniel Chen
So I know there was confusion around whose project we are actually working on now.

01:03:27 Daniel Chen
So when you submit it, treat that as where our work is. And then I think that'll help. You can just submit it as well. Can you and can you do the TA thing?

01:03:42 Daniel Chen
So when you submit it, can you message me on the TA?

01:03:47 Daniel Chen
You can do it through Canvas.

01:03:49 Daniel Chen
Just so we know to go back and look.

01:03:51 Daniel Chen
Alright. Because otherwise, we're

01:03:59 Daniel Chen
Oh

01:04:04 Daniel Chen
Right.

01:04:05 Daniel Chen
Can you add?

01:04:11 Daniel Chen
Yeah.

01:04:14 Daniel Chen
That's fine.

01:04:16 Daniel Chen
There's like a dip. Like I said

01:04:18 Daniel Chen
The four two never in sync. We're gonna sync time.

01:04:22 Daniel Chen
So it's really hard to be like, can you just add that number? That's fine.

01:04:37 Daniel Chen
But can you still do the work?

01:04:39 Daniel Chen
You can still do them.

01:04:42 Speaker 2
I only have our old groups

01:04:48 Speaker 2
And then the one that I did not.

01:04:52 Daniel Chen
Okay,

01:04:58 Daniel Chen
Cool. And then whatever that is, we'll just treat that as the

01:05:03 Daniel Chen
That's the final product.

01:05:07 Daniel Chen
It's fine. I thought just when you have it submitted, messaging the TAs.

01:05:28 Daniel Chen
Um.

01:05:34 Daniel Chen
Like the slides. Yes.

01:05:39 Daniel Chen
The other thing is if it's problems from the generated file.

01:05:53 Daniel Chen
Just ignore it. There's almost nothing you can do to fix it because everything comes from here.

01:05:59 Daniel Chen
And then the other things that show up here is like sometimes I have a spell checker installed, and then it'll just be I don't know what kind of person is like. That's because it's not over, right? A lot of times those people

01:06:13 Daniel Chen
Don't.

01:06:20 Daniel Chen
Question.

01:06:27 Daniel Chen
We'll talk about the new.

01:06:38 Daniel Chen
For now, yes. For now, just write it. I'll talk.

01:06:42 Daniel Chen
I'll talk about how to insert it right after.

01:06:47 Daniel Chen
As long as you know the wording, it's a good thing.

01:07:10 Daniel Chen
It's a hundred times as small, but because the screen is small.

01:07:13 Speaker 2
Huh. Pretty much.

01:07:36 Daniel Chen
When the assumption is that they just assume everyone's using.

01:07:40 Daniel Chen
It's not like you're losing points for losing it.

01:07:42 Speaker 2
But you can put down a center slide.

01:07:48 Daniel Chen
And I'll and I will talk about like slides. But. So for the most part

01:07:55 Speaker 2
It's really just like most people feel this way now.

01:08:03 Daniel Chen
Some things are like if I expect AI to be like that, you use being upfront about it is just like yeah that's fine. Versus

01:08:13 Daniel Chen
Did you really like even if it's like this is really simple. Did you really like? So I think these days everyone is just navigating from a point of like we're all using it. I'm just gonna tell you where I use this, and that usually just yeah. And a lot of this stuff is like help me with the code, but then it's still your brain figuring out the variables or it's.

01:08:38 Daniel Chen
I have it. I use AI to copy edit and fix typos. If there are typos, I think that's right. As long as it's like that, that's the whole point. Just write it somewhere. It's almost expected. It's almost like if you don't have it, you clearly use it. I don't believe you.

01:08:58 Daniel Chen
So I think that's just a little bit.

01:09:03 Daniel Chen
Again, this course because it's in the school of poetry

01:09:08 Daniel Chen
And so it's like the first thing you talk about are your conflicts of interest disclosure. Do you own stock anywhere?

01:09:18 Daniel Chen
Even if the answer is no

01:09:20 Daniel Chen
You'll hear people when they're presenting. I don't have any conflicts of disclosure. I don't know if you've been at department meetings, but they'll say that even if it's no. Because it's just part of the things you have to say. And I think this is just part of the things you have to say.

01:09:49 Daniel Chen
Cool. So

01:09:52 Daniel Chen
Where am I?

01:09:59 Speaker 2
Okay. All right.

01:10:06 Daniel Chen
I think I'm going to need a figure that I don't have.

01:10:11 Daniel Chen
Um.

01:10:43 Daniel Chen
Okay.

01:10:44 Daniel Chen
A couple of things around Quarto slides and things like that.

01:10:51 Daniel Chen
One of the things that we have in here is where it is.

01:10:56 Daniel Chen
Insert one figure or table from prior work. So what you should have is somewhere there is a figure that already exists in this actual repository. I realize that I didn't actually do any of the homework

01:11:15 Daniel Chen
I don't have a figure right now. But there's a couple things we need to be able to do. We need to be able to write Quarto formatting to insert an image.

01:11:28 Daniel Chen
First thing you have to know the actual image path.

01:11:31 Daniel Chen
One of the things that

01:11:35 Daniel Chen
If you ever need a here's a kind of fun trick

01:11:39 Daniel Chen
If you ever need a placeholder image

01:11:41 Daniel Chen
And you know the dimensions of something like

01:11:44 Daniel Chen
Especially when you're trying to figure out

01:11:49 Daniel Chen
Things that are on a website. One of the places I like to go to is if you go to placekitten.com.

01:12:02 Daniel Chen
And then you know the two dimensions of the file image that you want, like 200 by 300

01:12:09 Daniel Chen
It'll give you a 200 by 300 dimensioned image. So this is if I need one that's more like the shape of a slide deck.

01:12:19 Daniel Chen
Which is 300 by 200. Here's a 300 by 200 image. I'm going to use that.

01:12:25 Daniel Chen
First thing you need to do or know is where your image is.

01:12:32 Daniel Chen
A couple of ways you can do it in this particular homework assignment.

01:12:37 Daniel Chen
If you could, right-click a particular file and you'll see there's copy relative path or copy path.

01:12:46 Daniel Chen
You can copy the path.

01:12:48 Daniel Chen
And you can copy the path of a file.

01:12:59 Daniel Chen
And that is the full location to the actual file. That's one way you can do it.

01:13:06 Daniel Chen
If you're trying to get this to render the same way that we call the bibliography, you are probably going to need to replace the beginning of the path with how many folders you need to go up and which folders you need to go down.

01:13:29 Daniel Chen
So if I'm trying to get to this assignment six project, the starting point is going to be this submissions folder. I'm going to go one folder up to the assignment eight coms folder.

01:13:47 Daniel Chen
And then one more folder up to the assignments folder, which is there. And then from the assignments folder, I'm going back down to the assignment six folder, and then to that particular note. So you can talk to and find your images using the full path, which might be easier.

01:14:09 Daniel Chen
Or you can use this relative path.

01:14:12 Daniel Chen
I'm saying it that way because if you copy the relative path directly from the sidebar menu, it's the relative path from where the actual project folder is, not where the actual slide deck is. So you can get away. It's still the same information, just presented in a slightly different way. So that's one way you can get the image if it's all in the same repository.

01:14:43 Daniel Chen
The other way, the reason why I'm giving you this URL way, is we've been talking about adding, committing, and pushing all of your work up to GitHub. You have to have that for us to look at your homework assignment.

01:15:06 Daniel Chen
Health data science.

01:15:18 Daniel Chen
What that means is if you go to the actual GitHub view of it, you should be able to find that particular image. So if we go to assets, go to images

01:15:29 Daniel Chen
And we go to data one, here's an actual image from. That's already in the actual repository.

01:15:38 Daniel Chen
So you can actually link or find a link to this image if you look at it. There's a download file where you can download the image, but if you right click it, there is usually a

01:15:51 Daniel Chen
Oh

01:15:59 Daniel Chen
Where is that? That's weird.

01:16:04 Daniel Chen
That's different.

01:16:07 Daniel Chen
Where is my copy button?

01:16:10 Daniel Chen
Okay.

01:16:12 Daniel Chen
So if you right-click the actual image, you can get copy image address, and this is the URL to that particular image.

01:16:20 Daniel Chen
Here's the actual image directly in its web form.

01:16:25 Daniel Chen
So you can also use that in place of one of your other ways of referring to a particular image.

01:16:34 Daniel Chen
So these are all different ways you can get to a link for an image. So that also means if it's a table, you can save the table out as an image. The way we can sort of do this in markdown mode, you can either ask Copilot itself, or in regular markdown text, it is going to look like.

01:16:57 Daniel Chen
Believe it is this. So it's exclamation.

01:17:04 Daniel Chen
Open close square bracket and then

01:17:07 Daniel Chen
Round parentheses and then the link to the URL. That will take that particular URL and then treat it as an image. And this part right here, this exclamation mark, is the markdown way of saying here's the actual. It's not just a link. It is going to be an image. And so that's how images work in

01:17:28 Daniel Chen
In its easiest form, that is how images work in markdown notes. So if I were to go and render this document now into Reveal Js.

01:17:36 Speaker 2
I should.

01:17:52 Daniel Chen
If this all worked out correctly.

01:17:56 Daniel Chen
Oh no! Why is that broken?

01:18:02 Daniel Chen
Why are you broken?

01:18:25 Daniel Chen
Why did it add PNG? What happened?

01:18:34 Daniel Chen
We're going to copy image address

01:18:37 Daniel Chen
And put this right there.

01:18:43 Daniel Chen
This might just be because I'm using.

01:18:54 Daniel Chen
This is just a bad example because it's trying to put in a PNG at the end. That's why it's not working.

01:19:03 Daniel Chen
Let's do it for this one then—the actual one that exists.

01:19:44 Daniel Chen
At that, hold on. Give me one second.

01:19:54 Daniel Chen
This does exist, right?

01:19:57 Daniel Chen
That's not. Sorry. There we go. If.

01:20:13 Daniel Chen
If you end up copying the image going to the image

01:20:18 Daniel Chen
And then copying the image address from there

01:20:21 Daniel Chen
You should end up with a link that ends in .png. That's how you would do it.

01:20:26 Daniel Chen
The I don't know why, but it used to be if you right clicked, or maybe it's my browser. If you right click the download file, there should be like a copy image or copy URL location. That's what I was actually looking for.

01:20:41 Daniel Chen
So at the end of the day, you're looking for the actual URL to the image that you can pull out if your image is already saved and pushed up to GitHub.

01:20:51 Daniel Chen
So that is what I've been trying to do.

01:21:01 Daniel Chen
Let's see if that worked. I'm hoping this works now.

01:21:09 Daniel Chen
No.

01:21:12 Daniel Chen
Is that working for anyone else?

01:21:14 Daniel Chen
Has the images? Do you get a broken link, or are you getting one?

01:21:19 Daniel Chen
I'm going to do it this way. Can you fix my image to show up when we're rendering?

01:21:44 Daniel Chen
Why are you?

01:21:47 Daniel Chen
What's happening?

01:21:47 Speaker 2
Why are you not sending?

01:22:18 Daniel Chen
Why are you not sending?

01:22:20 Daniel Chen
Just no one.

01:22:32 Daniel Chen
Copilot

01:22:35 Daniel Chen
Local.

01:22:56 Speaker 2
Is the copilot thing broken for other people as well?

01:23:09 Daniel Chen
Or is it just me?

01:23:12 Daniel Chen
Are you able to show the image online?

01:23:20 Daniel Chen
There we go. Is that working? I don't know what I did.

01:23:28 Daniel Chen
I don't know what I did to get that working.

01:23:42 Daniel Chen
That's just me being.

01:24:02 Daniel Chen
Yes. Go and do that.

01:24:06 Daniel Chen
Never mind.

01:24:16 Daniel Chen
This might be because Copilot doesn't have access to the internet. Is that what you're trying to say? I think that's what it's trying to say.

01:24:27 Daniel Chen
But.

01:24:33 Daniel Chen
Yeah.

01:24:37 Daniel Chen
We'll treat this as a teaching-learning moment as we go. So what's happening? I'm trying to say here's an actual image.

01:24:47 Daniel Chen
Can you actually get that to work?

01:24:49 Daniel Chen
I totally forgot that this was a thing.

01:24:56 Daniel Chen
You're good because I'm trying to figure out why something's not working. Do your thing.

01:25:03 Speaker 3
Long time no see. I hope you guys missed me.

01:25:07 Speaker 3
We'll just do a nice upbeat movement break today.

01:25:12 Speaker 3
Not going to be too crazy.

01:25:14 Speaker 3
If you guys can join me standing, that would be great, and we'll get started.

01:25:21 Speaker 2
What? We're just going to start with some shoulder circles.

01:25:28 Speaker 3
So you're just bringing your shoulders up to your ears, back, and then down.

01:25:34 Speaker 3
Really exaggerate this movement. Kind of max out your range of motion.

01:25:41 Speaker 2
Make sure to keep breathing while you are doing this.

01:25:49 Speaker 3
We're going to switch directions now.

01:25:50 Speaker 2
Whichever direction you are doing, do the other.

01:26:05 Speaker 2
Oh.

01:26:07 Speaker 3
We're going to move into some twists. You're just going to side.

01:26:10 Speaker 2
Start with your arms close to your body.

01:26:14 Speaker 3
And then we're slowly moving, just relaxing your arms and letting them take your side.

01:26:19 Speaker 2
Going to reach up. Breathe in. Breathe out.

01:26:35 Speaker 3
Grab the wrist and pull it over.

01:26:37 Speaker 2
Come back to the middle.

01:26:43 Speaker 3
Grab the other wrist.

01:26:45 Speaker 3
Over to the other side.

01:26:48 Speaker 3
We're gonna go back to the first side. Grab that wrist, pull over. But this time we're adding a step back. The side of your body that we're stretching is going to be the side that you step back with. This is just going to help get deeper into your hip flexors.

01:27:04 Speaker 3
Switch sides

01:27:10 Speaker 3
Other wrist, and then other foot.

01:27:11 Speaker 2
We need that one more time for a side.

01:27:17 Speaker 3
Back to the first one.

01:27:19 Speaker 3
Step back. Try to see if you can get a little bit deeper stretch this time.

01:27:25 Speaker 2
And switch over. We're just going to do some arm swings.

01:27:33 Speaker 3
So you're reaching up and then try throwing your hands down on your shoulders. This is going to help with the full body blood flow here.

01:27:46 Speaker 3
When you throw down, you can bend your legs a little bit.

01:27:49 Daniel Chen
Do a little bit of a squat.

01:27:55 Speaker 3
You go back to just standing here. You're going to cross your hands behind your back and try to push. Your hands down. This is just getting your front body and shoulders open.

01:28:08 Speaker 2
Your chest.

01:28:12 Speaker 3
I did bench yesterday. I don't know if you guys go to the gym and that was like my first time in maybe months ever benching.

01:28:21 Daniel Chen
Oh no!

01:28:21 Speaker 3
Chest is so sore. It's crazy when you go back to bench because you have a while and you're like, wow.

01:28:28 Speaker 3
This one's feeling good for me right now.

01:28:34 Speaker 3
We're going back to our neck here. Working a little bit more on our neck. Just letting our hand rest on our ear. You don't have to do this. You can just let gravity pull your head down. But I like to get a little bit deeper stretch. And then the other hand is just coming behind and resting on your lower back.

01:28:56 Speaker 3
This is going to help get more into your trap.

01:28:58 Speaker 2
Add a little bit of movement.

01:29:02 Speaker 3
So you're just going to look up and down while you're in this position. This is a very small movement. It's just helping stretch all sides of your neck.

01:29:15 Speaker 3
Switch to the other side.

01:29:20 Speaker 3
Make sure to take deep breaths while you're doing this.

01:29:23 Speaker 3
And again, add movement if you'd like. Just looking up and down.

01:29:36 Speaker 3
Just shake out those wrists, shake out the leg.

01:29:39 Speaker 2
Other leg

01:29:40 Speaker 2
And done.

01:29:43 Speaker 3
Thank you, guys. See you next week.

01:29:46 Daniel Chen
Thank you. I think I figured it out. So I think that was perfect timing.

01:29:58 Daniel Chen
Cool. I don't know why things were working. Clearly, you saw that let's go. It didn't change anything. I'm guessing my actual guess. Now that I'm thinking about it, I forgot to close the actual document when I tried to open it after I rendered, so it wasn't actually opening up a new copy, and that's why the image wasn't showing up. This is how you end up referring to an image. This is to make sure you're getting the actual full URL to the image.

01:30:30 Daniel Chen
Typically, that means the final extension ends with the actual image in it.

01:30:37 Daniel Chen
The other way, what I ended up also doing was I downloaded that same image, I put it on the beginning of the project, and what you can also do there is using a combination of dot slashes to render the actual document.

01:30:55 Daniel Chen
And moment of truth that this also works.

01:31:03 Daniel Chen
You can also refer to an image that is not in that particular folder. The sort of the magical part of what makes this work is again from the very first week or second week you have to know where is the file starting point.

01:31:20 Daniel Chen
When Quarto renders individual files, it believes the starting point where it starts to look for files is the folder where that file actually is. You can see here, I'm going into the submissions folder, then one folder up into the coms folder, and then another folder up into assignments. Another folder up into the main project, and then from the main project, I see nhis1.png.

01:31:48 Daniel Chen
So that's how I can.

01:31:57 Daniel Chen
That's how you can insert an image into your actual presentation.

01:32:08 Daniel Chen
The other thing that we talked about was figure captions. If you're not doing really crazy or more complicated captions, you can say this is the caption for the figure in the little square bracket part of the notation.

01:32:26 Daniel Chen
Figure.

01:32:31 Daniel Chen
Figure I

01:32:35 Daniel Chen
In the slide. Sure, I'll take your suggestion. So again, what we can do is close the existing file, re-render it. Wait for all this to go through. When you click on that piece, reopen the slide deck.

01:32:55 Daniel Chen
You should have the actual caption for the slide deck being written. So that's essentially the main pieces around working with images when you're working with Quarto documents.

01:33:12 Daniel Chen
You can use the simpler Markdown format to insert an image. You can also talk to Claude or Chat GPT or Copilot on the side. Say, I want to insert the image. Here's the actual image.

01:33:26 Daniel Chen
There's a chance that you might have to say please use the starter slides QMD as the working directory or the starting point when you're trying to refer to an image outside of the current folder.

01:33:42 Daniel Chen
The other thing that I want to talk through is a couple of other features around Quarto itself.

01:33:51 Daniel Chen
So another thing that you might need in this particular homework assignment and also for the final project is limitations and next steps. You have limitations, that's okay. But then let's say that because of all the text that you have here

01:34:11 Daniel Chen
What happens if it's too much like text and it's sort of overflowing the actual slide deck?

01:34:17 Daniel Chen
Like I said when we first talked about Quarto

01:34:22 Daniel Chen
You can add in the Main header for the slide. You can add this curly brace dot smaller, and when you go and render this particular slide deck

01:34:38 Daniel Chen
What this will do is for the text in that one particular slide

01:34:46 Daniel Chen
It will.

01:34:47 Daniel Chen
I think it's like it'll take eighty percent of the actual text. You can see the text here is slightly larger. And when I use the dot smaller, it's a little bit smaller. There is a way to change it all the way up here, where all of the text is on the smaller side. Sometimes I do that a lot when I'm presenting a lot of code-based things because code just takes up a lot of space. But for the most part, you want to try not to use smaller if you can help it, because I've seen it when I've presented in larger rooms.

01:35:18 Daniel Chen
Especially when.

01:35:19 Daniel Chen
If you're sitting in the back looking here, a slide deck that's using dot smaller does end up looking a little bit smaller. So you do want to try to avoid this if you can help it, but sometimes you just can't help it. There is a way to very quickly turn your slides' font just a little bit smaller.

01:35:38 Daniel Chen
If you need to go further than that, then yes, I would end up relying on Copilot to be like, hey, can you help me write the CSS code or HTML code to make the font a little bit smaller than this? That's a rare instance where I end up doing that, mostly because what the Quarto team has done is they try to set like fairly reasonable defaults. So if you end up needing text that's smaller than the smaller text, you really do end up in this world where when you're presenting

01:36:09 Daniel Chen
It's probably not going to be viewable for the people that you're presenting to, even though it looks totally fine on your laptop. You're so close to your laptop screen. They do try to find good, reasonable defaults.

01:36:21 Daniel Chen
Like, actual presentations.

01:36:23 Daniel Chen
I can even tell when I'm looking at the reference monitor in the back. My current setup right now is not big enough because I can't read any of that from where I'm at, looking at the reference monitor in the back. So you do want to make sure that smaller is actually smaller. And if we look here, I can kind of make that out. But then when it gets there

01:36:43 Daniel Chen
You can see the text is smaller and it is slightly harder to read compared to something that's right here.

01:36:50 Daniel Chen
And again, there it is exaggerated because it's also smaller on the screen. But this really is like the smallest limit that you should think about presenting.

01:37:02 Daniel Chen
The other part that you maybe have noticed or maybe you haven't. How do you go and create a new slide? The way you create a new slide is using two hashes. So what markdown

01:37:18 Daniel Chen
What Quarto is doing is using the two hashes, which is what Markdown calls an H two header. The H one header is this big one; that's the title, and then the second header is in a size two font. That is how Quarto is separating out the individual slides from one another. You don't have to go and there's no button that says create a new slide. All you're doing is writing two hashes, and then it's going to go and create that slide deck for you.

01:37:49 Daniel Chen
Create a new slide for you. Here I'm using two hashes. If I were to go and render this document to reveal.

01:37:58 Daniel Chen
It's going to create a new slide for just the AI usage.

01:38:07 Daniel Chen
So now I have a whole slide on AI usage. Here's the limitation step. Here's the evidence step. I've just created a new slide.

01:38:14 Daniel Chen
Doing it that way.

01:38:16 Daniel Chen
Again, one of the really cool things about Quarto is if I go and render the document, you can see I have all these other options if I wanted to. So if I wanted to, I can create the regular HTML file. This is not a Reveal.js HTML file. This is the normal one that you've been submitting your homework to.

01:38:36 Daniel Chen
And this, if I kind of make this a little bigger, I think I get the yeah. If I wanted to, here is the actual normal report, and you can see what was the H2 header. This is the H2 header for that. And so one of the nice things around Quarto is like yes, you do have this system where could I make a slide deck

01:38:57 Daniel Chen
And also a regular normal deck for the same set of materials? The answer is yes, you totally could do that.

01:39:05 Daniel Chen
Your mileage will vary.

01:39:07 Daniel Chen
Slide decks and normal documents are the way you present them to a totally different audience. So it's not necessarily like I have this entire chapter with H2 headers. I can very easily turn it into a slide deck. That's probably not the case. So if you think about how I'll just use one of my other textbooks.

01:39:35 Daniel Chen
So you can see, each one of these is essentially another H two header, another header. But all of this, from two point one, this all under one H two header, and this an H three header. This not all of this stuff is going to fit in the slide deck. So again, think about the format that you're presenting things in. They're not all going to fit. They're not all going to serve the same purpose.

01:40:02 Daniel Chen
But if you wanted like almost a print PDF view of your slide deck, Reveal JS does have a print PDF view of it. But if you just need the linear view, because sometimes you depend on how you're taking notes. I know sometimes students like to import things into OneNote, and you just want one giant note for something.

01:40:29 Daniel Chen
If you're taking your own notes

01:40:31 Daniel Chen
This is something that can

01:40:33 Daniel Chen
Flow through different formats.

01:40:35 Daniel Chen
Likewise, you can convert this into the types PDF, and this will generate the PDF view of the normal document, not the slide deck view. So now, if I look at this, this is the actual PDF view of the same thing. And again, that's all coming from something that we've already touched upon. The only thing that's different now is we're changing the format type.

01:41:05 Daniel Chen
Back to reveal JS.

01:41:16 Daniel Chen
When you're presenting, I'll just do a little quick thing about markdown extras.

01:41:23 Daniel Chen
So I'll have another slide deck for just markdown extras.

01:41:27 Daniel Chen
This is a bullet

01:41:29 Daniel Chen
So you can use dashes. You can also use stars. I use a dash because that's how I

01:41:35 Daniel Chen
Type my normal notes.

01:41:37 Daniel Chen
So here's another bullet, and then you can also indent your bullets. This is an indented bullet, and then you can also number things.

01:41:48 Daniel Chen
Number two.

01:41:50 Daniel Chen
The fun thing about

01:41:54 Daniel Chen
Even though I said five

01:41:57 Daniel Chen
The nice thing about Markdown is it will renumber the numbers as you go.

01:42:04 Daniel Chen
In its normal raw form, this is kind of annoying to look at.

01:42:08 Daniel Chen
Do I renumber things? I do totally renumber things. I don't leave it like that. But when you're quickly just looking and moving things around, you don't have to. You can just copy and paste or cut and paste.

01:42:20 Daniel Chen
Cut and paste different pieces, and you'll get the.

01:42:28 Daniel Chen
Why is that showing up? What is happening here?

01:42:40 Daniel Chen
I know what's happening.

01:42:45 Speaker 2
That's why. Hold on

01:42:57 Daniel Chen
Give me one second.

01:43:06 Daniel Chen
You can have bullet points. You can have indented bullet points, and you can see the numbering went one, two, three, even though the actual number said five.

01:43:16 Daniel Chen
So that's bullets. What ended up happening is, if you end up using a bibliography, what ends up happening, even in the normal documentation mode, is it will print out the proper bibliography format of everything that you've used. I've only got one entry, but if I had ten entries and only used one, I believe the default option is only to list the citations that you've actually used. There is another format that says force add all of the citations.

01:43:48 Daniel Chen
But what that also means is you probably do need its own dedicated slide at the very end, just so you get all the references concatenated towards the bottom. That's why I ended up creating another slide that's just pretty much empty because this is putting in the actual reference.

01:44:07 Daniel Chen
That's happening at the bottom here, and it's part of the Quarto rendering system. Oh, you're using bibliography. If you're using references, typically that also means you want to show off your references, so that gets dumped in at the very end of your presentation. So that's something that also ends up happening.

01:44:24 Daniel Chen
The other thing, when you are looking at the slide deck, I always click the little hamburger menu at the bottom left-hand corner.

01:44:34 Daniel Chen
And again, you can have a quick overview of all of your slides. If you have multiple headers, make good use of that.

01:44:43 Daniel Chen
You can look at the tools, and I don't think this is going to work here. But there is a PDF export mode, and what this is going to do, and I hope this works here.

01:44:57 Daniel Chen
If it doesn't, I have another way to figure that out.

01:45:03 Daniel Chen
Okay.

01:45:05 Daniel Chen
That's not going to work in here.

01:45:08 Daniel Chen
If you were to download this particular file

01:45:11 Daniel Chen
So if I download this particular file and I put it in my downloads folder.

01:45:24 Daniel Chen
You can go into the PDF export mode, and what this will do is turn each slide into a PDF. When you enter a special mode, when you try to print it, you can print to a PDF, and it'll actually be slide by slide.

01:45:41 Daniel Chen
So I know one of the stats instructors. That's essentially what he does. He has Quarto slides that he has to export into a PDF this way, so the students actually get a PDF view of the presentation.

01:45:52 Daniel Chen
There are pluses and minuses of that. One of the things that

01:45:57 Daniel Chen
You might want to think about if you end up trying to have more interactivity in your slide deck. Sometimes you can have drop boxes or a scrollable map.

01:46:10 Daniel Chen
Those types of visualizations only work in HTML mode. A PDF is a static document. You can't have an interactive image in a PDF. That's also why you'll see a lot of

01:46:23 Daniel Chen
I want to say, if you attend a lot of external data science talks, a lot of the presentations will probably be in some type of

01:46:32 Daniel Chen
Reveal.js HTML slide, or maybe they're using Keynote for all of the fancy anim like slide animations, but they're probably doing something in an HTML slide deck only because they want to show you an interactive visualization and HTML formats.

01:46:51 Daniel Chen
Essentially, it's a browser, so it can run all of those interactive pieces. That's the benefit of why a lot of people in the data science presentation space end up using this type of slide deck format.

01:47:05 Daniel Chen
The other thing you can do is one last thing before we show you other bits. You can actually have speaker notes.

01:47:19 Daniel Chen
Over time, I've sort of gotten used to writing my slide decks where I have the minimum amount of text and sometimes I'll bold text and I'll use the slide itself as my own set of speaker notes. This is the word I need to say so I can tie it to the next topic. I know that's not always the case for everybody. Some of you do need all of your notes available to you. Sometimes you end up writing the entire script, and so you want to be able to read off of your script.

01:47:50 Daniel Chen
And so yes, you totally have a format within Quarto and Reveal.js to have your own set of speaker notes.

01:48:00 Daniel Chen
The way that works is you have to provide a section in a slide. How do we know what is a slide? A slide is designated by this double hash.

01:48:12 Daniel Chen
So in a slide if you use this three colon notation

01:48:17 Daniel Chen
And you give it a special section called notes, everything in between those three colons.

01:48:27 Daniel Chen
Stop that. This is why I don't like copilot.

01:48:34 Daniel Chen
It's like the worst for teaching because it just does it for you.

01:48:40 Daniel Chen
This, if you know your way around. Any HTML CSS lingo. This is the markdown notation for a.

01:48:47 Speaker 2
I believe it's a div.

01:48:52 Daniel Chen
It's a div. I believe this is a div.

01:48:57 Daniel Chen
This is a div for a class called notes. I think that is the actual technical thing of what's happening. As far as you're concerned, it's three colons and then a curly brace, and then there's a special section or special type of text that we're going to put in here.

01:49:13 Daniel Chen
For a notes section, and then this is going to be your notes that you provide.

01:49:18 Daniel Chen
What does this look like when you try to render this? I don't think it'll work in Copilot, so you're probably going to have to download it, which is fine. This is the last thing I want to talk about.

01:49:28 Daniel Chen
When you go and render it, you'll notice that on the evidence slide, I have this section called notes. If I go and look at it on the evidence slide.

01:49:41 Daniel Chen
You don't actually see the notes text below here, and you might actually say, "Oh, it's because I might have too much text there."

01:49:54 Daniel Chen
We can put it here.

01:49:55 Daniel Chen
And if we were to go and render it

01:49:58 Daniel Chen
The note section doesn't actually show up when it gets rendered, and that makes sense. That's kind of the behavior you want. It would be pretty bad if you.

01:50:08 Daniel Chen
" Were to go and type your own notes, and then now you can't see. Now everyone sees it.

01:50:13 Daniel Chen
So there is a way to look at it. If I don't think this works either, you might have to download it. But there is a speaker view of how this works.

01:50:25 Daniel Chen
The magic of this portion right here, this embed resources.

01:50:30 Daniel Chen
When I create this HTML file, that is this Reveal JS presentation.

01:50:36 Daniel Chen
All of the bits, like all of essentially the code and really the JavaScript library that makes the Reveal. Js presentation, that's all contained in this one HTML file. So that's why when I go and download it

01:50:51 Daniel Chen
It's one file.

01:50:53 Daniel Chen
So that's nice. When I go and share things, it's nice to share one particular file.

01:50:58 Daniel Chen
And when I open it, all of the images are self-contained and you can see. You can try it on your own.

01:51:06 Daniel Chen
You can try it on your own. If you take out, if you delete that line that says embed resources, you'll get another folder, and all of the images and all of the bits and pieces are going to go in there. And then, if you try to download just the HTML file, I don't even think you'll get this view. I think you just get a very basic internet webpage with no styling whatsoever. Because it's not embedded into the HTML file, so the benefit of embed resources is one file. I can literally email this to you.

01:51:37 Daniel Chen
And you can go and open it.

01:51:40 Daniel Chen
But what that also means is you can click the hamburger menu and you can click on speaker view.

01:51:46 Daniel Chen
Or hit the letter S.

01:51:49 Daniel Chen
You can see the speaker view. The shortcut was S. I guess it's not opening, but I can hit the letter S because that's a keyboard shortcut. And then you get this little menu that shows up, and this is your speaker view. So if you're ever in a presentation like I am right now, where I have two monitors, you'll probably see someone open up speaker view. They move it over to the side, and then yes

01:52:13 Daniel Chen
I never start the timer when I'm actually supposed to start. You at least get a clock, which is useful when you're presenting.

01:52:21 Daniel Chen
You get a one-to-one reference for what's presented to what's there.

01:52:25 Daniel Chen
And then you have a section down here for your actual notes

01:52:29 Daniel Chen
And if you need a different layout because sometimes your notes are bigger or smaller

01:52:36 Daniel Chen
There is a small place where you can present. I usually end up using this format because sometimes it is useful to know what slide is coming next. Although at the same time, I've gotten used to essentially playing slide roulette where I just hit next, and because you wrote the slide deck, hopefully you know what's happening.

01:52:55 Daniel Chen
That's if you really need the speaker view, or sometimes it's useful if you just need to know what's coming up next. So you end up hitting the next button at the right time. So again, this is probably something when you're doing your final presentation. Maybe you record in a room where we can book a room if you want to do all your recording in one go, and you can plug in your laptop, do your recording.

01:53:24 Daniel Chen
And then you can still have your speaker view because you have essentially two laptops, depending on your work and setup situation.

01:53:34 Daniel Chen
So that also is a really nice thing that comes out of this particular system.

01:53:47 Daniel Chen
I'm good on time. The last thing I wanted to go through was the extra bit I wanted to talk about.

01:53:52 Daniel Chen
Which is how do you like? How do we leverage some of the stuff that we already know from GitHub and make a website out of all of this?

01:54:09 Daniel Chen
I'm not going to teach you all the bits and pieces of it. It really is like a full hour and a half class to walk through all the components of making this work. But here's what I want to show you, the very bare minimum of how to go and if you have an HTML file

01:54:27 Daniel Chen
So that could mean your actual report that you generate as an HTML file, or this particular slide deck that is an HTML file. That's the important thing. The world lives on HTML files, so you should have an HTML file. That's the World Wide Web. The internet runs on HTML files, so as long as you have an HTML file, yes.

01:54:47 Daniel Chen
GitHub can sort of serve it and treat it like a website that actually renders like a website, not just here's the file that you can look at.

01:54:57 Daniel Chen
So a couple of things

01:54:59 Daniel Chen
What we'll do is go to GitHub.com. So you should all have a GitHub account.

01:55:07 Daniel Chen
And we're going to create a new repository. Right now, what you've been doing so far is there is the course GitHub account. You open up that repository. You click the green button. You open up the code space and then you're pushing and pulling from that code space.

01:55:25 Daniel Chen
We can create a new repository.

01:55:28 Daniel Chen
So you can click the plus button here. I do this so often that if you go to github.com/new, it will open up the same new page.

01:55:37 Daniel Chen
Or you can click the little plus button.

01:55:41 Daniel Chen
What I like to do when I'm doing teaching demos and things like that, I always begin my repository name with a date.

01:55:50 Speaker 2
How data science

01:55:55 Daniel Chen
I always begin with a date. The reason why I begin with a date is every repository needs to be unique. And if you want to practice this multiple times

01:56:04 Daniel Chen
You're probably practicing on different days, so you can just practice the same thing.

01:56:10 Daniel Chen
Without trying to come up with new names every single time, like presentation example, and then presentation and then example present, you don't end up with that type of naming system. I like to begin a lot of things that I'm trying out or teaching demos with a date.

01:56:26 Daniel Chen
That feeds into the actual website URL. So that's also another reference.

01:56:33 Daniel Chen
So create a new repository.

01:56:36 Daniel Chen
Here's the example repository name that I'm going to give it.

01:56:40 Daniel Chen
You can essentially leave the rest of this all as default. It has to be public because you're not paying for the private version. One thing that might be useful is to begin with a README file just so it's not completely empty. It begins with some type of file, and then a lot of the other things that might be important is because this is going to be stored publicly available. You might want a document that says what you're allowed to do with the code that's here.

01:57:11 Daniel Chen
So if it's code, MIT is a license that essentially says you can copy paste the code here. It doesn't matter. But if it shuts down the internet, it's also not my fault. So that's what the MIT license is saying. If it's not code related, there are licenses called the Creative Commons licenses, and this one essentially says if it's prose, text, or images and things like that.

01:57:38 Daniel Chen
It's a public license that anyone can use.

01:57:42 Daniel Chen
So those are the two types of the two most

01:57:50 Daniel Chen
Open licenses that you can provide. It's really useful to have it so other people know what they can do if they see something on your repository.

01:58:01 Daniel Chen
So again, leave it at least with the README file, so it doesn't look too weird. But yes, it's also a really good idea to have a license file.

01:58:10 Daniel Chen
We're going to create a repository.

01:58:16 Daniel Chen
So here's where the magical bits happen. GitHub has this ability that any repository you look at has the ability to make a website from the contents of the repository as long as you know what it is looking for.

01:58:36 Daniel Chen
To make the website

01:58:39 Daniel Chen
You can almost adapt a lot of this data science work so that it does publish into a website.

01:58:47 Daniel Chen
The first part of that is a little background around how the internet works. The first thing you want to do is have an HTML file.

01:58:56 Daniel Chen
This is, for example, self-contained. It's one file. That's important.

01:59:03 Daniel Chen
It's an HTML file, so the internet works on HTML files. When you go to Google.com, it opens an HTML file somewhere.

01:59:12 Daniel Chen
The second thing that you have to do

01:59:15 Daniel Chen
Again, this is to make things as simple as possible. When you go to any website, like you type in any front page. If you type in Google.com,

01:59:27 Daniel Chen
Instagram.com, probably as well.

01:59:31 Daniel Chen
Essentially, what it's doing is it's going to find where on the internet this website exists, and it always looks for one particular file. The homepage is always one particular file.

01:59:44 Daniel Chen
The name of that file is always index.html. So the internet essentially is a bunch of index.html files.

01:59:52 Daniel Chen
Just it just so happens that their particular addresses, like the Google. Com index. Html file, is different from the Instagram index. Html file.

02:00:02 Daniel Chen
Step number one: make sure that your slides are self-contained and double-click it. Make sure it actually is what you want.

02:00:12 Daniel Chen
Rename it to index.html.

02:00:15 Daniel Chen
Create a GitHub repository

02:00:17 Daniel Chen
And we are literally going to say we're going to upload the index.html file to GitHub.

02:00:29 Daniel Chen
We have to do the add commit thing. Essentially, I'm minimizing the amount of Git that we have to do.

02:00:36 Daniel Chen
We can upload the index. Html file, and now essentially, if we give it some URL with this, GitHub will know how to turn this into a website because it's looking for index. Html. A couple of other things we have to tell GitHub

02:00:51 Daniel Chen
There's an index file here. Please turn it into a website. We have to check off a couple of settings for that.

02:00:59 Daniel Chen
There is a settings button.

02:01:01 Daniel Chen
There is something called Pages, so GitHub's website publishing system is called GitHub Pages.

02:01:10 Daniel Chen
And then what we can do is, we want you to take the main branch and look in the beginning of the repository for an index.html file. So all you need to do is, in the Pages section, make sure it says deploy from a branch, call it main. In the root repository, we're not doing docs and once you hit save.

02:01:35 Daniel Chen
GitHub is now going to start the process of looking for the HTML file in the root of the repository.

02:01:47 Daniel Chen
And it's going to start building this actual website.

02:01:53 Daniel Chen
If we kind of just wait a little bit.

02:01:58 Daniel Chen
Wait for this little spinning thing to finish.

02:02:02 Daniel Chen
This is essentially GitHub setting up all of the internet infrastructure to turn that index. Html file into a website that you can actually click. Because otherwise, if I were to click this right now

02:02:14 Daniel Chen
I don't get the website. I get text that makes the website, not the actual website.

02:02:23 Daniel Chen
So we need to say, hey, I actually need you to turn this into a pretty thing.

02:02:27 Daniel Chen
So after a couple of minutes, this is all the automation GitHub needs to turn it into whatever it needs to do. The other thing I like to do is make my life easier so I can get to the URL easier. Because if I go to this URL, this is the repository URL, not the website URL.

02:02:46 Daniel Chen
So there's a little gear here

02:02:48 Daniel Chen
And you can check this off, and this will automatically give you the proper website URL.

02:02:56 Daniel Chen
It's really your username dot github dot io. So instead of github dot com, it's github dot io slash the name of the repository, and then that's the format for every single GitHub related website. That's why the name of the repository is important.

02:03:10 Daniel Chen
I do it this way just so I don't have to type all of this every single time. It just types it out for you.

02:03:17 Daniel Chen
And then once you hit save, it'll show up as a nice little shortcut on the right hand side.

02:03:21 Daniel Chen
And then now if I click on this, this will open up. I can literally send this to you right now. This is a website that exists on the internet.

02:03:29 Daniel Chen
So you can do that for your presentation. In theory, you can do it for all of your homework assignments as well, where you're leveraging the fact that any one repository, any individual repository, can be a website.

02:03:43 Daniel Chen
And leveraging just a little bit of how GitHub works. If you have an index file

02:03:49 Daniel Chen
It's just going to render the index file, and because our index file is a Reveal.js HTML document, it's all self-contained.

02:03:59 Daniel Chen
It's just going to present that as is.

02:04:02 Daniel Chen
And a couple button clicks just to tell GitHub, "Hey, go and do your thing and turn it into a website." Here's where it will go. Look for the index. Html file. You can have a presentation this way.

02:04:16 Daniel Chen
Again, if you're thinking about putting together portfolios, this is really nice because

02:04:27 Daniel Chen
Because each one of these links is essentially a GitHub repository.

02:04:33 Daniel Chen
I can tell you, this is literally what I do. I have a repository called pi data global twenty twenty five dash LLM.

02:04:42 Daniel Chen
It's not here, because it's a slightly more complicated setup. But yes, I did the same button clicks, and I have the same like about website. It is my username dot GitHub dot io slash repository name.

02:04:56 Daniel Chen
And if I click on that, that is the presentation.

02:04:58 Daniel Chen
It is. You can always add complexity to things, but as far as the bare minimum of what you need, if you want to create a presentation or a data presentation

02:05:10 Daniel Chen
You can write something in Quarto. You can have all of the literate programming pieces in it, which is how to interweave code, prose, and code output all together.

02:05:25 Daniel Chen
You can turn it into a regular HTML document or a Reveal.js document.

02:05:32 Daniel Chen
Make sure it's self-contained.

02:05:34 Daniel Chen
Rename it to index.html.

02:05:36 Daniel Chen
And then put it on GitHub. Tell GitHub here's a website, and then over time

02:05:42 Daniel Chen
Give it a couple of minutes for GitHub to do all of the work, and then you get an actual website to do things.

02:05:49 Daniel Chen
So that's where I wanted to add extra for today.

02:05:55 Daniel Chen
The rest of this stuff here, you're going to fill out for your actual group for your actual assignment work.

02:06:02 Daniel Chen
I purposely built in 30 minutes for us to work on building out, make sure that the bibliography is correct, make sure you have an image, make sure you have the

02:06:18 Daniel Chen
Make sure you have the image caption. If you have a description, make sure you can use bullet points if that's what's helping you.

02:06:24 Daniel Chen
If you need to practice presenting something, you can use the speaker notes. Then, if you really want to, you can save it out, do the whole indexing, and we can debug around creating actual websites if you want.

02:06:40 Daniel Chen
Right.

02:06:43 Daniel Chen
So again, most practical thing when you do have presentations that you want to do on your own, let's say you want to.

02:06:53 Daniel Chen
Do your own small analysis, even if it's AI driven or not.

02:06:59 Daniel Chen
Having a presentation or a document or some type of artifact that is really important for communication is

02:07:07 Daniel Chen
Even if you do all of that work, writing all of the limitations, and it's a really good report. If you don't have a good mechanism to convey it to other people, then no one's really going to be able to look at it like that.

02:07:20 Daniel Chen
That's why I really wanted to show you that presentation part because you literally have a URL. It doesn't even have to be a URL

02:07:30 Daniel Chen
In another website like this because it exists as a pretty static URL.

02:07:35 Daniel Chen
Nothing again.

02:07:44 Daniel Chen
Nothing stops you from just taking that URL and putting it on a QR code. Now that you have a URL, there are many things you can do with it. Maybe this is your way of saying, I'm going to do a presentation. If you want to download it, here's the URL. There are many things you can do to help disseminate and share the actual work that you're doing.

02:08:05 Daniel Chen
And I think leveraging GitHub and having websites is probably the easiest way for you to share information because otherwise it's going to message you or email you for a link, or you're gonna actually send me the file to the PDF or PowerPoint slide, or maybe it's a Google Slide thing, and now I have to share the link. That's fine. Or it's sometimes like, well, everything's on GitHub, so if you here's my GitHub username, you can just start looking through anything else that I've done in the past like that.

02:08:37 Daniel Chen
And slowly over time, I would say that is how you build a sort of computational or tech portfolio. It is just having repositories of stuff that you've done, and then it's just easier to say, 'Oh, here's the thing I actually want to look at. Here's the website view of it.' So that's what I wanted to go over in class today.

02:09:02 Daniel Chen
I think we have thirty-ish minutes.

02:09:05 Daniel Chen
Is that right? I think that's right.

02:09:08 Daniel Chen
So the remaining of class we'll have you finish off the major parts for the slide assignment, and then if you want, you can

02:09:17 Daniel Chen
In any point right now, even right now with you partially completed, you can try to give that whole outside of code space.

02:09:26 Daniel Chen
Website deployment. We can help you figure that out.

02:09:34 Daniel Chen
Right.
