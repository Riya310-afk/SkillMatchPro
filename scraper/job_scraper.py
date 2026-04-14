def scrape_jobs():
    try:
        url = "https://remoteok.com/remote-dev-jobs"
        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        jobs = []

        for row in soup.find_all("tr", class_="job"):
            title = row.find("h2")
            if title:
                jobs.append(title.text.strip())

        if jobs:
            return jobs[:10]

    except:
        pass

    return [
        "Python Developer",
        "Data Analyst",
        "Machine Learning Engineer"
    ]