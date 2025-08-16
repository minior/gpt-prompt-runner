#! python3

import pyautogui, logging, pyperclip, os, time, sys, gui
os.chdir(r"C:\Users\mrmin\Documents\Coding\Python\plan_prompts_automation")
logging.basicConfig(filename='logging.txt', level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

rolename, companyname = gui.get_user_input()

# customisable prompts
prompt_one = "I have done a 30/60/90 Day plan for a BDR role at Databricks. Now, I am applying to an " + rolename + " role at " + companyname + ". So, referencing the information I used in that 30/60/90 day plan project file, here is the information I need to adapt it into a suitable plan for the company " + companyname + ". your job is to search for the most relevant information on " + companyname + " with regard to these items, for me to use, citing sources in your response:\n\n- core product suite of " + companyname + "\n- internal tools and software used in " + companyname + "'s sales team's workflow (could be partnerships that signal internal usage)\n- target industries and market (use reliable sources)\n\nhelp ONLY with these aspects, prioritising being in-depth and reliable"

prompt_two = "tell me the strongest ICPs of " + companyname + "'s sales prospects. condense them into three of the best options for one or two liners, making them strong but simple to understand. rank them in order of the most common use-cases of " + companyname

prompt_three = "tell me the strongest USPs/UVPs of " + companyname + " in relation to its competitors. Then, condense them into the strongest one or two liners, giving me two options, with each option on its own encapsulating as many of these UVPs."

prompt_four = 'what are the strongest "why"s someone might have (such as myself) to want to work at ' + companyname + '? keep this answer brief'

prompt_five = "search for the most reliable information on " + companyname + "'s revenue figures in the last 5 years"

prompt_six = "what is the best way to describe " + companyname + "'s industry? is " + companyname + " considered a market leader in its industry? what does " + companyname + " offer that its competitors cannot?"

prompts = [prompt_one, prompt_two, prompt_three, prompt_four, prompt_five, prompt_six]

# click "new chat field" in project
try:
    x, y = pyautogui.locateCenterOnScreen("click_target_one.jpg", confidence=0.7)
    logging.debug('first click field detected')
    pyautogui.moveTo(x,y, duration=0.1)
    pyautogui.click()
    pyperclip.copy(prompt_one)
    pyautogui.hotkey('ctrl', 'v')   # type prompt one + submit
    pyautogui.press("enter")
    logging.debug('attempted to send first prompt)')
    time.sleep(2)
except Exception:
    logging.exception("error occured")

# send each prompt to gpt

def send_prompts(prompt):
    try:
        x, y = pyautogui.locateCenterOnScreen("click_target_two.jpg", confidence=0.8)   # click "Ask Anything"
        logging.debug('next click field detected')
        pyautogui.moveTo(x,y, duration=0.1)
        pyautogui.click()
        pyperclip.copy(prompt)
        pyautogui.hotkey('ctrl', 'v')   # type prompt one + submit
        pyautogui.press("enter")
        logging.debug('attempted to send next prompt)')
        time.sleep(2)
    except Exception:
        logging.exception("error occured")

# wait for response, until detect voice symbol
def detect_completion(timeout=30):
    start = time.time()
    while True:
        logging.debug('trying to detect completion...')
        try:
            trigger = pyautogui.locateCenterOnScreen("completion_detection_trigger.jpg", confidence=0.7)
            if trigger:
                logging.debug('trigger detected')
                return True
        except pyautogui.ImageNotFoundException:
            logging.debug("imagenotfound, trying again...")
        if (time.time() - start)> timeout:
            logging.debug('timeout occured...')
            return False
        time.sleep(0.3)
        
# type prompt two + submit
for index, p in enumerate(prompts[1:], start=2):
    logging.debug('waiting for detection...')
    if detect_completion() == False:
        logging.debug('detect_completion returned false...')
        sys.exit(1)
    logging.debug('starting next prompt loop...')
    send_prompts(p)

logging.debug('all prompt sends successful')