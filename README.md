# Task 1

The biggest finding of my assignment 3 was that more options and information infront of a viewer does not automatically translate to greater efficiency or understanding of the data. To that end I made it so the sunburst and matrix visualizations have a unique purpose instead of being redundant. The sunburst helps understands mod counts relative to car years. The matrix gives these values as percents for more relatistic comparisons

The second finding from assignment 3 was that neither the sunburst nor the matrix could simply and cleanly convey the precise numerical value of the number of overall modded cars per year range, nor did they convey car class distribution by location, which was relevant to one of my very first domain questions. This is why I included 2 simple bar graphs showing Class by Location and total modded cars by year. 

# Task 2

## Question 1:
Are certain car classes more likely to be modded, if so, does this persist across different year ranges?

Process:
Start with all classes and locations selected. Examine the Class by Year Range bar graph and then isolate each car class using the class filter. Compare the overall mod rates as well as the mod rates within individual year ranges. 

Findings:
While we've already established that performance class cars are more likely to be modified than other classes, but I was somewhat curious as to whether we would see consistently elevated mod rates across certain years. From the finding we can see that 15-19, for all classes consistently, has an elevated rate of modded cars. However this finding leads directly into my second question.

Evidence:

![EconomyOnlyBarGraph](Assignment4Figures\EconomyOnlyBarGraph.png)
Economy Only

![LuxuryOnlyBarGraph](Assignment4Figures\LuxuryOnlyBarGraph.png)
Luxury Only

![PerformanceOnlyBarGraph](Assignment4Figures\PerformanceOnlyBarGraph.png)
Performance Only

![Sunburst](Assignment4Figures\Sunburst.png)
Sunburst

Limitations:
One major limitation is that only 12 performance cars total were observed across all year-ranges. This means that each individual observation has a much greater impact on the mod rates for this class than they do for economy cars. Additionally, only visible mods were recorded, meaning that internal mods like engine or brake mods would not have been accounted for. 

## Question 2:
Does the higher count of modded cars in 2015-2019 indicate that this group of cars is more likely to be modded, or is it largely a consequence of their greater representation in the dataset?

Process:
Compare the mod-count bar chart to the full-dataset sunburst diagram and mod-rate matrix. Use the counts and denominators provided in the matrix to calculate mod rates within each year range. Compare these rates to the absolute counts displayed in the bar chart.

Finding:
Although the 2015–2019 year range contains the majority of modded cars, it also contains the majority of all observed cars. From the 2 bar charts we can see that 12.5% of 20-26 cars are modified, and 33% of pre-05 cars were modded. 15-19 year range's high mod count can therefore likely atleast partially be attributed to its greater representation in the dataset.

Supporting Evidence:

![CountBarGraph](Assignment4Figures\CountBarGraph.png)

![PercentBarGraph](Assignment4Figures\PercentBarGraph.png)

Limitations:
This finding relates directly to an issue I identified in Assignment 2 regarding the sunburst diagram. Having a greater number of modified cars does not necessarily mean that a car belonging to that category is more likely to be modified. Interestingly, the 2015–2019 category is overrepresented among modified cars even after accounting for its greater sample size. The pre-2005 category technically has the highest modification rate, but with only three observations, I don't believe that this is particularly meaningful evidence, so more observations would need to be collected and a different sample collection method would likely fair far better for this question specifically, like two-stage cluster sampling.

## Question 3:
Does VASA Fitness have a greater modification rate than other locations, and can this difference be explained by the distribution of vehicle classes?

Analytical Process:
First, select all car classes and compare the composition of vehicles across the four locations. Then isolate each location individually and tally its overall modification rate using the matrix. Repeat this process with the Performance class deselected to determine whether any original correlations still remain.

Finding:
VASA initially had the highest modification rate of all four locations. However after excluding performance cars, it had the lowest modification rate, suggesting that the elevated ratio of performance cars to other classes at VASA substantially contributed to its overall modification rate. This plays into the observation the performance cars are more likely to be modded than not modded.

Evidence:

![ClassByLocationFull](Assignment4Figures\ClassByLocationFull.png) Each location has 40 total cars, VASA quite clearly has the highest count of performance cars.

![AldiOnlyMatrix](Assignment4Figures\AldiOnlyMatrix.png) Aldi's: 4/40 = 10% of cars modded 

![WalmartOnlyMatrix](Assignment4Figures\WalmartOnlyMatrix.png) Walmart: 6/40 = 15% of cars modded 

![IECOnlyMatrix](Assignment4Figures\IECOnlyMatrix.png) IEC: 6/40 = 15% of cars modded 

![VASAOnlyMatrix](Assignment4Figures\VASAOnlyMatrix.png) VASA: 9/40 = 22.5% of cars modded 

![VASANoPerformanceOnlyMatrix](Assignment4Figures\VASANoPerformanceMatrix.png) When removing performance cars from VASA, 2/40 = 5% of cars modded

Inpretations and Limitations:
This question helps to answer a larger one of what matters more when it comes to the likelihood of a car being modded; year range or car class. These results seem to be pointing more towards the latter option. Taking away the performance vehicles at vasa drop the location's mod rate from the highest mod rate at 22.5% to the lowest mod rate at 5%, showing just how important the higher distribution of performance cars was to Vasa's mod rate. However because these observations span only across 2 different days, several other factors could've been at play, like work hours, weather, etc. Atleast within the dataset, car class seems to play a larger role than year range, despite the visualizations all showing a higher total count of modded cars in 15-19 than any other year. 

# Task 3

## Questions and Data
When I initially started this project, my domain questions were primarily based on my personal interests regarding cars and assumptions I had about car culture. I was interested in whether older cars were more likely to be modded, whether certain brands had greater color variation, and how the distribution of car types varied by location.
After collecting my data in Assignment 1, I reconsidered some of these questions. For example, comparing car class by make didn't seem particularly interesting because manufacturers generally specialize in certain classes of cars. I instead became more interested in comparing car classes across locations. I also shifted my focus away from color variation because I wasn't particularly convinced that the data would reveal anything personally interesting regarding it. 

In Assignment 2, I added observation IDs, numerical representations of year ranges, and a binary representation of modification status. This made aggregating the data and developing different visualizations considerably easier. However, there were still limitations inherently present in my data collection. Year ranges were still approximations, certain car types were difficult to distinguish from each other (the dreaded Frankstein hatchbacks of the 2020s), and some categories had very few observations. These limitations became increasingly important as I started calculating percentages rather than just looking at the raw frequencies. A modification rate of 100% might seem significant until we realize that it represents only one or two cars.

Domain question changes:

![InitialDomain](ComparisonImages\InitialDomainQuestion.png)

![FinalDomain](ComparisonImages\FinalDomainQuestions.png)

CSV changes:

![OldCSV](ComparisonImages/OldCSV.png) Old CSV

![newCSV](ComparisonImages\NewCSV.png) New CSV

## Visualization Design

My initial sketches were heavily focused on area-based visualizations. I experimented with treemaps, sunburst diagrams, stacked area charts, and frequency matrices. My reasoning was that area-based visualizations make large differences immediately noticeable, even though they aren't particularly good for making precise comparisons. As I progressed through Assignment 2, I realized that my visualizations could complement each other rather than individually having to communicate every aspect of the data.

The best example of this was my Car Mods visualization. The original sunburst diagram made it immediately apparent that the majority of cars were unmodded and that a large portion of modded cars belonged to the 2015–2019 year range. However, this could easily lead someone to assume that cars from this year range were more likely to be modded, without considering how many cars belonged to that category in the first place. I experimented with a streamgraph and additional bar charts before eventually settling on a modification-rate matrix. The matrix allowed users to compare modification percentages by both car class and year range, providing information that the sunburst alone couldn't adequately communicate.

In Assignment 3, I introduced a dropdown menu that allowed users to filter both visualizations by car class. This was my first attempt at coordinating multiple visualizations through a shared interaction. I then expanded this concept into a dashboard with four visualizations. Keeping the sunburst and modification-rate matrix, I added a dedicated bar chart for modifications by year range, and brought back the concept of comparing car classes by location from Assignment 2 because I had realized that location, car class, and car mods, were all related somehow (as seen in finding 3 of this assignment).

I also implemented the ability to select multiple car classes and locations simultaneously, as well as switch both bar charts between counts and percentages. This allows users to investigate relationships between attributes that previously had to be examined separately.

Experimentation / evolution of  vis design philosophy:

![Streamgraph](Assignment2\modStreamgraph.png)

![AreaVis](Assignment2\ClassByLocVis.png)

![AB Comp](Assignment2\MakeByTypeVis.png)

## Evaluation / Feedback
One of the more obvious, but in my opinion, most interesting thing I learned from Assignment 3 was that interactivity doesn't necessarily equal effectiveness. While the interactive visualization had a lower overall median completion time of 19.5 seconds compared to 25 seconds for the static visualization, Looking at the individual questions revealed that the usefulness of filtering was largely dependent on the nature of the question.

For Question 1, which concerned a specific car class, filtering reduced the median completion time from 37.5 seconds to 16 seconds. Conversely, questions concerning the entire dataset generally took longer with the interactive visualization, such as with question 4. I noticed that several participants felt the need to navigate through individual car classes even when all the information necessary to answer the question was already present in the overall visualization. Essentially, providing users with a tool sometimes encouraged them to use it unnecessarily.

This influenced two major decisions in my final interface. First, instead of limiting users to one class at a time, I allowed them to select multiple classes and locations simultaneously. I also retained the full sunburst mostly because I thought it was cool, but also as a persistent overview that would allow users to quickly understand the bigger picture context of the nature of the modded cars classified by year range. Second, I added a dedicated bar chart showing modification rates by year range. Question 3 in my evaluation had only 50% accuracy, and some participants struggled with interpreting the sunburst or calculating totals from the matrix. The bar chart provides these values directly, either in % form or frequency form, without requiring users to perform calculations. The main goal with this final iteration was to retain the benefits of interactivity, mainly providing specificity in regards to which subsets of the data needed to be analyzed- while trying to reduce the information overload observed in Assignment 3.

Old interactive vis to New:

![OldInteractive](ComparisonImages\OldInteractive.png) Old interactive vis

![NewInteractive](ComparisonImages\NewInteractive.png) New interactive vis

## Findings 

Initially, I had assumed that older cars would generally be more likely to be modded. This is because American car culture places an emphasis on the superiority of the design philosophy of older cars. During analysis performed in Assignment 2, Performance cars had particularly high modification rates, including when compared to economy and luxury cars within the same year ranges. This made me reconsider whether vehicle age was as important to modification status as I had originally assumed.

Another interesting observation was that the location in which a car was observed might not necessarily explain its modification status as well as the composition of cars at that location. By filtering out performance cars, I was able to investigate how differences between locations changed when one particular class was excluded. This was a relationship I hadn't really considered when I initially formulated my domain questions. Assignment 4 brought a new question regarding car class as seen in finding 3. In assignment 2 I had explained that VASA likely had people with higher income going to the gym, so that would mean more expensive cars and increase the likelihood of car modification, and also that performance cars were more likely to be present. I had not, however, created a direct association with the increased mod rate at VASA with its disproportionately greater count of performance cars.

Perhaps my biggest takeaway from this project regarding data analysis was the importance of distinguishing between frequencies and proportions, as well as considering the context behind those proportions. A category containing the greatest number of modded cars doesn't necessarily have the highest modification rate (as seen with the 15-19 year range), and a category with the highest modification rate doesn't necessarily provide the strongest evidence, (as seen with the mod rate of pre-05 cars). My biggest takeaway from a vis perspective is something that had been covered in class; more interaction does not necessarily mean a better visualization- however there is often a difference between knowing something to be true and understanding its significance. Because I already had a good understanding of the dataset, the additional interaction tested in assignment 3, in my mind, would be a universal positive. I had neglected to realize that users seeing the data for the first time wouldn't have as comprehensive of an understanding as I would.

# Task 4

## Challenge 1:
One issue I encountered when developing the final dashboard was getting both bar graphs to respond to the Count/Percent buttons. Initially, only the car class by location bar graph responded to this interaction, while the modded cars by year range graph continued displaying counts.

Original code:

counts = data.groupby('Year_Range')['Is Modified'].agg(
    ['sum', 'count']
).reindex(years, fill_value=0)

bars = px.bar(x=years,
              y=counts['sum'].tolist(),
              text=counts['sum'].tolist(),
              labels={'x':'Estimated year range', 'y':'Modded cars'},
              title='Modded car counts by year')

bars.update_xaxes(type='category')

The problem with the original approach was that the values being passed into the bar graph were always the sums of modified cars within each year range, regardless of which display mode was selected.

What made this problem particularly important was that one of the main points of my project, established in Assignment 2, was distinguishing between count and proportions. Having the ability to switch between the two would make investigating this distinction significantly easier. This was the aim for the interactive of the bar graph assignment 4 so having this not work would be significant dashboard design failure.

I considered creating two separate bar graphs, one showing counts and the other showing percentages, partially to save time. However, this would've introduced another visualization and would've meant sacrificing the visual quality of the dashboard. Instead, I used the existing mode variable to determine which values should be passed into the graph.

New code:

counts = data.groupby('Year_Range')['Is Modified'].agg(
    ['sum', 'count']
).reindex(years, fill_value=0)

if mode == 'Percent':
    values = (counts['sum'] / counts['count']) * 100
    values = values.round(1)
    ylabel = 'Percentage of modded cars'
else:
    values = counts['sum']
    ylabel = 'Modded cars'

bars = px.bar(x=years, y=values, text=values,
              labels={'x':'Estimated year range', 'y':ylabel},
              title='Modded cars by year')

bars.update_xaxes(type='category')

if mode == 'Percent':
    bars.update_yaxes(range=[0, 100], ticksuffix='%')
    bars.update_traces(texttemplate='%{y:.1f}%')

Since Is Modified is represented as either 0 or 1, the sum represents the number of modified cars, while the count represents the total number of cars within that category. Dividing the two gives the modification rate.

## Challenge 2:

In my previous assignments, I was able to export Plotly visualizations directly into HTML files using write_html() which made sharing the visualizations considerably easier since no one needed Python installed to view them. However, when developing the final dashboard using Dash, I discovered that the same approach wouldn't work for the entire app. The reason is that the Dash app relies on Python callbacks to filter the dataset and re-make the visualizations. An exported HTML file would contain the Plotly visualizations but it cannot execute the python functions responsible for recreating them.

I considered using a standalone HTML implementation, but this would likely require additional JavaScript to reproduce the filtering functionality and personally, JavaScript is not my strong point. I ultimately decided to continue using Dash as much of the framework for vis generation was already laid out in Assignment 3. The limitation of this approach is that users must install necessary dependencies and run app.py locally to use the dashboard. This is why I included instructions in the README explaining how to run the application. This is making me realize that the base architecture of code is important consider; ease of use is just as important as technical useability. It's a minor issue given the higher understanding of people who will be using this dashboard (aka CS 424 TA's / the professor), but in real-world contexts, it is highly relevant given that the average person is not technically savvy.

## Individual Contributions

This was a solo project.

# Running the dashboard

### 1. Prerequisites

Ran on python 3.14.7 but anything 3.13+ should work

### 2. Install Dependencies

in assignment directory:

python -m pip install pandas plotly dash

### 3. Running

in assignment directory, files below should be present:

- app.py
- charts.py
- CarsCleaned.csv

To run:

python app.py

### 4. Open the Dashboard

Once it's running, visit below link in a browser.

http://127.0.0.1:8050/

Python app must be running for dashboard to work. Ctrl+C makes the terminal close/terminates app.
