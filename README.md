# IS 477 NYC-Ferry-2: Exploring the Relationship Between Food Price Inflation and Food Insecurity Across Countries

## Contributors
- Jillian Ketchum
- Shubhayon Mallik
- Ella Ng
- Christine Wong

## Summary
Access to nutritious and affordable food is an essential part of health and well-being for humans. However, food insecurity continues to be a significant global challenge. There are many factors that contribute to food insecurity, including access, the cost of living, poverty, and more. Being food insecure may be linked to a decline in physical and mental health and well-being, which impacts other areas of life, such as school or work.  

The relationship between food prices and food insecurity is important to examine because changes in the affordability of food may affect populations differently across various countries and economic circumstances. Understanding these patterns can help provide insight into the economic factors that are associated with food insecurity. It can also help highlight geographical and temporal differences in food accessibility worldwide.  

The goal of this project is to investigate the relationship between food price inflation and the number of people experiencing food insecurity across countries. Therefore, our primary research question is: How are global food insecurity rates correlated to food price inflation? To investigate this question, we used three datasets from the World Bank’s Data360 platform: food price inflation, the food consumer price index, and the number of people who are moderately or severely food insecure. Together, these datasets allow us to understand whether countries with sharper or more sustained food price increases saw larger rises in food insecurity. One caveat to this is that the food insecurity dataset measures the estimated number of food-insecure people in millions as compared to the percentage of each country’s population experiencing food insecurity.  

After merging and cleaning the dataset, our final dataset used for analysis contained 1,148 observations representing 134 countries. We examined the relationship between food price inflation and food insecurity using Spearman’s rank correlation, since it measures the strength and direction of a relationship between two variables. We also conducted additional analysis to determine whether extreme levels of food price inflation influenced the results. Additionally, we looked at how food price inflation changes food insecurity within individual countries over time.   

Our results showed a weak positive correlation between food price inflation and the number of food-insecure people across all observations. This suggests that observations with higher food price inflation tended to be associated with more food-insecure people. Our analysis that excluded hyperinflation also produced a similar result. The relationship was weaker when examining changes within individual countries over time, but still showed a positive correlation.  

Overall, our findings suggest that higher food price inflation is associated with greater food insecurity. These results do not establish that food price inflation is the direct cause of food insecurity. Other factors, such as poverty, income, community environments, health, and systemic barriers, may also influence food access. In addition to that, because our analysis uses the number of food-insecure people rather than population-adjusted rates, countries that have larger populations might have higher counts. Future research could incorporate population-adjusted measures and additional economic and demographic indicators to help understand the factors that contribute to global food insecurity.


## Data Profile

### Dataset Name: Food Price Inflation

Link to dataset: 
https://data360.worldbank.org/en/indicator/FAO_CP_23014?view=bar&minYear=2001-JAN&maxYear=2026-MAR 

Document title: Metadata for Food price inflation

Document ID: META_FAO_CP_23014 


Metadata producers:
- Name: Development Economics Data Group
- Abbreviation: DECDG 
- Affiliation: World Bank

Version Info: 
- Version: 1.1
- Version notes: Metadata updated by automated Data360 publishing pipeline
- Version date: 2026-10-01

Confidentiality status: PU

Frequency of Update: Monthly

Sources of data
- Title: Consumer Price Indices (FAO)
- Author (Organization): Food and Agriculture Organization of the United Nations (FAO)
- Electronic location or identifier: http://www.fao.org

| Tag | Tag Group |
| --- | --------- |
| P1 | feature-theme-profile |
| Map | feature-theme-profile-chart |
| P1_000001 | feature-topic-profile |
| Map | feature-topic-profile-chart |
| FAO_CP | feature-dataset-profile |
| Map |feature-dataset-profile-chart |
| P1 | benchmark-country-profile-pillar |
| P1 | feature-country-profile-pillar |

### Dataset Name: Moderately or severely food insecure people (million) (3-year average)

Link to metadata: https://data360files.worldbank.org/data360-data/metadata/FAO_FS/FAO_FS_210081.pdf

Document title: Metadata for Moderately or severely food insecure people (million) (3-year average)

Document ID: META_FAO_FS_210081

Metadata producers:
- Name: Development Economics Data Group
- Abbreviation: DECDG 
- Affiliation: World Bank

Version Info:
- Version: 1.1
- Version notes: Metadata updated by automated Data360 publishing pipeline
- Version date: 2026-10-26

Confidentiality status: PU 

Confidentiality note: https://www.fao.org/contact-us/terms/db-terms-of-use/en/ 

Frequency of Updates: Annually

Sources of data
- Title: Food Security and Nutrition / Suite of Food Security Indicators
- Author (Organization): Food and Agriculture Organization of the United Nations (FAO)
- Electronic location or identifier: https://www.fao.org/faostat/en/#data/FS

Tags:
| Tag | Tag Group |
| --- | --------- |
| FAO_FS | feature-dataset-profile |

### Dataset Name: Consumer Prices, Food Indices (2015 = 100)

Link to metadata: https://data360files.worldbank.org/data360-data/metadata/FAO_CP/FAO_CP_23013.pdf 

Document title: Metadata for Consumer Prices, Food Indices (2015 = 100) 

Document ID: META_FAO_CP_23013 

Metadata producers:
- Name: Development Economics Data Group
- Abbreviation: DECDG 
- Affiliation: World Bank

Version Info:
- Version: 1.1
- Version notes: Metadata updated by automated Data360 publishing pipeline 
- Version date: 2026-10-01 

Confidentiality status: PU

Frequency of Updates: Monthly

Tags:
| Tag | Tag Group |
| --- | --------- |
| FAO_CP | feature-dataset-profile |

## Data Quality
### Accuracy: 

All missing data in price data is from Nicaragua. Each missing value is labelled “Missing value,” and there is no estimation/ imputation flags in these data. The food price inflation data (23014) can be perfectly recreated using the food CPI data (23013). Calculating year-on-year change from the index values in 61,048 corresponding data points gave agreement to within 0.1%. However, extreme values do occur due to hyper-inflation. In Venezuela, the index reaches ~2.9tn. Monthly inflation rates reach ~371,000% in early 2019. Hyper-inflation greater than 100% occurs in many countries too: Zimbabwe, Lebanon, Argentina, Sudan, South Sudan, Syria, Türkiye, Haiti and more. While these values seem plausible, they will have an overriding effect on the correlation. Some negative values are unusual. The West Bank and Gaza region show a value of ~-42% in late 2025. This is worth double-checking. Food insecurity data does not contain any flags, however, since they are modelled estimates from surveys, uncertainty is present within the data.


### Completeness: 

Price data contains data for 204 regions, and is almost complete with only 12 missing data points in Syria, and 2 in Madagascar. Only 4 data sets end early: DR Congo, Venezuela (Oct 2024), Yemen, and British Virgin Islands. The food insecurity data is very incomplete. It contains data for 136 countries, but is very unbalanced. Only 93 countries had values in the first time window (2014-16), increasing to approximately 132 in 2022/23. Due to many missing data points, several countries with the highest food insecurity are completely missing (India, China, Sudan, Somalia, Syria, Iraq, Venezuela). Therefore, any correlation found only applies to the countries that the FAO are reporting on, not globally. Within this data, 3 entries exist for each country and window: total, male and female. Therefore, 2/3 of the data is redundant, and only total data (SEX = _T) should be taken.


### Timeliness:

The price data is recent. 199/204 regions in the price data go up to March 2026. The food insecurity data, however, ends in 2023/25. Since it is an average over 3 years, this means that we effectively only have 10 time windows. This is limiting in our analysis. As the windows overlap, consecutive values for a given country will have 2 out of 3 years in common. Therefore, the data points are not independent. Much of the monthly price data is not used in this analysis. In 2026, there is no corresponding food insecurity data.


### Consistency: 

Since one variable can be derived from the other, only one of the price data sets should be used in an analysis. If both were used, we would be double-counting the same data. The units do not match between the two. Price inflation is given as a monthly (year-on-year) % value, whereas food insecurity is an average over 3 years (given by the end year of the time window). The units do not match either. Food insecurity is given in terms of the number of people (millions), not a proportion. No population data or proportions are included. Therefore, correlating with count data mainly reflects population size. The 3 countries with the highest food insecurity in 2022/24 are Nigeria (170 million people), Ethiopia (79 million people) and Pakistan (56 million people) purely due to them having large populations. ISO3 codes are consistent across data sets, and keys match well. The only country missing from the price data is Guyana.


## Data Cleaning
Data cleaning was performed using Python, specifically the Pandas and NumPy libraries. The merged dataset initially had 5,460 observations. We cleaned the datasets with data completeness, timeliness, consistency, and accuracy factors identified in our data quality assessment. 

Completeness: The merged dataset contained many rows that did not contain information about both food insecurity and inflation. Because our research question asks about the relationship between global food insecurity rates and food inflation, rows with missing values in either `annual_food_insecurity` or `annual_food_inflation_3yr` were removed using Pandas’ dropna() function. This approach ensured that our analysis would include only the observations with reported values rather than imputing missing values. As a result of this step, the dataset was reduced to 1,148 observations, which correspond to 134 unique countries.

Timeliness: The observations from the year 2026 were removed, since the year is not yet complete. By removing data from a partial year, we ensured greater comparability across the years. This step kept the observations at 1,148 because no 2026 observations remained in the dataset after filtering for completeness.

Consistency: The food consumer price index (CPI) column, `annual_consumer_price_3yr`, was removed because the food inflation variable was already calculated using this information. Keeping both of the variables is unnecessary for analysis because it is redundant information. We also standardized the column names and renamed them to make the dataset easier to interpret for analysis. For example, `REF_AREA` became `country_code`, `year` became `window_end_year`, `annual_food_inflation_3yr` was renamed `food_inflation_3yr_pct`, and `annual_food_insecurity` was renamed `food_insecure_millions`. The names of each country were added by matching country codes with the country labels found in the original FAO food insecurity dataset. Lastly, a Boolean variable named `non_overlapping_window` was created in order to identify observations ending in 2016, 2019, 2022, or 2025.  

Accuracy: To account for any extreme values in the food inflation data, a Boolean variable named `hyperinflation` was created to identify the observations that had food inflation greater than 100%. There were 15 observations that fell into this category across Zimbabwe (ZWE), Lebanon (LBN), Argentina (ARG), and South Sudan (SSD). This allowed for us to examine them separately instead of removing them completely from the dataset. Additionally, `log_food_inflation` was added using the natural logarithm of one plus the inflation rate, then divided by 100. This provides another representation of inflation with less of an influence of extreme values. 

Finally, validation checks were performed to make sure that there were not any duplicate combinations of `country_code` and `window_end_year` and that both of the primary variables contained no missing values. The observations were then sorted by country code and year, and exported as [cleaned_data.csv](data/processed/cleaned_data.csv).


## Findings
Changes in food insecurity were compared across four food inflation categories. The median percentage increase in food insecurity was 3.4% for periods with inflation below 5%, 7.6% for inflation between 5 and 10%, 11.3% for inflation between 10 and 20%, and 8.7% for inflation above 20%. These results show a general increase in food insecurity changes as inflation rates rise. However, the highest inflation category did not have the largest median increase, and did have the smallest number of observations for a category. This suggests that the relationship between food inflation and changes in food insecurity may not be consistent at all inflation levels. 

**Correlation Results Table**  
In order to investigate the relationship between global food insecurity and food price inflation, Spearman’s rank correlation was used to measure the association between global food insecurity and food price inflation. The overall analysis included 1,148 observations across 134 countries. A weak positive correlation exists between three-year average food price inflation and the number of food-insecure people (ρ = 0.282, p < 0.001). This suggests that countries and time periods with higher food price inflation generally also experience higher levels of food insecurity.  

Extreme inflation values were defined as any inflation observation greater than 100%. To determine whether hyperinflation values influenced the relationship, they were excluded in our second analysis. The resulting correlation ended up being similar (ρ = 0.274, p < 0.001), which indicates that extreme inflation observations did not substantially influence the overall relationship.  

A third analysis examined changes in food insecurity within individual countries over consecutive three-year periods. This analysis included 317 observations and found a weak positive correlation between food inflation and the percent change in food insecurity (ρ = 0.113, p = 0.044). Although statistically significant, this relationship was weaker than the overall correlation.  

| Analysis | Spearman's ρ | p-value | n |
|:---|---:|---:|---:|
| Overall (all windows) | 0.2818 | <0.001 | 1,148 |
| Excluding hyperinflation | 0.2747 | <0.001 | 1,133 |
| Within-country change | 0.1132 | 0.0439 | 317 |

**Scatterplot Visualization**  
The scatterplot illustrates the within-country relationship between food inflation and changes in food insecurity. Red points on the graph represent hyperinflation observations and blue points represent the rest of the observations from the clean data. Most of the observations are concentrated below 25% food price inflation, with a considerable variation in changes in food insecurity. Even at similar inflation levels, some observations experienced more food insecurity while others experienced a decrease in food insecurity levels. Looking at the zero-percent reference line, since there are observations both above and below the line, this demonstrates that higher food inflation did not consistently correspond with increases in food insecurity.  

![Scatterplot Visualization](results/inflation_vs_food_insecurity_change.png)

**Overall Findings**  
Overall, our findings indicate that there is a positive relationship between food price inflation and food insecurity, but with a relatively weak relationship. While higher inflation is generally associated with higher levels of food insecurity, the relationship is weaker when examining changes within individual countries over time. The results suggest that food inflation is one of the factors associated with food insecurity, along with other economic, country-specific, and individual conditions that may contribute to changes in food insecurity.


## Future Work

Looking back on this project, one of our main lessons was how important it is to understand the data before committing to a research question. We chose our research question first and then found datasets to answer it, but some of the data’s limits, like food insecurity being reported as a count instead of a rate and only being available as three-year averages, ended up shaping what we could conclude. In the future we would spend more time exploring the datasets early on and adjust the research question to fit what the data can realistically answer. We also learned a lot about working as a team on a data project. Since each of us worked on different parts at the same time, it was sometimes hard to keep everything consistent, like file names, column names, and versions of data. Additionally, using GitHub more consistently throughout the project, instead of near deadlines, would have made our contributions easier to track and reduced reorganizing at the end. 

For future work, the biggest improvement would be using food security rates instead of counts. Because our data reports the number of food-insecure people in millions, large countries like Nigeria dominate the results. Adding World Bank population data to turn these numbers into percentages, or using FAO’s indicator that already reports food insecurity as a percentage, would let us compare countries of different sizes more fairly.

We could also use stronger statistical methods. Correlations show whether two things move together, but they don't account for other factors. Many countries with the highest food inflation were also going through major economic or political crises, which could increase food insecurity on their own. A regression model that controls income, conflict, and climate events would help show whether food prices are actually driving the changes. We could also test whether high inflation in one period leads to higher food insecurity later on.

Our data also had limits that future work could address. Because the food insecurity data uses overlapping three-year averages, we only had four separate time periods to compare, and several countries with high food insecurity like India, China, Sudan, and Somalia, were missing entirely. More frequent data, or adding sources like the Integrated Food Insecurity Phase Classification could help fill these gaps. The dataset also includes separate numbers for men and women, so future work could look at whether rising food prices affect them differently or compare results across regions and income levels.

Finally, since the price data is updated every month, running our workflow later could give slightly different results. Saving a permanent copy of our input data, and using a tool like Snakemake would make the project easier to update and reproduce in the future.

## Challenges
There were several challenges that we encountered while working on this project. As mentioned in the lessons learned section, we initially didn’t have any idea what we wanted to do this project on. We then came up with a research question and found the datasets, which ultimately limited our analysis. Moving to the individual datasets, all three of them included a large number of fields that were completely irrelevant to helping us understand answers to our research question, so it took some time to initially understand what fields we actually needed to consider. Next, the [Moderately or Severely Food Insecure People](data/raw/FAO_FS_210081.csv) dataset reports the total number of people in a given country, rather than the rate of people facing these challenges. As a result, populous countries such as India or China could be heavily represented compared to other countries, which could have potentially caused problems in our analysis. Next, there were differences in how each of the datasets measured time, as well as how timeliness the data was. The [Food Price Inflation](data/raw/FAO_CP_23014.csv) and [Consumer Prices, Food Indices](data/raw/FAO_CP_23013.csv) datasets both used monthly data, and had data from as recently as March 2026. Meanwhile, the aforementioned [Moderately or Severely Food Insecure People](data/raw/FAO_FS_210081.csv) dataset uses three-year rolling averages, with the most recent year being 2025. Because of this disconnect, we could not include the most up to date data we had in our analysis. In addition to losing data because of differing time scales, there were also a lot of missing values in the merged dataset. Specifically, the three year average consumer price field was missing 428 values, the three-year annual food inflation field was missing 632 values, and the annual food insecurity field was missing 4,292 values. These records, along with the records that did not fit the time scale all had to be dropped, which meant that our analysis was now based on 1,148 records as opposed to the original 5,460. Another challenge we encountered that was relatively minor was the use of GitHub for this project. Several of our group members had never used GitHub as the primary medium for doing an assignment, so we had to learn about READMEs and how to do releases before we could get started with the project itself. We also ended up having our work in two separate places, as we were much more comfortable with working on a shared Google Doc and then transferring our work over. 
## Reproducing
Follow the following steps to reproduce the analysis from raw data to the final figures. 

This section lists the steps needed to reproduce the results for our research project to answer the question, How are global food insecurity rates correlated to food price inflation? Follow the steps in order (the whole pipeline should take around 2-3 minutes).
### 1. Check Python Version
The notebooks on this version were run on Python 3.9 or higher. If your version is older than 3.9, please update it first before moving on to the next step. 

### 2. Clone the Repository
In your terminal, run this to clone:
```
git clone https://github.com/jillyketchum/NYC-Ferry-2.git
```

### 3. Set Up the Environment
In your terminal, run this to set up the environment:
```
python3.9 -m venv .venv

# Mac/Linux
source .venv/bin/activate          

# Windows: 
.venv\Scripts\activate
```

### 4. Install required packages:
Install all the required packages mentioned in [requirements.txt](requirements.txt) by running the following:
```
python -m pip install -r requirements.txt
```

### 5. Obtaining Data: (Optional!)
Data will be obtained through an API by running the run_all.py file mentioned in the next step. However, if you want to manually retrieve the data, they can be downloaded from these links: 

- Food Price Inflation: https://data360files.worldbank.org/data360-data/data/FAO_CP/FAO_CP_23014.csv 

- Moderately or severely food insecure people (million) (3-year average): https://data360files.worldbank.org/data360-data/data/FAO_FS/FAO_FS_210081.csv 

- Consumer Prices, Food Indices (2015 = 100): https://data360files.worldbank.org/data360-data/data/FAO_CP/FAO_CP_23013.csv 

### 6. Run the Run all file
To run through the notebooks, run the [run_all.py](run_all.py) file

### 7. Check your result
After successfully running the pipeline these files will be created:
- [1_collect_data.ipynb](1_collect_data.ipynb)
  - food price inflation dataset: [data/raw/FAO_CP_23014.csv]( data/raw/FAO_CP_23014.csv)
  - food CPI dataset: [data/raw/FAO_CP_23013.csv](data/raw/FAO_CP_23013.csv)
  - food insecurity dataset: [data/raw/FAO_FS_210081.csv](data/raw/FAO_FS_210081.csv) 
  - [data/raw/checksums.sha256](data/raw/checksums.sha256)
- [2_assess_quality.ipynb](2_assess_quality.ipynb)
  - None (Printed outputs only)
- [3_join_datasets.ipynb](3_join_datasets.ipynb)
  - [data/processed/merged_data.csv](data/processed/merged_data.csv)
- [4_clean_data.ipynb](4_clean_data.ipynb) 
  - [data/processed/cleaned_data.csv](data/processed/cleaned_data.csv)
- [5_analysis.ipynb](5_analysis.ipynb) 
  - [results/correlation_results.csv](results/correlation_results.csv)
  - [results/change_by_inflation_group.csv](results/change_by_inflation_group.csv)
  - [results/inflation_vs_food_insecurity_change.png](results/inflation_vs_food_insecurity_change.png)


## References
### Data Sources
FAO. 2026. *Food Price Inflation.* Accessed on 22 October 2026. https://data360.worldbank.org/en/indicator/FAO_CP_23014. License: CC BY-NC-SA 3.0 IGO.

FAO. 2026. *Moderately or severely food insecure people (million) (3-year average).* Accessed on 22 October 2026. https://data360.worldbank.org/en/indicator/FAO_FS_210081. License: CC BY-NA-SA 3.0 IGO.

FAO. 2026. *Consumer Prices, Food Indices.* Accessed on 22 October 2026. https://data360.worldbank.org/en/indicator/FAO_CP_23013. License: CC BY-NC-SA 3.0 IGO.

### Data Licenses

License for all 3 Datasets: CC BY-NC-SA 3.0
