import re
from bs4 import BeautifulSoup as BS
import requests
from re import fullmatch
from tkinter import messagebox
from Model.AuthModel import AuthModel

class AuthController:

    def login(self,email,password):

        regex = re.compile(r"([-!#-'*+/-9=?A-Z^-~]+(\.[-!.#-'*+/-9=?A-Z^-~]+)*|\"([]!#-[^-~ \t]|(\\[\t -~]))+\")@([-!#-'*+/-9=?A-Z^-~]+(\.[-!#-'*+/-9=?A-Z^-~]+)*|\[[\t -Z^-~]*])")

        if len(email)==0:
            message ="enter email address"
            return message

        if not re.fullmatch(regex,email):
            message ="enter valid email address"
            return message

        if len(password) <=3:
            message = "enter the password with min 4 characters"
            return message

        am = AuthModel()
        result = am.getUser(email,password)

        if result:
            message = 1
            return message
        else:
            message = 'The email id or password that you have entered is incorrect. Please check again or use forgot password option if you do not remember the password.'
            return message

    def register(self,name,username,password,password1,gender,email,question,answer,phone):

        if len(name) == 0:
            message = "Please enter your name"
            return message

        if len(username) == 0:
            message = "enter the username"
            return message

        if len(password)<=3:
            message="Password can\'t be less than 3 characters."
            return message

        if len(password1)==0:
            message="Re-enter the password."
            return message
                     
        if password!=password1:
            message="re-enter the password correctly"
            return message

        if gender=="Select":
            message="select the gender"
            return message

        regex = re.compile(r"([-!#-'*+/-9=?A-Z^-~]+(\.[-!.#-'*+/-9=?A-Z^-~]+)*|\"([]!#-[^-~ \t]|(\\[\t -~]))+\")@([-!#-'*+/-9=?A-Z^-~]+(\.[-!#-'*+/-9=?A-Z^-~]+)*|\[[\t -Z^-~]*])")
        if len(email)==0:
            message ="enter email address"
            return message
            
        if not re.fullmatch(regex,email):
            message ="enter valid email address"
            return message

        if question=="Select":
            message="select security question"
            return message

        if len(answer)==0:
            message="enter the answer for the above selected question"
            return message
             
        if len(phone) <= 9 or len(phone) > 10:
            message ="enter 10 digit mobile number"
            return message

        #if terms==0:
         #   message="Ensure you have entered the correct details"
          #  return message


        am = AuthModel()
        result = am.createUser(name,username,password,password1,gender,email,question,answer,phone)

        if result==1:
            message = 'User is successfully registered. You can login now'
        else:
            message = 'Some database error. Kindly retry'
            
        return message

# method to get the info of covid cases

    def casesdetails_window(self,country_name):
      
    
        url = "https://www.worldometers.info/coronavirus/country/" + country_name + "/"
        
        data = requests.get(url)
   
        soup = BS(data.text, 'html.parser')   
      
        cases = soup.find_all("div", class_ = "maincounter-number")
      
        total = cases[0].text
      
        total = total[1 : len(total) - 2]
       
        recovered = cases[2].text
      
        recovered = recovered[1 : len(recovered) - 1]
      
        deaths = cases[1].text
      
        deaths = deaths[1 : len(deaths) - 1]
      
        message ={'Total Cases' : total, 'Recovered Cases' : recovered, 'Total Deaths' : deaths}
      
        
        return message
   
    '''country_name = "india"
  
    india = casesdetails_window(0,country_name)
  
    print("Cases in INDIA")
    
    for i, j in india.items():
        print(i + " : " + j)'''
    
      


    def forgetPassword_window(self,email,question,answer,re_pass):

        if email!=email:
            message="Enter email address"
            return message

        if question=="Select":
            message="Select the security question"
            return message
        
        if len(answer)==0:
            message="Enter the answer for the above security question!!"
            return message

        if len(re_pass)<=3:
            message="Enter the new password with min 4 characters...."
            return message

        am=AuthModel()
        result=am.create(email,question,answer,re_pass)

        if result==1:
            message='Password is changed successfully.You can login now....'
        else:
            message='Wrong choosen security question or answer...'
            
        return message

    
    def details(self,name,diagnosis,symptoms,vaccination_history):

        if len(name) == 0:
            message = "Please enter the name!!"
            return message

        if diagnosis=="select":
            message = "select the diagnosis(COVID-19_Positive/COVID-19_Negative)"
            return message

        if symptoms =="select" :
            message ="select the symptoms you have(Common Symptoms/No Symptoms/Serious Symptoms)"
            return message

        if vaccination_history == "select":
            message ="select your vaccination status(Fully Vaccinated/Started Vaccination/Not Vaccinated)"
            return message

        '''if blood_pressure == 0:
            message = "please enter"
            return message

        if sugar_level = 0:
            message = "please enter"
            return message'''
            

        if diagnosis=="COVID-19_Negative":
            message = 'The test did not detect COVID-19 Positive.This means that the virus was not found in your sample.So,you are safe'

        elif diagnosis=="COVID-19_Positive":
            if vaccination_history=="Fully Vaccinated":

                if symptoms=="Serious Symptoms":
                    message= 'Risk : MEDIUM RISK \n\n Treatment:INTENSIVECARE WITH MEDICATION \n\n MEDICINES AS PER DOCTOR\'\S ADVICE: \n 1) Azinthromycin(Antibiotic/Antiviral)  Morning -> 5 days\n 2) Paracetamol(Fever) Morning and Night -> 5 days \n 3) Levocetirizine(Cold) Night -> 5 days \n 4) Ranitidine(Acidity) Morning -> 5 days \n 5) Vitamin C(Immunity) Morning -> 5 days \n 6) Multivitamin(Immunity) Morning -> 5 days \n 7) Vitamin D(Immunity) Morning -> 5 days \n'

                elif symptoms=="No Symptoms" or "Common Symptoms":
                    message = 'Risk : LOW RISK \n\n Treatment:SELFQUARENTINE WITH MEDICATION \n\n SELF CARE:\n Asymptomatic cases, mild cases of COVID-19:\n 1) Isolate yourself in a well-ventilated room.\n 2) Use a triple layer medical mask, discard mask after 8 hours of use or earlier if they become wet or visibly soiled. In the event of a caregiver entering the room, both caregiver and patient may consider using N 95 mask.\n 3) Mask should be discarded only after disinfecting it with 1% Sodium Hypochlorite.\n 4) Take rest and drink a lot of fluids to maintain adequate hydration.\n 5) Follow respiratory etiquettes at all times.\n 6) Frequent hand washing with soap and water for at least 40 seconds or clean with alcohol-based sanitizer.\n 7) Don’t share personal items with other people in the household.\n 8) Ensure cleaning of surfaces in the room that are touched often (tabletops, doorknobs, handles, etc.) with 1% hypochlorite solution.\n 9)  Monitor temperature daily.\n 10) Monitor oxygen saturation with a pulse oximeter daily.\n 11) Connect with the treating physician promptly if any deterioration of symptoms is noticed.\n'

                elif symptoms=="Serious Symptoms":
                    message= 'Risk : MEDIUM RISK \n\n Treatment:INTENSIVECARE WITH MEDICATION \n\n MEDICINES AS PER DOCTOR\'\S ADVICE: \n 1) Azinthromycin(Antibiotic/Antiviral)  Morning -> 5 days\n 2) Paracetamol(Fever) Morning and Night -> 5 days \n 3) Levocetirizine(Cold) Night -> 5 days \n 4) Ranitidine(Acidity) Morning -> 5 days \n 5) Vitamin C(Immunity) Morning -> 5 days \n 6) Multivitamin(Immunity) Morning -> 5 days \n 7) Vitamin D(Immunity) Morning -> 5 days \n'

                else:
                    message = "select the symptoms you have(Common Symptoms/No Symptoms/Serious Symptoms)"


            elif vaccination_history=="Started Vaccination":
                if symptoms=="No Symptoms":
                    message = "Risk : LOW RISK \n\n Treatment:SELFQUARENTINE WITH MEDICATION \n\n  SELF CARE:\n Asymptomatic cases, mild cases of COVID-19:\n 1) Isolate yourself in a well-ventilated room.\n 2) Use a triple layer medical mask, discard mask after 8 hours of use or earlier if they become wet or visibly soiled. In the event of a caregiver entering the room, both caregiver and patient may consider using N 95 mask.\n 3) Mask should be discarded only after disinfecting it with 1% Sodium Hypochlorite.\n 4) Take rest and drink a lot of fluids to maintain adequate hydration.\n 5) Follow respiratory etiquettes at all times.\n 6) Frequent hand washing with soap and water for at least 40 seconds or clean with alcohol-based sanitizer.\n 7) Don’t share personal items with other people in the household.\n 8) Ensure cleaning of surfaces in the room that are touched often (tabletops, doorknobs, handles, etc.) with 1% hypochlorite solution.\n 9)  Monitor temperature daily.\n 10) Monitor oxygen saturation with a pulse oximeter daily.\n 11) Connect with the treating physician promptly if any deterioration of symptoms is noticed.\n"
                elif symptoms=="Common Symptoms":
                    message= "Risk : MEDIUM RISK \n\n Treatment:INTENSIVECARE WITH MEDICATION \n\n MEDICINES AS PER DOCTOR\'\S ADVICE: \n 1) Azinthromycin(Antibiotic/Antiviral)  Morning -> 5 days\n 2) Paracetamol(Fever) Morning and Night -> 5 days \n 3) Levocetirizine(Cold) Night -> 5 days \n 4) Ranitidine(Acidity) Morning -> 5 days \n 5) Vitamin C(Immunity) Morning -> 5 days \n 6) Multivitamin(Immunity) Morning -> 5 days \n 7) Vitamin D(Immunity) Morning -> 5 days \n"
                elif symptoms=="Serious Symptoms":
                    message = "Risk : High RISK \n\n Treatment:HOSPITALIZE WITH MEDICATION \n\n Government Hospitals:\n 1) GANDHI HOSPITALS GACHIBOWLI \n 2)DISTRICT HOSPITAL, KING KOTI \n 3) FEVER HOSPITAL \n 4) CHEST HOSPITAL \n 5) GOVT. AYURVEDA HOSPITAL (INSTITUTIONAL QUARANTINE) \n 6) NATURE CURE HOSPITAL (INSTITUTIONAL QUARANTINE) \n 7) GOVT. HOMEO HOSPITAL (INSTITUTIONAL QUARANTINE) \n 8) GOVT. NIZAMIA HOSPITAL (INSTITUTIONAL QUARANTINE)\n \n Private Hospitals:\n 1) AIG HOSPITALS GACHIBOWLI \n 2) ANKURA HOSPITAL \n 3) APOLLO HOSPITAL, BARKATPURA \n 4) APOLLO HOSPITALS ENTERPRISES LTD JUBILEE HILLS \n 5) APOLLO HOSPITALS, JUBILEE HILLS \n 6) APOLLO SPECTRA HOSPITAL \n 7) ASTER PRIME HOSPITAL \n 8) AWARE GLENEAGLES HOSPITALS \n 9) BASAVATARAKAM INDO AMERICAN CANCER HOSPITAL AND RESEARCH INSTITUTE, HYDERABAD \n 10) CARE HOSPITALS BANJARAHILLS \n 11) CARE HOSPITALS GACHIBOWLI \n 12) CARE HOSPITALS MUSHIRABAD \n 13) CARE HOSPITALS NAMPALLY \n 14) CENTURY SUPER SPECIALITY HOSPITALS PVT LTD \n 15) CHALMEDA ANAND RAO INSTITUTE OF MEDICAL SCIENCES, KARIMNAGAR – LAB \n 16) CONTINENTAL HOSPITAL PRIVATE LIMITED \n 17) FATIMA HOSPITAL \n 18) KAMINENI ACADEMY OF MEDICAL SCIENCES AND RESEARCH CENRE, LB NAGAR \n 19) KAMINENI HOSPITAL KING KOTI \n 20) KIMS HOSPITAL, KONDAPUR \n 21) KRISHNA INSTITUTE OF MEDICAL SCIENCES LTD, SECUNDERABAD \n 22) LITTLE STAR HOSPITAL \n 23) MEDICOVER HOSPITALS (A UNIT OF SAHRUDAYA HEALTH CARE PVT. LTD.) SECRETARIAT \n 24) OLIVE HOSPITAL \n 25) OMEGA HOSPITALS \n 26) OMNI HOSPITALS \n 27) PACE HOSPITALS \n 28) PADMAJA HOSPITALS – KUKATPALLY \n 29) PRATHIMA HOSPITALS, KACHIGUDA \n 30) PRATHIMA HOSPITALS, KUKATPALLY \n 31) PREMIER HOSPITAL \n 32) RAINBOW CHILDREN HOSPITAL BANJARA HILLS \n 33) RAINBOW HOSPITAL, HYDERNAGAR \n 34) RUSH SUPERSPECIALITY HOSPITAL \n 35) ST. THERESA HOSPITAL \n 36) SUNSHINE HOSPITAL \n 37) SUNSHINE HOSPITALS GACHIBOWLI \n 38) THUMBAY HOSPITAL NEW LIFE A UNIT OF THUMBAY HOSPITAL INDIA PVT. LTD. \n 39) VIRINCHI HEATHCARE PRIVATE LIMTED \n 40) YASHODA HOSPITAL MALAKPET \n 41) YASHODA HOSPITALS – SECUNDERABAD \n 42) YASHODA HOSPITALS – SOMAJIGUDA \n 43) ZOI, ATTAPUR \n "
                else:
                    message = "select the symptoms you have(Common Symptoms/No Symptoms/Serious Symptoms)" 
                

            elif vaccination_history=="Not Vaccinated":
                if symptoms=="No Symptoms":
                    message = "Risk : LOW RISK \n\n Treatment:SELFQUARENTINE WITH MEDICATION \n\n SELF CARE:\n Asymptomatic cases, mild cases of COVID-19:\n 1) Isolate yourself in a well-ventilated room.\n 2) Use a triple layer medical mask, discard mask after 8 hours of use or earlier if they become wet or visibly soiled. In the event of a caregiver entering the room, both caregiver and patient may consider using N 95 mask.\n 3) Mask should be discarded only after disinfecting it with 1% Sodium Hypochlorite.\n 4) Take rest and drink a lot of fluids to maintain adequate hydration.\n 5) Follow respiratory etiquettes at all times.\n 6) Frequent hand washing with soap and water for at least 40 seconds or clean with alcohol-based sanitizer.\n 7) Don’t share personal items with other people in the household.\n 8) Ensure cleaning of surfaces in the room that are touched often (tabletops, doorknobs, handles, etc.) with 1% hypochlorite solution.\n 9)  Monitor temperature daily.\n 10) Monitor oxygen saturation with a pulse oximeter daily.\n 11) Connect with the treating physician promptly if any deterioration of symptoms is noticed.\n"
                elif symptoms=="Common Symptoms":
                    message= "Risk : MEDIUM RISK \n\n Treatment:INTENSIVECARE WITH MEDICATION \n\n MEDICINES AS PER DOCTOR\'\S ADVICE: \n 1) Azinthromycin(Antibiotic/Antiviral)  Morning -> 5 days\n 2) Paracetamol(Fever) Morning and Night -> 5 days \n 3) Levocetirizine(Cold) Night -> 5 days \n 4) Ranitidine(Acidity) Morning -> 5 days \n 5) Vitamin C(Immunity) Morning -> 5 days \n 6) Multivitamin(Immunity) Morning -> 5 days \n 7) Vitamin D(Immunity) Morning -> 5 days \n"
                elif symptoms=="Serious Symptoms":
                    message = "Risk : High RISK \n\n Treatment:HOSPITALIZE WITH MEDICATION \n\n Government Hospitals:\n 1) GANDHI HOSPITALTIMS GACHIBOWLI \n 2)DISTRICT HOSPITAL, KING KOTI \n 3) FEVER HOSPITAL \n 4) CHEST HOSPITAL \n 5) GOVT. AYURVEDA HOSPITAL (INSTITUTIONAL QUARANTINE) \n 6) NATURE CURE HOSPITAL (INSTITUTIONAL QUARANTINE) \n 7) GOVT. HOMEO HOSPITAL (INSTITUTIONAL QUARANTINE) \n 8) GOVT. NIZAMIA HOSPITAL (INSTITUTIONAL QUARANTINE)\n \n Private Hospitals:\n 1) AIG HOSPITALS GACHIBOWLI \n 2) ANKURA HOSPITAL \n 3) APOLLO HOSPITAL, BARKATPURA \n 4) APOLLO HOSPITALS ENTERPRISES LTD JUBILEE HILLS \n 5) APOLLO HOSPITALS, JUBILEE HILLS \n 6) APOLLO SPECTRA HOSPITAL \n 7) ASTER PRIME HOSPITAL \n 8) AWARE GLENEAGLES HOSPITALS \n 9) BASAVATARAKAM INDO AMERICAN CANCER HOSPITAL AND RESEARCH INSTITUTE, HYDERABAD \n 10) CARE HOSPITALS BANJARAHILLS \n 11) CARE HOSPITALS GACHIBOWLI \n 12) CARE HOSPITALS MUSHIRABAD \n 13) CARE HOSPITALS NAMPALLY \n 14) CENTURY SUPER SPECIALITY HOSPITALS PVT LTD \n 15) CHALMEDA ANAND RAO INSTITUTE OF MEDICAL SCIENCES, KARIMNAGAR – LAB \n 16) CONTINENTAL HOSPITAL PRIVATE LIMITED \n 17) FATIMA HOSPITAL \n 18) KAMINENI ACADEMY OF MEDICAL SCIENCES AND RESEARCH CENRE, LB NAGAR \n 19) KAMINENI HOSPITAL KING KOTI \n 20) KIMS HOSPITAL, KONDAPUR \n 21) KRISHNA INSTITUTE OF MEDICAL SCIENCES LTD, SECUNDERABAD \n 22) LITTLE STAR HOSPITAL \n 23) MEDICOVER HOSPITALS (A UNIT OF SAHRUDAYA HEALTH CARE PVT. LTD.) SECRETARIAT \n 24) OLIVE HOSPITAL \n 25) OMEGA HOSPITALS \n 26) OMNI HOSPITALS \n 27) PACE HOSPITALS \n 28) PADMAJA HOSPITALS – KUKATPALLY \n 29) PRATHIMA HOSPITALS, KACHIGUDA \n 30) PRATHIMA HOSPITALS, KUKATPALLY \n 31) PREMIER HOSPITAL \n 32) RAINBOW CHILDREN HOSPITAL BANJARA HILLS \n 33) RAINBOW HOSPITAL, HYDERNAGAR \n 34) RUSH SUPERSPECIALITY HOSPITAL \n 35) ST. THERESA HOSPITAL \n 36) SUNSHINE HOSPITAL \n 37) SUNSHINE HOSPITALS GACHIBOWLI \n 38) THUMBAY HOSPITAL NEW LIFE A UNIT OF THUMBAY HOSPITAL INDIA PVT. LTD. \n 39) VIRINCHI HEATHCARE PRIVATE LIMTED \n 40) YASHODA HOSPITAL MALAKPET \n 41) YASHODA HOSPITALS – SECUNDERABAD \n 42) YASHODA HOSPITALS – SOMAJIGUDA \n 43) ZOI, ATTAPUR \n "
                else:
                    message = "select the symptoms you have(Common Symptoms/No Symptoms/Serious Symptoms)"
            
            else:
                message="select your vaccination status(Fully Vaccinated/Started Vaccination/Not Vaccinated)"

        else:
            message="select the diagnosis(COVID-19_Negative/COVID-19_Positive)"

        return message