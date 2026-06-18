from dotenv import load_dotenv
import os
from pathlib import Path
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

print("Current directory:", os.getcwd())

for proxy_var in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"):
    os.environ.pop(proxy_var, None)

loaded = load_dotenv(dotenv_path=Path(__file__).parent / ".env")
print("load_dotenv returned:", loaded)

def main():
    print("HELLO NEWBIE")
    information = (
    """Dennis Nicolaas Maria Bergkamp (Dutch pronunciation: [ˈdɛnəz ˈbɛr(ə)xkɑmp] ⓘ; born 10 May 1969) is a Dutch professional football coach and former player. Originally a wide midfielder, Bergkamp was moved to main striker while still a teenager and then played as a deeper lying forward for the remainder of his career.

Bergkamp was born in Amsterdam and played as an amateur in the lower leagues. He was spotted by Ajax at age 11 and made his professional debut in 1986. Prolific form led to an international call-up with the Netherlands in 1990, attracting the attention of several European clubs. Bergkamp signed for Italian club Inter Milan in 1993, where he had two underwhelming seasons. After joining Arsenal in 1995, he rejuvenated his career, helping the club to win three Premier League titles (one unbeaten), three FA Cup trophies, and reach the 2006 UEFA Champions League final. Despite noting a desire to not go into coaching, Bergkamp served as an assistant at Ajax between 2011 and 2017.

With the Netherlands national team, Bergkamp was selected for Euro 1992, where he impressed, scoring three goals as his country reached the semi-finals.[4] At the 1998 FIFA World Cup, he scored a memorable winning goal in the final minute of the quarter-final against Argentina which has been regarded as one of the greatest FIFA World Cup goals.[5] Bergkamp surpassed Faas Wilkes's record to become the country's top scorer of all time in 1998, a record later eclipsed by Patrick Kluivert, Klaas-Jan Huntelaar, Robin van Persie, and Memphis Depay.

Bergkamp has been described by Jan Mulder as having "the finest technique" of any Dutch international[6] and a "dream for a striker" by teammate Thierry Henry.[7] Bergkamp finished third twice in the FIFA World Player of the Year award and was selected by Pelé as one of the FIFA 100 greatest living players. He is widely regarded as one of the greatest players of his generation,[8] one of the greatest players in Premier League history and amongst Ajax's and Arsenal's greatest ever players.[9][10][11][12] In 2007, he was inducted into the English Football Hall of Fame, the first and only Dutch player ever to receive the honour. Bergkamp was inducted into the Premier League Hall of Fame in 2021. In 2017, Bergkamp's goal against Newcastle United in 2002 was voted as the best Premier League goal in the league's 25-year history: it involved a flick around Newcastle defender Nikos Dabizas before the ball was calmly sent into the net.[13][14]"""
    )
    summary_template = """given the information {information} about a person I want you to create:
    1.A short summary
    2.Two interesting facts about them"""
    summary_prompt_template = PromptTemplate(input_variables=["information"], template=summary_template)

    #llm = ChatGoogleGenerativeAI(temperature=0, model="gemini-3.1-flash-lite")
    llm=ChatOllama(temperature=0,model="gemma3:270m")
    chain = summary_prompt_template | llm
    
    response = chain.invoke(input={"information": information})
    print(response.content)

if __name__=="__main__":
    main()
