import requests #to get data from the doc
from bs4 import BeautifulSoup #to scrape the data and make sense of it
import matplotlib.pyplot as plt #to plot the characters 

def decode_message(url):
    try:
        with requests.get(url) as response:
            response.raise_for_status()
            text = BeautifulSoup(response.text, "html.parser") #getting the text
    except:
        print(f"Error opening URL")

    values = []
    for table in text.find_all("table"): #look for html table tag
        rows = []
        for tr in table.find_all("tr")[1:]: #html tr/td tags for rows and cells of table 
            cells = [td.get_text(strip=True) for td in tr.find_all("td")]
            rows.append(cells) #add data to the row
        values.append(rows) #add the row to the collected data

    fig, ax = plt.subplots() #plot characters on the screen

    #no max value so scale up as needed
    max_x = 0
    max_y = 0
    for table in values:
        for row in table:
            x, char, y = row #assume data is always [x-coord, character, y-coord]

            x = int(x) #matplot expects int
            y = int(y)

            ax.text(x,y,char, fontsize=10) #change fontsize as needed
            max_x = max(max_x, x) #compare max values 
            max_y = max(max_y, y)

    ax.set_xlim(0, max_x + 40) #adjust the size as needed to fit 
    ax.set_ylim(0, max_y + 40)
    
    plt.show() #show characters on the plot, opens a window
    return 



url = "https://docs.google.com/document/d/e/2PACX-1vTMOmshQe8YvaRXi6gEPKKlsC6UpFJSMAk4mQjLm_u1gmHdVVTaeh7nBNFBRlui0sTZ-snGwZM4DBCT/pub"

url = "https://docs.google.com/document/d/e/2PACX-1vRPzbNQcx5UriHSbZ-9vmsTow_R6RRe7eyAU60xIF9Dlz-vaHiHNO2TKgDi7jy4ZpTpNqM7EvEcfr_p/pub"

decode_message(url)