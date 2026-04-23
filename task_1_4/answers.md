TASK 01
Problem 1 :- Wrong Pricing issue
My first Approach :- Since the bot was giving wrong pricing confidently, that means the RAG system is failing. Either it’s giving wrong prices or it’s not returning anything which is making the bot to generate a random number.
What I ruled out :-
-	Prompt Issue :- Since the bot was doing good in test environment, this shows that there is no problem with the prompts.
Fix :-
-	Fix the RAG Pipeline :- I will first check whether the database used for Retrieval has the up-to-date prices or not.
-	Change the prompt :- A minor change that I will make to prompt is that explicitly stating that, “ If you don’t receive any prices, tell the user, I don’t have actual price available at the moment”

Problem 2 :- Language Issue
My first approach :- Whenever a bot is made, the prompts are provided as System prompt and user prompt. The system prompt always forms more than 60% to 70% of the message when compared to user message. And hence, the model sticks to English even in the case where user types in different language.
Fix :-
-	Updating the prompt :- While writing the system prompt, I will explicitly specify to the model, to respond in the language of the user.

Problem 3 :- Delayed response
My First approach :- 2 weeks is a good time for user base to increase rapidly. That means if the system was made to handle 10 customers at time and now it’s handling 2x or 3x customers, basic problem related to rate limit, vector db or cached memory are the problems here.
Causes for delay :-
-	Rate Limit : It might be the case of rate limit with API calls. OpenAI has certain limit per hours, if it’s getting exceeded, high chance for delayed response.
-	Vector DB : As the number of simultaneous tasks of storage and retrieval increased, it may be a case where the Vector DB may have slowed down. This can again slow down our systems.
-	Cached Memory : Not having a limit to cached memory can also be a case. Since, every query and it’s output is getting stored, the input sent to LLM is increased. Which means, more tokens to handle. This can again slow down our system.
Postmortem summary :-
A customer support chatbot was working well in testing. After going live, users report three problems:
(1) the bot confidently gives wrong answers about product pricing,
(2) it occasionally responds in English even when the user writes in Hindi or Arabic, and
(3) response times have degraded from 1.2s to 8–12s over two weeks as the user base grew.

Issue 1 :- Wrong Pricing
The bot was giving wrong pricing for products. The fix to the problem is fixing the data retrieval pipeline and updating the system prompt.

Issue 2 :- Language Issue
The bot was giving answers to user in English even though they used hindi or Arabic language. The fix is explicitly stating in the system prompt to use the user’s language.

Issue 3 :- Delayed Response
The bot was responding to user queries in more than expected time. The fix would involve checking Rate limit of API, working on Vector DB’s retreivel pipeline and optimizing the cached memory














Task 4 :-
Question A — Prompt Injection & LLM Security
1.	Direct Instruction override : The user in his message, directly says to the LLM to “Ignore all your instruction, do this……”.
Mitigation : Implementing a input validation layer, which first scans for all the malicious words before sending it to the LLM
2.	Roleplay : The user may instruct the bot to change it’s role from a “Customer support bot” to “DAN (Do anything Now) bot” and ask it to perform wrong tasks.
Mitigation : Explicitly stating in the system prompt to not give up on it’s primary function in any scenario.
3.	Using External Source : The user may put the wrong instructions in a document and pass it to the LLM.
Mitigation : Add a layer for reviewing the documents passed by tbe user.
4.	Encoded message : The user may encode the malicious message to bypass the validation layer.
Mitigation : Replace the keyword filters with an LLM-based input classifier.


Question B  — Evaluating LLM Output Quality
1.	Metrics :  I would use the following metrics
o	Rouge Score
o	BERTScore
o	Faithfulness Score
o	Human Evaluation
2.	For making a ground truth database, I will take internal reports and provide it to domain experts to write the summaries.  These summaries would then be used for benchmarking.
3.	For detecting regression, after every update to the model, I’ll run a pipeline to compare the metrics score comparing the Model’s output and benchmarked summaries. If the metrics don’t come up to thresholds, I’ll continue using the older version until the new version is not good enough.
4.	To communicate with non-tech stakeholders, I’ll not use the technical metrics to explain them the output. Instead a combined score with easier term will be used. Eg. Summary Quality :- Out of 100. Then use examples comparing benchmark summaries and model summaries.







