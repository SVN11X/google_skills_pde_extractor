# Assist Code Development

- Module: Boost Productivity with Gemini in BigQuery (`course_templates_1169`)
- Submodule: `video_608710` (kind: `video`, order: 4)
- Chunks: 5 | Kinds: page, video_transcript
- Sources: https://www.skills.google/paths/16/course_templates/1169/video/608710, https://www.youtube.com/watch?v=TRH5sAi0xWQ

## [page] Boost Productivity with Gemini in BigQuery - Assist Code Development | Google Skills
Source: https://www.skills.google/paths/16/course_templates/1169/video/608710
ID: `3cf88236894832c6` | Provenance: `extracted_page`

# Boost Productivity with Gemini in BigQuery - Assist Code Development | Google Skills

Origen: https://www.skills.google/paths/16/course_templates/1169/video/608710

Previous

Mark as completed
Next

## [video_transcript] Video TRH5sAi0xWQ
Source: https://www.youtube.com/watch?v=TRH5sAi0xWQ
Time: 0.02-116.24s | https://www.youtube.com/watch?v=TRH5sAi0xWQ&t=0s
ID: `bc5260b7565e3e7d` | Provenance: `whisper_hq`

In the previous lesson, I learned how to explore and prepare data using Gemini and BigQuery. But how can it assist more complex code development, like joining multiple tables? Think of Gemini and BigQuery as a coding partner. It aids in every step of code development and troubleshooting. I've found it particularly helpful recently. Want to hear more? Absolutely! In terms of code development, you can prompt with natural language to generate and complete code. There are multiple ways to access code assistance. The first option is to use the SQL Generation Tool button. Click the SQL Generation Tool button and type in your natural language prompt in the pop-up window. You can also use natural language prompts. Start a line with a hashtag sign, type natural language prompts directly into the query editor and press enter. You may need to wait a few seconds. code will then be automatically generated. Press tab to accept the generated query. Note that once the query is generated, you can further modify the code. You know what else Gemini can do? Explain code. I asked it about group by and SQL, and it gave me a breakdown of its purpose, how it works in my query, the summary, the result, and even more examples. It was like having a personal SQL tutor. This would be extremely helpful. I'm often hesitant to ask my colleagues for help because they're usually preoccupied, and I don't want them to question my competence. Totally. By the way, how does Gemini handle troubleshooting? Similar to the code development, you can prompt Gemini to review code, optimize for better performance, identify errors, and debug code. Can Gemini help with both SQL and Python in BigQuery? Yes, it can. However, please be patient with Python assistance, as Gemini is still learning.

## [video_transcript] Video TRH5sAi0xWQ
Source: https://www.youtube.com/watch?v=TRH5sAi0xWQ
Time: 117.26-241.98s | https://www.youtube.com/watch?v=TRH5sAi0xWQ&t=117s
ID: `33a3f17a96bdd241` | Provenance: `whisper_hq`

Awesome. Feels like I can use natural language to get anything. Any tips on how to prompt effectively? Absolutely, Diane. Here are a few best practices for prompting Gemini in BigQuery. First, clarity is key. Choose precision over ambiguity. State your request clearly. For example, instead of prompting, tell me about sales, a more clear prompt is show me a breakdown of total sales by product category for the last quarter. Context matters. Provide any relevant background information to help Gemini understand your request. Instead of using what's the trend, use what's the trend of monthly active users for our mobile app over the past year. Second, ask direct questions. Ask one question at a time. be concise. Avoid overloading Gemini with too much information. Third, give explicit instructions. Explain key terms and algorithms. For example, sales equals the column unit price times the column quantity. Lay out steps and the order. Fourth, refine and iterate. You may need to experiment a lot. Learn from feedback. Got it. All in all, practice makes perfect prompts. True. In this demo, let's see how Gemini can be used in BigQuery to develop, transform, explain, debug, and troubleshoot code. Let's say you are interested in finding orders. Specifically, you want to find the total number of orders for each menu item. Start by creating a new query using the SQL generation tool with this prompt. Find the total number of orders for each menu item. The results include menu item name, price, and size. Click Generate. Review the generated SQL and click Insert. Cool! Your query is added to the query workspace and ready to run. Run the query. Fantastic! You get the results. These results are helpful, but notice the results aren't in any alphabetical order.

## [video_transcript] Video TRH5sAi0xWQ
Source: https://www.youtube.com/watch?v=TRH5sAi0xWQ
Time: 241.98-365.14s | https://www.youtube.com/watch?v=TRH5sAi0xWQ&t=241s
ID: `69ef0efb6a925077` | Provenance: `whisper_hq`

You can fix that using the Transform feature. Select the query. Click the Gemini button. Select Transform. In the pop-up, enter order the results as menu item ascending click generate review the transformed query and click insert and then run the query awesome your transformed query now alphabetizes the results you can also use gemini to explain queries or parts of a larger query imagine a teammate provides you with a custom query they wrote but you don't fully understand it you then select the query and click the Gemini button. Then you select the explain this query option. Super! Gemini provides a detailed explanation in the chat window and you get a summary at the bottom. You can also use Gemini to debug and troubleshoot your code by selecting the code and using prompts in the chat window. Let's say you're interested in locations and you want to know the total number of locations in each city and then find the top five cities with the highest number of locations. You created this SQL code, but you get an error when you run it. Let's troubleshoot it. Access the Gemini chat panel. Enter the first part of the prompt. Why am I getting this error? Table location must be qualified with a dataset. Use shift enter or shift return on Mac to create a new line for the prompt. Copy and paste the query you want to troubleshoot into this new line and then click send prompt. Excellent. Gemini generates an explanation of the error, suggests a fix, and provides a key takeaway. You use these to troubleshoot and resolve the error. This is just a quick overview of the major features. Feel free to explore more on your own. Impressive. I can't wait to try it out myself. Great. Here's a hands-on lab where you can practice using Gemini and BigQuery for code development. Up for another

## [video_transcript] Video TRH5sAi0xWQ
Source: https://www.youtube.com/watch?v=TRH5sAi0xWQ
Time: 365.14-440.73s | https://www.youtube.com/watch?v=TRH5sAi0xWQ&t=365s
ID: `9874217fc8801431` | Provenance: `whisper_hq`

challenge? I'm ready. Which prompt would you use to identify best products in Coffee on Wheels? A. Find popular products on the market. B. Find top three products. C. Find top three products by profit, sales minus costs. Or D. Find top three products, worst three trucks, and top three locations? C for sure. A is too broad and against rule number one. B does not explain the meaning of top products, which can be different criteria, such as sales, profits, and customer likes. This is against rule number three, giving explicit instructions. D asks multiple questions in one prompt, which is against rule number two. It also doesn't explain the exact meaning, which is also against rule number three. So C is perfect, accurate, and concise. To ensure, I guess I'll try all of them in the lab to see how Gemini interacts. Good idea. I learned a lot. Thanks, Tate, for sharing. One more question. I'm a visual thinker, so is it possible to sketch the workflow visually? That's precisely what data canvas is for. Let's check it out in the next lesson.

