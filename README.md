<h1> Final-Project </h1>

Final project for EAPS507. The project is focused on analyzing the relationship between agriculture and forest land use in Indiana.



<h3> Research Question: </h3>



What, if any, correlation is there between cultivated crop land and forest land throughout counties in Indiana from 1985 - 2025?



Agriculture and forestry both play an important role in the economy of Indiana. Agriculture contributes approximately $35 billion USD and more than 94,000 jobs to the Indiana economy, while forestry supports 70,000 jobs (\*About Indiana agriculture\* 2026). Timberland in Indiana has increased from 3.896 million acres to 4.604 million acres between 1967 and 2019, with 3.97 million of those acres being privately owned (\*Indiana Forest facts\* 2026). Medley et al. (2003) found using aerial imagery that from 1935-1984, agricultural land decreased by 6% while forest land increased by 9% in Isreal, Ohio, with agricultural loss only being partially responsible for the increase in forested land. The USDA Forest Service's 2010 report "Area Changes in U.S. Forests and Other Major Land Uses, 1982 to 2002, With Projections to 2062" also found that a minor increase in forest land use resulting agriculture loss, with more significant gains from pasture land and losses from urban development throughout the USDA Forest Service's North region. This study showed though however that gains in forest land from lost agriculture land increased in the North region, with a change from 70k acres between 1982-1987 to 303k acres between 1992-1997; with the changes in part being explained by the Conservation Reserve Program (CRP) (Alig et al., 2010). This research will examine counties within Indiana to analyze the trend between agricultural and forest land from 1985-2025. Understanding the relationship between agricultural and forest land,  is important as both land uses have major impacts on the economy and environment of Indiana. Analysis will be localized to a per county level, with the notebook analyzing one county at a time; to analyze a new county, one can restart the notebook and select a new county. Analysis is kept at the county level to limit the data size that needs to be loaded. The analysis is conducted via a two-sided signficance test of the slope estimate from the SLR model between the forest classes group and agriculture classes group.



<h3> Data Sources: </h3>



The primary dataset for this study is the United States Geological Survey (USGS) NLCD Land Cover dataset. The USGS NLCD dataset utilizes Landsat satellite data to provide six annual data products for 1985-2025; land cover, land cover change, land cover confidence, fractional impervious surface, impervious descriptor, and spectral change (2024). The data can be access through multiple methods, with common ways being download through the Multi-Resolution Land Characteristics (MRLC) viewer, accessing the AWS S3 bucket, and through the Google Earth Engine (GEE) community catalog. In this study, the dataset will be accessed through the Google Earth Engine community catalog (Roy et al., 2026). The land cover dataset is used as the primary dataset for this study; categorical, land cover includes 20 classes covering water, developed, barren, forest, shrubland, herbaceous, planted/cultivated, and wetland land cover types (see Table 1.1). The annual land cover dataset covers the continental US with a 30m spatial resolution, data is stored as UINT8, and assigns a value of 250 for no data (Roy, 2026). The NLCD land cover dataset uses the WGS 84 geographic coordinate system and Albert Conic Equal Area projection.



In addition to the NLCD Land Cover dataset, the dataset "EDW Counties for the United States" was used from the ArcGIS Community Catalog for Indiana state county boundaries. The Enterprise Data Warehouse (EDW) county dataset includes counties throughout the US in the NAD83 geographic coordinate system; the dataset is published by the US Forest Service (USFS) Region 01 (\*EDW Counties\* 2018). In ArcGIS, counties belonging to Indiana were selected and exported as a layer. These counties were then exported as a GeoJSON file using "Features to JSON" in ArcGIS Pro, with the options for "Output to GeoJSON" and "Project to WGS84" selected. The GeoJSON as such uses the WGS86 geographic coordinate system. This dataset also contains the area in acres of each county, this was used to make sure the clipping of each county was done correctly.



<h3> References </h3>



Indiana Department of Natural Resources. (2026, March 9). \*Indiana Forest facts\*. DNR. https://www.in.gov/dnr/forestry/forest-facts



Indiana State Department of Agriculture. (2026, July 10). \*About Indiana agriculture\*. ISDA. https://www.in.gov/isda/about/about-indiana-agriculture/



Medley, K. E., Pobocik, C. M., \& Okey, B. W. (2003). \*Historical changes in forest cover and land ownership in a Midwestern U.S. landscape\*. Annals of the Association of American Geographers, 93(1), 104–120. https://doi.org/10.1111/1467-8306.93108



Multi-Resolution Land Characteristics (MRLC) Consortium. (n.d.). \*National Land Cover Database Class Legend and description\*.  Multi-Resolution Land Characteristics (MRLC) Consortium. https://www.mrlc.gov/data/legends/national-land-cover-database-class-legend-and-description



Pacific Northwest Research Statement, Alig, R. J., Plantinga, A. J., Haim, D., \& Todd, M., \*Area changes in U.S. forests and other major land uses, 1982 to 2002, with projections to 2062 (2010)\*. Portland, Oregon; U.S. Dept. of Agriculture, Forest Service, Pacific Northwest Research Station.



Roy, S. (2026, August 17). Annual NLCD land cover dataset. awesome-gee-community-catalog. https://gee-community-catalog.org/projects/annual\_nlcd/







Roy, S., Majumdar, S., \& Swetnam, T. L. (2026). \*A community data commons for equitable Earth science\*. Earth's Future, 14, e2026EF009796. https://doi.org/10.1029/2026EF009796



United States Geological Survey. (2024, September 26). \*Annual national land cover database\*. USGS. https://www.usgs.gov/centers/eros/science/annual-national-land-coverdatabase#overview



USFS Region 01. (2018, July). EDW Counties. ArcGIS. https://www.arcgis.com/home/item.html?id=2c9fde94481d4e7ba68724761672fd6f#overview



<h3> Setup </h3>

* Download Final.ipynb, All\_Indiana\_Counties.geojson, analysis\_functions.py, and data\_functions.py in the same folder (note: It may be beneficial to upload the folder to the Purdue RCAC Scholar cluster, this has been found to be the best way to run the notebook. To do this, download the listed files, organize them in one folder, go to the Purdue RCAC Scholar https://www.rcac.purdue.edu/compute/scholar, launch the gateway, start an interactive jupter notebook session, upload all the files in the folder, and run the notebook. This can be done using the Python 3 (ipykernel), the modules needed can be imported using the commented pip install command)
* Install the modules in Final.ipynb
* Set up a Google Earth Engine account and create a project (note: a free GEE project can be created)
* Authenticate the notebook and connect it to the project
* Run through the cells in the Final.ipynb notebook, the only manual input required is the selection of the county to analyze



<h3> Folders </h3>



data

* Contains the GeoJSON file for all Indiana counties, this is the only dataset that must be downloaded locally from GitHub



Figures

* Contains the Observed Y vs. Observed X plot with SLR model, the Residual vs. Observed X plot, and the Change in NLCD Land Cover classes Bar Chart



modules

* Contains the data\_functions.py module which contains functions that were created to be used in processing the data and the analysis\_functions.py module which contains functions that were created to be used in analyzing the data.



notebooks

* Contains the Final.ipynb notebook which contains the main code block to be run for analysis.



requirements.txt

* Contains the environment requirements

