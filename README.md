Analysis on Week 3 Tinker

## Part 1 :  System Design (UML and AI Collaboration)

Answer to Section Questions:
 - Draft_from_copilot does not add classes not in my candidate list. I added specific details about each class to make it more clear. Transaction does not have a customer reference or transaction ID, but I wasn't specific enough. Nothing really looks inconsistent with the feature request. 

Issues that students may face:
 - For Section 1a, it might say that there is nothing to commit because the student needs to make a edit or add something for it to commit
 - You can either use .github/agents/bytebites_design_agent.md or .claude/agents/bytebites_design_agent.md. Except you need to first select either .github/agents or .claude/agents. And then type the name of the file (which in this case is bytebites_design_agent.md) before hitting enter or else it won't generate. 

 How to Push the Code after Committing:
 - The students should go to the Repositories Tab under github and click "New". They should name this respository (bytebites_tinker_activity for example). And hit save without generating a README.md. Then the student should run the following commands from VS Code.

  - git remote add origin https://github.com/USERNAME/REPOSITORY_NAME.git
  - git branch -M main
  - git push -u origin main

## Part 2: Code Implementation
Notes
- I added the skeleton code for models.py after going back with Claude. I also created a test_models.py and it can be run either running python test_models.py or py test_models.py

Answer to Section Questions:
- None for this section

Issues that students may face:
- None for this section

## Part 3: Algorithmic Enhancements
Notes:
- I added filtering in Menu, sorting in Menu, and total calculation in Transaction
- filterByCategory() → returns only items in a chosen category
- sortByPrice() → returns menu items ordered by lowest to highest price
- sortByPopularity() → returns menu items ordered by highest popularity first
- getTotalCost() → adds up prices of all items in a transaction

Answer to Section Questions:
 - Yes. I am following the UML design. It uses the attributes that my class has. filterByCategory() uses item.category. sortByPrice() uses item.price. sortByPopularity() uses item.popularityRating. getTotalCost() uses item.price. All of these attributes exist FoodItem. I don't think I am adding unnecessary features. 

Issues that students may face:
- None from this section

## Part 4: Testing and Validation
Issues that students may face:
- The students should have pytest installed but if they don't they can either run:
- pip install pytest
- py -m pip install pytest

In order to run the tests, you can run either or the following.
- python -m pytest
- py -m pytest

![alt text](image.png)

## Reflect and Discuss

The summary should be 5–7 sentences covering:

- The core concept students needed to understand
- Where students are most likely to struggle
- Where AI was helpful vs misleading
- One way they would guide a student without giving the answer

The student is trying to understand more in-depth how to use Claude to complete this ByteBit Project, given no code this time. The student has to create their own design agent to help refine the UML Diagram. I think students might struggle with some GitHub things, like git push after creating this repository. The student might also have problems understanding each of the modes in Claude or how to switch between them. The student might also have issues running pytest (python -m pytest or py -m pytest). I think overall, the AI was helpful if it was given specific details and prompts. It can be misleading if enough details are not given, so the students should be specific. Students should think through each of the steps of this lab and give details before asking the AI, so it's not just giving the answer or potentialy give the wrong answer to the student. The student should incrementally ask the AI, check the results, add it if it matches what the student wants, and then repeat until they complete this Tinker. 


