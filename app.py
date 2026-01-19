from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# State capitals data with historical context
STATES_DATA = {
    "Alabama": {
        "capital": "Montgomery",
        "reason": "Montgomery became the capital in 1846, replacing Tuscaloosa. The state legislature chose it for its central location in the state and strategic position on the Alabama River, which provided vital water transportation for commerce and communication. Interestingly, Montgomery briefly served as the first capital of the Confederate States of America in 1861 before the Confederacy moved its capital to Richmond, Virginia. The city's location made it accessible to representatives from across the state during the era of river travel.",
        "hints": [
            "Starts with 'M'",
            "Briefly served as the first Confederate capital",
            "Named after a Revolutionary War general",
            "Rhymes with 'discovery'"
        ]
,
        "hints": [
            "Starts with 'M'",
            "Briefly served as the first Confederate capital",
            "Named after a Revolutionary War general",
            "Rhymes with 'discovery'"
        ]
    },
    "Alaska": {
        "capital": "Juneau",
        "reason": "Juneau became the capital in 1906, replacing Sitka. Despite being inaccessible by road even today, Juneau was chosen due to the massive Treadwell gold mine and the Alaska-Juneau Gold Mine, which made it the economic powerhouse of Alaska at the time. The gold rush brought wealth and population, and mining interests heavily lobbied for the capital to move closer to their operations. There have been multiple attempts to move the capital to Anchorage or Wasilla (more centrally located), but voters have rejected these proposals due to the enormous cost of relocating government infrastructure."
,
        "hints": [
            "Starts with J",
            "You can only get here by boat or plane - no roads!",
            "Named after frontiersman Joe...neau",
            "Sounds like the month after May"
        ]
    },
    "Arizona": {
        "capital": "Phoenix",
        "reason": "Phoenix became the permanent capital in 1889, winning over Prescott and Tucson after years of rotating between cities. The decision was driven by Phoenix's rapid growth following the construction of irrigation canals that transformed the Salt River Valley into productive farmland. The arrival of the Southern Pacific Railroad in 1887 cemented Phoenix's importance as a transportation hub. The city's central location in the territory and its booming agricultural economy from cotton and citrus made it the obvious choice. The territorial capital had actually moved between Prescott, Tucson, and Phoenix multiple times before settling permanently."
,
        "hints": [
            "Starts with P",
            "Named after a mythical bird that rises from ashes",
            "America's hottest capital city",
            "Rhymes with 'fee nix'"
        ]
    },
    "Arkansas": {
        "capital": "Little Rock",
        "reason": "Little Rock was designated as the territorial capital in 1821, replacing Arkansas Post. French explorer Bernard de la Harpe named a rock formation along the Arkansas River 'la petite roche' (the little rock) in 1722, distinguishing it from a larger bluff upriver. This natural landmark made it an ideal river crossing and meeting point. The city's location on the Arkansas River provided crucial transportation access via steamboat, connecting it to the Mississippi River and beyond. Its position near the geographic center of the state made it accessible to citizens from all regions, and it served as the dividing line between the mountainous northwest and the flat Delta region of the southeast."
,
        "hints": [
            "Two words",
            "Tiny pebble reference",
            "On the Arkansas River",
            "Little _____"
        ]
    },
    "California": {
        "capital": "Sacramento",
        "reason": "Sacramento became the permanent capital in 1854 after the state capital moved between San Jose, Vallejo, and Benicia. The California Gold Rush of 1849 transformed Sacramento from a small settlement into a thriving city almost overnight. Situated at the confluence of the Sacramento and American Rivers, it served as the gateway to the Mother Lode gold fields. John Sutter Jr. founded the city in 1848, and it quickly became a major supply and transportation hub. The city's central location in the state, accessibility by river, and its role as the terminus for the western leg of the First Transcontinental Railroad made it the natural choice. The discovery of gold at Sutter's Mill, just 30 miles away, ensured Sacramento's economic importance."
,
        "hints": [
            "Starts with S",
            "Named after a river",
            "Gold Rush gateway city",
            "Rhymes with 'flat cement show'"
        ]
    },
    "Colorado": {
        "capital": "Denver",
        "reason": "Denver became the territorial capital in 1867, replacing Colorado City (now part of Colorado Springs). Founded in 1858 during the Pike's Peak Gold Rush, Denver's location at the confluence of Cherry Creek and the South Platte River made it a natural supply hub for mountain mining towns. The city aggressively pursued the capital designation, with civic leaders donating land and money for government buildings. Denver's central location on the High Plains, just east of the Rocky Mountains, made it accessible from all parts of the territory. The arrival of the Kansas Pacific Railway in 1870 and the Denver Pacific Railway connecting to the transcontinental railroad solidified its role as Colorado's economic and political center."
,
        "hints": [
            "Starts with D",
            "The Mile High City",
            "Named after a British duke",
            "Sounds like a brand of omelettes"
        ]
    },
    "Connecticut": {
        "capital": "Hartford",
        "reason": "Hartford became the sole capital in 1875, ending a 175-year arrangement where it alternated with New Haven as co-capitals. Founded by Dutch traders in 1623 and later settled by English Puritans in 1636, Hartford is one of America's oldest cities. The city's location on the Connecticut River made it a major port and trading center. By the mid-1800s, Hartford had become the center of America's insurance industry (earning the nickname 'Insurance Capital of the World'), which brought enormous wealth and influence. The Connecticut State House in Hartford, completed in 1878, solidified its role as the permanent seat of government. The city's central location and economic power ultimately outweighed New Haven's claims."
,
        "hints": [
            "Insurance Capital of the World",
            "Starts with H",
            "Named after a town in England",
            "Where hearts... ford the river?"
        ]
    },
    "Delaware": {
        "capital": "Dover",
        "reason": "Dover became the capital in 1777, replacing New Castle during the Revolutionary War. New Castle, located on the Delaware River near Pennsylvania, was vulnerable to British naval attacks from the Delaware Bay. Dover, situated in the center of the state and inland from the coast, offered better protection from British warships. Founded in 1683 by William Penn, Dover was laid out on orders from Penn himself, with the town square (known as The Green) specifically designed to accommodate governmental functions. The central location also made it more accessible to citizens from all three counties of Delaware, which was important for the small state's governance."
,
        "hints": [
            "Starts with D",
            "Founded by William Penn",
            "The town square is called 'The Green'",
            "Sounds like 'do for'"
        ]
    },
    "Florida": {
        "capital": "Tallahassee",
        "reason": "Tallahassee was selected as the capital in 1824 when Florida became a U.S. territory. At the time, Florida's population was concentrated in two distant cities: St. Augustine on the Atlantic coast (the old Spanish colonial capital) and Pensacola on the Gulf coast (the former capital of British West Florida). Territorial leaders literally met in the middle, choosing Tallahassee because it was roughly halfway between the two cities and accessible by horseback from both. The area had fertile land, rolling hills, and was the site of an old Apalachee Indian village called 'Tallahassee,' meaning 'old town.' Initially, the capital was just a crude log cabin in the wilderness, but its central location made it the permanent choice when Florida became a state in 1845."
,
        "hints": [
            "Native American village name",
            "Means 'old town'",
            "Literally met in the middle of the state",
            "Talla_____"
        ]
    },
    "Georgia": {
        "capital": "Atlanta",
        "reason": "Atlanta became the capital in 1868, replacing Milledgeville after the Civil War. Originally called 'Terminus' because it was the end of the Western & Atlantic Railroad line, the city was renamed Atlanta in 1845. During the Civil War, Atlanta was burned during General Sherman's 'March to the Sea' in 1864. However, its unmatched position as the junction of four major railroad lines made it essential for rebuilding the South's economy. Despite being almost completely destroyed, Atlanta rebuilt rapidly and became a symbol of the 'New South.' The city's railroad connections, central location in the state, and rapidly growing population made it the obvious choice over Milledgeville, which had been Georgia's capital since 1804 but lacked railroad access and economic significance."
,
        "hints": [
            "Burned by General Sherman",
            "Used to be called 'Terminus'",
            "Major airport hub city",
            "Starts with A"
        ]
    },
    "Hawaii": {
        "capital": "Honolulu",
        "reason": "Honolulu has served as Hawaii's capital since 1845, when King Kamehameha III moved the capital from Lahaina, Maui. The name 'Honolulu' means 'sheltered harbor' or 'calm port' in Hawaiian, referring to the protected waters of what is now known as Honolulu Harbor. This natural deep-water harbor made it the ideal location for trade and whaling ships to resupply. As the Pacific whaling industry boomed in the early 1800s, Honolulu became a crucial port. The harbor also served as a strategic military location, which later led to the establishment of Pearl Harbor nearby. When Hawaii was annexed by the United States in 1898 and became a state in 1959, Honolulu remained the capital due to its status as the economic, political, and population center of the islands."
,
        "hints": [
            "Means 'sheltered harbor' in Hawaiian",
            "On Oahu island",
            "Pearl Harbor is nearby",
            "Starts with H"
        ]
    },
    "Idaho": {
        "capital": "Boise",
        "reason": "Boise became the territorial capital in 1865, replacing Lewiston. The discovery of gold in the Boise Basin in 1862 sparked a massive gold rush that brought thousands of miners to the area. French-Canadian trappers had named the river 'Boise' (meaning 'wooded') after the cottonwood trees along its banks provided a welcome sight after crossing the desert. The city's location along the Oregon Trail made it a natural stopping point for westward migration. Additionally, Fort Boise, established in 1863, provided military protection. The combination of gold wealth, strategic location, and being more centrally located than Lewiston (which was in the far north) made Boise the clear choice for the capital."
,
        "hints": [
            "French for 'wooded'",
            "On the Oregon Trail",
            "Sounds like 'boys see'",
            "Starts with B"
        ]
    },
    "Illinois": {
        "capital": "Springfield",
        "reason": "Springfield became the capital in 1837, replacing Vandalia, thanks largely to a young legislator named Abraham Lincoln. Lincoln, along with eight other representatives known as the 'Long Nine' (all over six feet tall), lobbied intensively to move the capital from Vandalia to Springfield. They succeeded by promising to support internal improvements for other legislators' districts. Springfield's location in central Illinois made it more accessible as the state's population expanded westward. Vandalia, the original capital, was located in the southern part of the state and had become too far from the geographic center. The move also reflected the shift of political and economic power toward the central and northern regions of Illinois."
,
        "hints": [
            "Abe Lincoln lived here",
            "Home of the 'Long Nine' legislators",
            "In central Illinois",
            "Spring_____"
        ]
    },
    "Indiana": {
        "capital": "Indianapolis",
        "reason": "Indianapolis is unique among state capitals because it was specifically planned and built to be the capital from scratch. In 1820, the state legislature appointed commissioners to find a site near the geographic center of the state. They selected a location on the White River and hired surveyor Alexander Ralston, who had worked with Pierre L'Enfant on Washington D.C., to design the city. The name 'Indianapolis' literally means 'Indiana City' (combining 'Indiana' with the Greek 'polis' for city). When chosen in 1825, it was essentially wilderness with only a handful of settlers. The legislature moved from Corydon in 1825, even though the new capital was barely more than a planned grid on paper. The central location ensured equal access for citizens from all parts of the state."
,
        "hints": [
            "Built from scratch to be the capital",
            "Means 'Indiana City'",
            "Near the geographic center of the state",
            "India + napolis"
        ]
    },
    "Iowa": {
        "capital": "Des Moines",
        "reason": "Des Moines became the capital in 1857, replacing Iowa City. When Iowa became a state in 1846, Iowa City served as the capital, but it was located in the eastern part of the state. As settlers moved westward and the population spread across Iowa, the need for a more centrally located capital became apparent. The name 'Des Moines' likely comes from the French 'Rivière des Moines' (River of the Monks), named by French explorers. The city's location at the junction of the Des Moines and Raccoon Rivers provided water access and fertile land. Fort Des Moines, built in 1843, had already established the area's importance. The move westward reflected Iowa's expanding frontier and the principle that the capital should be accessible to all citizens."
,
        "hints": [
            "French river name",
            "Two rivers meet here",
            "River of the Monks",
            "_____ Moines"
        ]
    },
    "Kansas": {
        "capital": "Topeka",
        "reason": "Topeka became the capital in 1861 when Kansas achieved statehood, winning through clever political maneuvering during the 'Bleeding Kansas' era of violent disputes over slavery. Topeka was the center of the anti-slavery Free-State movement, and the first Free-State constitution was drafted there at the Constitutional Hall in 1855. When it came time to choose a permanent capital, Topeka businessmen offered generous donations including land for the capitol building and state university. Rival cities Lecompton (the pro-slavery territorial capital) and Lawrence also competed, but Topeka's central location on the Kansas River, its railroad connections, and its supporters' willingness to donate valuable land won the day. The city was named after a Kansa-Osage word meaning 'a good place to dig potatoes.'"
,
        "hints": [
            "Free-State movement center",
            "Means 'good place to dig potatoes'",
            "Starts with T",
            "To_____ on the Kansas River"
        ]
    },
    "Kentucky": {
        "capital": "Frankfort",
        "reason": "Frankfort was selected as Kentucky's capital in 1792 when it became the 15th state, winning over larger rivals Lexington and Louisville through political compromise and financial incentives. The city is named after Stephen Frank, a pioneer killed by Native Americans at a river crossing (originally called 'Frank's Ford'). Frankfort's supporters, including prominent landowner James Wilkinson, offered to provide construction materials, build public buildings, and donate land for the capitol. The location on the Kentucky River provided transportation access, and its position between the powerful cities of Lexington and Louisville made it an acceptable compromise to both factions. Despite being one of the smallest state capitals by population, Frankfort's central location and the generous offerings from its backers secured its selection."
,
        "hints": [
            "Named after someone who died at a river crossing",
            "Frank's Ford",
            "Smallest state capital by population",
            "Starts with F"
        ]
    },
    "Louisiana": {
        "capital": "Baton Rouge",
        "reason": "Baton Rouge became Louisiana's capital in 1849, replacing New Orleans, though the capital later moved back to New Orleans during the Civil War before permanently returning to Baton Rouge in 1882. The name 'Baton Rouge' (French for 'red stick') comes from a red cypress pole that marked the boundary between Native American tribal hunting grounds, observed by French explorer Pierre Le Moyne d'Iberville in 1699. While New Orleans was Louisiana's largest city and economic center, it suffered from devastating yellow fever epidemics that killed thousands in the 1840s. Baton Rouge, located on high bluffs above the Mississippi River about 80 miles upriver, offered a healthier environment and was less prone to flooding. The higher elevation and better air circulation made it less hospitable to disease-carrying mosquitoes."
,
        "hints": [
            "French for 'red stick'",
            "On high bluffs above the Mississippi",
            "80 miles upriver from New Orleans",
            "Baton _____"
        ]
    },
    "Maine": {
        "capital": "Augusta",
        "reason": "Augusta became Maine's capital in 1832, replacing Portland. When Maine separated from Massachusetts and became a state in 1820, Portland served as the initial capital. However, Portland was located in the far southern part of the state, and as Maine's population expanded northward through logging and shipbuilding, a more central location became necessary. Augusta, situated on the Kennebec River, had been an important trading post since colonial times. The city was named after Pamela Augusta Dearborn, daughter of Revolutionary War General Henry Dearborn. Its location made it accessible by water from the coast and by land from the interior. The Kennebec River provided water power for mills and access for lumber transport, making Augusta both economically important and geographically central."
,
        "hints": [
            "Named after a general's daughter",
            "On the Kennebec River",
            "Pamela _____ Dearborn",
            "Starts with A"
        ]
    },
    "Maryland": {
        "capital": "Annapolis",
        "reason": "Annapolis became Maryland's capital in 1694, replacing St. Mary's City. The city was named after Princess Anne of Denmark and Norway, who later became Queen Anne of Great Britain. Its location on the Chesapeake Bay made it an ideal deep-water port for colonial trade. During the Revolutionary War, Annapolis briefly served as the nation's capital from November 1783 to August 1784, and it was here that the Treaty of Paris was ratified, officially ending the war. The city's colonial-era Maryland State House, completed in 1779, is the oldest state capitol still in continuous legislative use and the only one that also served as the national capitol. The U.S. Naval Academy, established in Annapolis in 1845, further increased the city's importance."
,
        "hints": [
            "Named after Princess Anne",
            "U.S. Naval Academy is here",
            "On the Chesapeake Bay",
            "Anna_____"
        ]
    },
    "Massachusetts": {
        "capital": "Boston",
        "reason": "Boston has been Massachusetts' capital since colonial times and is one of the oldest cities in the United States, founded in 1630 by Puritan colonists. Named after Boston, England, the city became the capital of the Massachusetts Bay Colony and remained so when Massachusetts became a state. Boston's natural deep-water harbor made it one of the most important ports in colonial America, driving trade, shipbuilding, and fishing industries. The city played a central role in the American Revolution, hosting events like the Boston Tea Party (1773) and the Boston Massacre (1770). Boston's status as the largest city, its economic dominance, educational institutions (Harvard was founded in nearby Cambridge in 1636), and its political importance as the birthplace of American independence made any other choice for capital unthinkable."
,
        "hints": [
            "One of America's oldest cities",
            "Tea Party happened here",
            "Named after a town in England",
            "Starts with B"
        ]
    },
    "Michigan": {
        "capital": "Lansing",
        "reason": "Lansing became Michigan's capital in 1847, replacing Detroit in one of the most unusual capital selections in U.S. history. Detroit had been the territorial and state capital since 1805, but several factors led to its replacement. First, Detroit's location on the Canadian border made it vulnerable to British attack (memories of the War of 1812 were still fresh). Second, Detroit was in the far southeast corner of the state, and as Michigan's population expanded westward, a more central location was needed. The state legislature couldn't agree on Jackson or Marshall, the leading contenders, so Lansing was chosen as a last-minute compromise. At the time, Lansing was just a small settlement of a few log cabins in the wilderness! The township was barely inhabited and didn't even have a name (it was part of Lansing Township, named after Lansing, New York). The capitol building was constructed, and the government moved there in 1847."
,
        "hints": [
            "Was just a few log cabins when chosen!",
            "Named after a New York township",
            "Starts with L",
            "Rhymes with 'dancing'"
        ]
    },
    "Minnesota": {
        "capital": "Saint Paul",
        "reason": "Saint Paul became Minnesota's territorial capital in 1849 and remained so when Minnesota became a state in 1858. The city began as a settlement near Fort Snelling and was originally called 'Pig's Eye Landing' after Pierre 'Pig's Eye' Parrant, a bootlegger who operated a tavern there. Father Lucien Galtier built a log chapel in 1841 and dedicated it to Saint Paul, successfully lobbying to change the settlement's name. Saint Paul's location at the head of navigation on the Mississippi River (the northernmost point accessible to steamboats) made it a crucial transportation hub and trading post. Its rival, Minneapolis, is just across the river and actually has a larger population, but Saint Paul's earlier establishment, its steamboat landing, and political maneuvering secured its position as capital. The two cities are now known as the 'Twin Cities.'"
,
        "hints": [
            "Originally called 'Pig's Eye Landing'",
            "Named after an apostle",
            "Twin Cities",
            "Saint _____"
        ]
    },
    "Mississippi": {
        "capital": "Jackson",
        "reason": "Jackson became Mississippi's capital in 1821, replacing Natchez and later Columbia. The city was named in honor of General Andrew Jackson, who would become President in 1829 and was already famous for his victory at the Battle of New Orleans in 1815. Jackson's location near the Pearl River in the geographic center of the state made it accessible from all regions. At the time of selection, it was just a bluff called 'LeFleur's Bluff' after French-Canadian trader Louis LeFleur, who operated a trading post there. The state purchased LeFleur's land and hired Peter van Dorn to design the new capital city. During the Civil War, Jackson was burned three times (earning it the nickname 'Chimneyville'), including by Union General William T. Sherman in 1863, but it was rebuilt and remained the capital."
,
        "hints": [
            "Named after President Andrew _____",
            "On the Pearl River",
            "Used to be LeFleur's Bluff",
            "Starts with J"
        ]
    },
    "Missouri": {
        "capital": "Jefferson City",
        "reason": "Jefferson City was chosen as Missouri's capital in 1821, the same year Missouri became a state, and was named in honor of President Thomas Jefferson. At the time of its selection, it was barely more than a wilderness landing on the Missouri River with only a few families living there. The site was chosen for its central location on the Missouri River, which was the primary transportation route through the state. The location was suggested by Daniel Morgan Boone, son of the famous frontiersman Daniel Boone, and several other commissioners. Saint Louis and Saint Charles were both larger and more established cities, but Jefferson City's central position made it the compromise choice. The state purchased the land and surveyed a new city, with the capitol building completed in 1826. The Missouri River provided vital transportation before railroads, making the capital accessible from across the state."
,
        "hints": [
            "Named after Thomas _____",
            "Daniel Boone's son suggested this location",
            "On the Missouri River",
            "_____ City"
        ]
    },
    "Montana": {
        "capital": "Helena",
        "reason": "Helena became Montana's capital in 1875 after a fierce and expensive political battle, replacing Virginia City. The city began as a gold mining camp called 'Last Chance Gulch' in 1864, after four miners made a major gold strike on what they called their 'last chance' before giving up. By the 1870s, Helena had become incredibly wealthy from gold mining, producing more millionaires per capita than any other city in America at the time. When it came time to vote on the permanent capital, Helena competed against Anaconda (backed by copper king Marcus Daly) in one of the most expensive political campaigns in Montana history. Helena won the 1894 vote largely due to support from rival copper baron William Andrews Clark. The city's central location in the western mountains and its enormous wealth from gold mining made it the logical choice."
,
        "hints": [
            "Started as 'Last Chance Gulch'",
            "Had the most millionaires per capita in America",
            "Named after a saint (female)",
            "Starts with H"
        ]
    },
    "Nebraska": {
        "capital": "Lincoln",
        "reason": "Lincoln was designated Nebraska's capital in 1867, the same year Nebraska achieved statehood, and was named in honor of President Abraham Lincoln, who had been assassinated just two years earlier. Before statehood, Omaha had served as the territorial capital. However, Omaha was located in the far eastern edge of the state, and lawmakers wanted a more centrally located capital. Additionally, southern Nebraska was largely unsettled, and designating a capital there would encourage westward settlement and development. The site chosen was the village of Lancaster in a sparsely populated area of salt flats. The name was changed to Lincoln, despite opposition from some Democrats who disliked honoring the Republican president. Lincoln's selection was strategic: it opened up the southern part of Nebraska for development while Omaha remained the commercial center."
,
        "hints": [
            "Named after President Abraham _____",
            "Honored an assassinated president",
            "Used to be called Lancaster",
            "Starts with L"
        ]
    },
    "Nevada": {
        "capital": "Carson City",
        "reason": "Carson City became Nevada's capital when the territory was organized in 1861 and remained so when Nevada achieved statehood in 1864. The city was named after the famous frontiersman Kit Carson, who had guided John C. Frémont's expedition through the area in the 1840s. Carson City's location in the Eagle Valley, at the base of the Sierra Nevada mountains, placed it adjacent to the incredibly rich Comstock Lode silver deposit discovered in 1859. This was one of the richest silver strikes in history, producing over $300 million in silver and gold. The proximity to this enormous wealth, combined with the city's position on the California Trail and later the Virginia and Truckee Railroad, made it the natural choice for capital. The city's founder, Abraham Curry, had wisely set aside land for a future capitol building, anticipating its selection."
,
        "hints": [
            "Named after Kit _____",
            "Near the Comstock Lode silver mine",
            "On the California Trail",
            "_____ City"
        ]
    },
    "New Hampshire": {
        "capital": "Concord",
        "reason": "Concord became New Hampshire's capital in 1808, replacing Portsmouth. For over a century, the state legislature had moved between various towns, but Portsmouth, located on the Atlantic coast, had been the most frequent meeting place. As New Hampshire's population expanded inland and northward, Portsmouth became too far from the geographic center of the state. Concord, located on the Merrimack River in the south-central part of the state, offered a compromise location accessible to representatives from all regions. The name 'Concord' was chosen to represent the peaceful resolution of a boundary dispute with the neighboring town of Bow. The city's location on the Merrimack River provided water power for mills and made it an important manufacturing center, while its central position made it the logical choice for government."
,
        "hints": [
            "Has a very peaceful name",
            "On the Merrimack River",
            "Opposite of discord",
            "Starts with C"
        ]
    },
    "New Jersey": {
        "capital": "Trenton",
        "reason": "Trenton became New Jersey's capital in 1790, though the state legislature had previously met in various cities including Perth Amboy and Burlington. The city is named after William Trent, a colonial merchant who established a settlement there in 1719. Trenton's location on the Delaware River, strategically positioned between New York City and Philadelphia, made it commercially important. The city gained historical significance during the Revolutionary War when George Washington crossed the Delaware River and won the crucial Battle of Trenton on December 26, 1776, boosting American morale after a series of defeats. This victory is commemorated in the famous painting 'Washington Crossing the Delaware.' Trenton's central location in the state, its historical importance, and its transportation access via the Delaware River made it the ideal choice for capital."
,
        "hints": [
            "Washington crossed the Delaware here",
            "Named after William _____",
            "Famous Revolutionary War battle site",
            "Starts with T"
        ]
    },
    "New Mexico": {
        "capital": "Santa Fe",
        "reason": "Santa Fe is the oldest state capital in the United States, founded by Spanish colonists in 1610 (a decade before the Pilgrims landed at Plymouth Rock). The city's name means 'Holy Faith' in Spanish. Santa Fe served as the capital of the Spanish province of Nuevo México, then the Mexican territory of Santa Fe de Nuevo México after 1821, and finally as the U.S. territorial and state capital. The city sits at 7,000 feet elevation in the Sangre de Cristo foothills, making it the highest state capital in the U.S. Santa Fe was the terminus of the famous Santa Fe Trail, which brought American traders from Missouri starting in 1821. When the U.S. acquired New Mexico after the Mexican-American War in 1848, Santa Fe's 240 years of history as the regional capital, its cultural significance, and its established governmental infrastructure made keeping it as capital the obvious choice."
,
        "hints": [
            "The oldest state capital in the US!",
            "Spanish for 'Holy Faith'",
            "Founded in 1610 - before Plymouth Rock!",
            "Starts with S"
        ]
    },
    "New York": {
        "capital": "Albany",
        "reason": "Albany became New York's permanent capital in 1797, though it had been used as the meeting place for the legislature since 1777. The city is one of the oldest surviving European settlements in the United States, originally established by the Dutch in 1614 as Fort Nassau, then as Fort Orange in 1624, before being renamed Albany after the Duke of Albany (later King James II) when the English took control in 1664. Albany's location on the Hudson River, about 150 miles north of New York City, made it accessible by water while being safer from naval attacks during the Revolutionary War. The location served as a political compromise between the powerful interests of New York City and the upstate regions. The completion of the Erie Canal in 1825, which connected Albany to Buffalo and the Great Lakes, transformed Albany into a major transportation hub and solidified its importance as the state capital."
,
        "hints": [
            "Named after the Duke of _____",
            "On the Hudson River",
            "Upstate location",
            "Starts with A"
        ]
    },
    "North Carolina": {
        "capital": "Raleigh",
        "reason": "Raleigh is one of the few state capitals that was specifically planned and built to be the capital, similar to Washington D.C. In 1788, the state legislature decided to purchase land and build a new capital city rather than choosing an existing town. The site was selected in Wake County because it was near the geographic center of the state. Previous capitals had been Bath, Edenton, New Bern, and others, but none were centrally located. The new city was named after Sir Walter Raleigh, who established the famous 'Lost Colony' at Roancho Island in the 1580s and is considered a founder of English settlement in North Carolina. The state purchased 1,000 acres of land from Joel Lane, a tavern keeper, for £1,378. Surveyor William Christmas laid out the city in a grid pattern, and the legislature first met there in 1794, even though the capitol building was still under construction."
,
        "hints": [
            "Named after Sir Walter _____",
            "Built from scratch as the capital",
            "A planned city like Washington D.C.",
            "Starts with R"
        ]
    },
    "North Dakota": {
        "capital": "Bismarck",
        "reason": "Bismarck became the capital of Dakota Territory in 1883, replacing Yankton in what is now South Dakota. The city had been founded in 1872 as 'Edwinton' (after Edwin Johnson, engineer for the Northern Pacific Railway) but was renamed 'Bismarck' in 1873 in honor of German Chancellor Otto von Bismarck. This renaming was a deliberate strategy to attract German investment in the Northern Pacific Railway and encourage German immigration to the area. The tactic worked: the publicity from the name attracted German capital and settlers. Bismarck's location on the Missouri River made it a vital transportation hub for steamboats, and when the Northern Pacific Railway reached the city in 1873, its importance was cemented. When Dakota Territory split into North and South Dakota in 1889, Bismarck became North Dakota's state capital due to its central location and railroad connections."
,
        "hints": [
            "Named after German Chancellor Otto von _____",
            "On the Missouri River",
            "Named to attract German investors",
            "Starts with B"
        ]
    },
    "Ohio": {
        "capital": "Columbus",
        "reason": "Columbus was chosen as Ohio's capital in 1812, replacing Chillicothe and Zanesville, which had both served as temporary capitals. The city was specifically planned to be the state capital and didn't even exist when it was selected - it was just a forested area on the east bank of the Scioto River called 'Franklinton' on the opposite shore. The site was chosen because it was near Ohio's geographic center, making it equally accessible to citizens from all parts of the state. The city was named after Christopher Columbus, and a group of prominent landowners donated land for the capitol building and other state buildings to ensure their investment in the area would pay off. The combination of the Scioto River for transportation, the National Road (America's first major highway) passing through in 1833, and later the Ohio and Erie Canal made Columbus a major transportation hub."
,
        "hints": [
            "Named after Christopher _____",
            "Near the geographic center of Ohio",
            "On the Scioto River",
            "_____ Columbus (first name)"
        ]
    },
    "Oklahoma": {
        "capital": "Oklahoma City",
        "reason": "Oklahoma City became the state capital in 1910, replacing Guthrie, in one of the most controversial capital moves in U.S. history. When Oklahoma became a state in 1907, Guthrie was designated the capital. However, Oklahoma City's supporters, including the powerful railroad interests, wanted the capital moved to the larger, more centrally located Oklahoma City. In 1910, Governor Charles Haskell and his allies called a special election on June 11, but they did so with minimal notice and much of the voting occurred irregularly. The measure passed, and on June 12, 1910 - literally overnight - state employees loaded government records onto trucks and moved them to Oklahoma City. Guthrie residents woke up to find they were no longer the capital! The Oklahoma Supreme Court later upheld the move. Oklahoma City's larger population, central location, and railroad connections justified the change, despite the questionable methods used to achieve it."
,
        "hints": [
            "Controversial overnight move!",
            "Government records stolen from Guthrie",
            "Two words",
            "_____ City"
        ]
    },
    "Oregon": {
        "capital": "Salem",
        "reason": "Salem became Oregon's capital in 1855, replacing Oregon City. The territorial legislature had bounced between Oregon City, Salem, and Corvallis multiple times before settling permanently on Salem. The name 'Salem' comes from the Hebrew word 'shalom,' meaning 'peace.' Salem's location in the heart of the fertile Willamette Valley, which held the majority of Oregon's population, made it the natural choice. The city sits on the Willamette River, providing water transportation access. Oregon City, the original capital, was located too far north and in a geographically restricted area surrounded by cliffs. Corvallis was too small. Salem offered a compromise: centrally located, accessible by river, and situated in the agricultural heartland where most settlers had established farms. The decision became final when Oregon achieved statehood in 1859."
,
        "hints": [
            "Hebrew word for 'peace'",
            "In the Willamette Valley",
            "Rhymes with 'harem'",
            "Starts with S"
        ]
    },
    "Pennsylvania": {
        "capital": "Harrisburg",
        "reason": "Harrisburg became Pennsylvania's capital in 1812, replacing Lancaster, which had replaced Philadelphia in 1799. The city is named after John Harris Sr., who established a trading post and ferry service at the site in 1705. Harrisburg's position on the east bank of the Susquehanna River made it a crucial transportation hub. The Susquehanna was one of the longest rivers on the East Coast, providing access from the Chesapeake Bay all the way into central Pennsylvania. The city's central location made it equally accessible from Philadelphia in the east and Pittsburgh in the west. Philadelphia, the original capital, was too far east and vulnerable to British attack during the War of 1812. Lancaster served well but was still in the eastern part of the state. Harrisburg's river access, central position, and growing importance as a transportation hub made it the ideal permanent choice."
,
        "hints": [
            "Named after John _____ Sr.",
            "On the Susquehanna River",
            "Sounds like someone who's hairy",
            "Harris_____"
        ]
    },
    "Rhode Island": {
        "capital": "Providence",
        "reason": "Providence became Rhode Island's sole capital in 1900, ending a 220-year arrangement where the state legislature alternated between meeting in Providence, Newport, Bristol, East Greenwich, and South Kingstown. Founded in 1636 by Roger Williams after he was banished from the Massachusetts Bay Colony for his religious views, Providence was named for 'God's merciful Providence.' Williams established it as a haven for religious freedom. By the late 1800s, Providence had grown into Rhode Island's largest city and industrial center, powered by textile mills along the Providence River. Newport, the main rival, had been devastated economically when the British occupied it during the Revolutionary War, and it never fully recovered its former prominence. The construction of a new State House in Providence (completed in 1904) with one of the largest self-supporting marble domes in the world symbolized Providence's status as the permanent capital."
,
        "hints": [
            "Founded by Roger Williams",
            "Named for 'God's merciful _____'",
            "Textile mill city",
            "Starts with P"
        ]
    },
    "South Carolina": {
        "capital": "Columbia",
        "reason": "Columbia was specifically planned and built to be South Carolina's capital in 1786, similar to Washington D.C. The city didn't exist before being chosen as the capital. Before Columbia, Charleston (then called Charles Town) had been the colonial and state capital since 1670. However, after the Revolutionary War, residents from the interior 'upcountry' (the western part of the state) demanded a more centrally located capital. Charleston, on the Atlantic coast, was too far from the growing inland population. The state legislature decided to build a new capital city near the geographic center of the state, along the Congaree River. The name 'Columbia' was chosen as a poetic reference to Christopher Columbus and was a popular personification of America at the time. The city was carefully planned with wide streets in a grid pattern. Tragically, Columbia was burned by General Sherman's Union troops in 1865 during the Civil War, destroying much of the city."
,
        "hints": [
            "Named after Christopher Columbus (poetically)",
            "Burned by General Sherman in 1865",
            "Built from scratch as a planned capital",
            "Starts with C"
        ]
    },
    "South Dakota": {
        "capital": "Pierre",
        "reason": "Pierre (pronounced 'peer') became South Dakota's capital in 1889 when the Dakota Territory was split into North and South Dakota. The city is named after Pierre Chouteau Jr., a fur trader with the American Fur Company. When it came time to select the capital, Pierre was a small frontier town on the Missouri River, but it had several advantages. The city's location on the east bank of the Missouri River placed it near the geographic center of the state. More importantly, Pierre's supporters engaged in aggressive lobbying and offered generous land donations to secure the capital. The railroad companies also supported Pierre because of their investments in the area. Rival cities like Huron, Watertown, and Sioux Falls were also candidates, but Pierre's central location (though it meant the capital would be in a sparsely populated area) and the financial incentives offered by its supporters won the day. Today, Pierre remains one of the smallest state capitals by population."
,
        "hints": [
            "French fur trader's name",
            "On the Missouri River",
            "Pronounced 'peer'",
            "Starts with P"
        ]
    },
    "Tennessee": {
        "capital": "Nashville",
        "reason": "Nashville became Tennessee's permanent capital in 1843, though it had been chosen as the capital once before in 1812. Tennessee's capital had a complicated history, moving between Knoxville (1796), Nashville (1812), Knoxville again (1817), Murfreesboro (1818), and finally Nashville permanently in 1826, with the decision confirmed in 1843. The city was named after Revolutionary War hero General Francis Nash. Nashville's location on the Cumberland River in middle Tennessee made it accessible by water transportation. The city's position made it a natural meeting point between East Tennessee (which favored Knoxville) and West Tennessee (which wanted Memphis). By the 1840s, Nashville had grown into a major commercial center and river port. During the Civil War, Nashville fell to Union forces in 1862 and remained occupied, serving as a major Union supply center. Despite this, it remained Tennessee's capital after the war and grew into the cultural and economic center known today as 'Music City.'"
,
        "hints": [
            "Named after Revolutionary War General Francis _____",
            "Known as Music City today",
            "On the Cumberland River",
            "Nash_____"
        ]
    },
    "Texas": {
        "capital": "Austin",
        "reason": "Austin became the capital of the Republic of Texas in 1839 and remained so when Texas joined the United States in 1845. The city was named after Stephen F. Austin, known as the 'Father of Texas,' who brought the first American settlers to Mexican Texas in the 1820s. Before Austin, Houston had served as the temporary capital. President Mirabeau B. Lamar personally selected the site, which was then just a tiny settlement called Waterloo on the Colorado River. Lamar chose it for its beautiful location among rolling hills, its position on the frontier (which he hoped would encourage westward expansion), and its central location in the settled part of Texas. The decision was controversial - Houston wanted to keep the capital, and many thought the site was too far west and vulnerable to Native American and Mexican attacks. In fact, in 1842, the Texas Congress temporarily moved the capital back to Houston during a Mexican invasion scare, but President Sam Houston had to literally raid Austin to steal the government archives. Austin residents fought back, and in the 'Archive War,' they defended their city's status as capital."
,
        "hints": [
            "Named after the 'Father of Texas'",
            "Stephen F. _____ ",
            "Was capital of the Republic of Texas",
            "Starts with A"
        ]
    },
    "Utah": {
        "capital": "Salt Lake City",
        "reason": "Salt Lake City has been Utah's capital since 1858 when the territorial legislature first met there, and it remained the capital when Utah achieved statehood in 1896. The city was founded in 1847 by Brigham Young and members of the Church of Jesus Christ of Latter-day Saints (Mormons) after their exodus from Illinois. When Brigham Young first saw the Salt Lake Valley, he reportedly said, 'This is the right place,' and that's where they established their settlement. The city was carefully planned with wide streets in a grid pattern radiating from Temple Square, where the Salt Lake Temple was built. Salt Lake City's selection as capital was natural: it was the center of Mormon settlement, the largest city in the territory, and the location of the church's headquarters. The city is named after the nearby Great Salt Lake, a massive saltwater lake with no outlet. The city's position between the Wasatch Mountains and the Great Salt Lake made it a natural gathering place for settlers moving west."
,
        "hints": [
            "Mormon settlement center",
            "Named after a nearby salty lake",
            "Brigham Young's city",
            "_____ Lake City"
        ]
    },
    "Vermont": {
        "capital": "Montpelier",
        "reason": "Montpelier became Vermont's permanent capital in 1805, though the state legislature had met there since 1808. Before then, the legislature met in various locations throughout Vermont. The city's name comes from Montpellier, France, chosen to honor French assistance during the Revolutionary War (the spelling was later simplified). Montpelier's location on the Winooski River in the geographic center of Vermont made it accessible from all parts of the state. What makes Montpelier unique is that it's the smallest state capital by population in the United States, with only about 8,000 residents today. The city never developed into a major industrial or commercial center, remaining a small town focused on government. When the statehouse was being designed in the 1830s, no railroads ran through Montpelier, and some questioned whether such a small town should remain the capital. However, its central location and the presence of the State House kept Montpelier as capital despite its small size."
,
        "hints": [
            "The smallest state capital by population!",
            "Named after a French city",
            "On the Winooski River",
            "Mont_____"
        ]
    },
    "Virginia": {
        "capital": "Richmond",
        "reason": "Richmond became Virginia's capital in 1780, replacing Williamsburg. The move occurred during the Revolutionary War when Governor Thomas Jefferson and the legislature decided that Williamsburg was too vulnerable to British naval attacks from the James River and Chesapeake Bay. Richmond, located about 50 miles inland on the James River, offered better protection while still being accessible by water. The city is named after Richmond upon Thames in England. Richmond's more central location in the state also made it more accessible to Virginia's westward-expanding population. During the Civil War, Richmond served as the capital of the Confederate States of America from 1861 to 1865, making it a major target for Union forces. The city endured a 10-month siege (the Siege of Petersburg) and was evacuated and burned in April 1865 when Confederate forces retreated. Despite the destruction, Richmond was rebuilt and remained Virginia's capital, growing into a major industrial and commercial center."
,
        "hints": [
            "Named after an English town",
            "Was the Confederate capital during Civil War",
            "On the James River",
            "Starts with R"
        ]
    },
    "Washington": {
        "capital": "Olympia",
        "reason": "Olympia became the capital of Washington Territory in 1853, chosen over other contenders like Steilacoom and Vancouver. The city is located at the southern end of Puget Sound, providing excellent access to the protected waters of the Sound and to the Pacific Ocean. The name 'Olympia' was chosen by early settler Edmund Sylvester, who named it after the nearby Olympic Mountains, which were visible from the town. Those mountains had been named by English explorer Captain John Meares in 1788, who thought they looked like a fitting home for the Greek gods of Mount Olympus. Olympia's supporters, particularly Isaac Stevens (the first territorial governor), actively promoted it as the capital. The city's location on Budd Inlet provided a natural deep-water port for ships, while being in the southern part of the territory made it more accessible to the larger population centers of the time. When Washington became a state in 1889, Olympia remained the capital despite being smaller than Seattle, Tacoma, and Spokane."
,
        "hints": [
            "Where the Greek gods reside! (according to the mountain name)",
            "Named after the Olympic Mountains",
            "On Puget Sound",
            "Starts with O"
        ]
    },
    "West Virginia": {
        "capital": "Charleston",
        "reason": "Charleston became West Virginia's permanent capital in 1885, but only after a tumultuous back-and-forth with Wheeling. When West Virginia was formed by breaking away from Virginia during the Civil War in 1863, Wheeling (located in the northern panhandle) served as the first capital. However, Wheeling was in the far northern tip of the state, making it inaccessible to many residents. In 1870, the capital moved to Charleston, which was more centrally located. But in 1875, it moved back to Wheeling! Finally, in 1885, voters decided permanently in favor of Charleston. The city is named after Charles Clendenin, whose father founded the settlement in 1788. Charleston's location on the Kanawha River in the Kanawha Valley made it accessible and economically important. The area had valuable natural resources: salt deposits (the Kanawha Salines were the nation's major salt producer in the early 1800s), coal, natural gas, and oil. These industries brought prosperity and population to Charleston, justifying its role as the state's political center."
,
        "hints": [
            "Moved back and forth with Wheeling",
            "On the Kanawha River",
            "Salt and coal city",
            "Starts with C"
        ]
    },
    "Wisconsin": {
        "capital": "Madison",
        "reason": "Madison was chosen as Wisconsin's territorial capital in 1836, even though the city didn't actually exist yet - it was just wilderness around Four Lakes (now known as Lake Mendota, Lake Monona, Lake Waubesa, and Lake Kegonsa). The city is named after President James Madison, who had died just a month before the selection. Territorial judge James Doty owned land on an isthmus between Lake Mendota and Lake Monona, and he lobbied heavily for this location to be chosen as the capital, which would make his land valuable. He reportedly wined and dined legislators and offered them choice lots in the proposed new city. The location was chosen for several reasons: it was roughly between Milwaukee (the growing commercial center on Lake Michigan) and the lead mining region in southwestern Wisconsin. The isthmus location between two beautiful lakes made it naturally defensible and provided an attractive setting. The first territorial legislature met in Madison in 1838 in a hastily constructed building, and the city slowly grew around the capitol. When Wisconsin became a state in 1848, Madison remained the capital."
,
        "hints": [
            "Named after President James _____",
            "Built on an isthmus",
            "Between two lakes",
            "Starts with M"
        ]
    },
    "Wyoming": {
        "capital": "Cheyenne",
        "reason": "Cheyenne became Wyoming's territorial capital in 1869, just three years after the city was founded in 1867. The city is named after the Cheyenne Native American tribe. Cheyenne's selection as capital was entirely due to the transcontinental railroad. When the Union Pacific Railroad reached the area in 1867 during construction of the First Transcontinental Railroad, the city was established as a railroad stop and quickly became known as the 'Magic City of the Plains' because it grew so rapidly. Within months, it had thousands of residents. The railroad made Cheyenne easily accessible from anywhere in the country, which was crucial for a remote territory. When it came time to choose a territorial capital, Cheyenne's railroad connection made it the obvious choice - no other Wyoming town could compete with its transportation access and rapid growth. Other early settlements like South Pass City (a gold mining town) couldn't match Cheyenne's connectivity. When Wyoming became a state in 1890, Cheyenne remained the capital, and its famous frontier character earned it the nickname 'Frontier Days' city."
,
        "hints": [
            "The 'Magic City of the Plains'",
            "On the transcontinental railroad",
            "Named after a Native American tribe",
            "Starts with C"
        ]
    }
}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/states')
def get_all_states():
    """Get all states and their capitals"""
    return jsonify(STATES_DATA)


@app.route('/api/random')
def get_random_state():
    """Get a random state for quiz"""
    state = random.choice(list(STATES_DATA.keys()))
    return jsonify({
        "state": state,
        "capital": STATES_DATA[state]["capital"],
        "reason": STATES_DATA[state]["reason"],
        "hints": STATES_DATA[state]["hints"]
    })


@app.route('/api/state/<state_name>')
def get_state(state_name):
    """Get specific state information"""
    if state_name in STATES_DATA:
        return jsonify({
            "state": state_name,
            "capital": STATES_DATA[state_name]["capital"],
            "reason": STATES_DATA[state_name]["reason"]
        })
    return jsonify({"error": "State not found"}), 404


if __name__ == '__main__':
    app.run(debug=True, port=5000)
