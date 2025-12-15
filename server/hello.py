import pandas as pd

# Upload the file


# Read the CSV file
df = pd.read_csv("final_most.csv")

# Update the average salary for IIT Bombay
df.loc[df['Institute'] == 'IIT Kharagpur', 'Average Package'] = 190600
df.loc[df['Institute'] == 'IIT Kharagpur', 'Fee Structure'] = 223600
df.loc[df['Institute'] == 'IIT Bhubaneswar', 'Average Package'] = 1716000
df.loc[df['Institute'] == 'IIT Bhubaneswar', 'Fee Structure'] = 228315
df.loc[df['Institute'] == 'IIT Roorkee', 'Average Package'] = 1834000
df.loc[df['Institute'] == 'IIT Roorkee', 'Fee Structure'] = 230100
df.loc[df['Institute'] == 'IIT Guwahati', 'Average Package'] = 2400000
df.loc[df['Institute'] == 'IIT Guwahati', 'Fee Structure'] = 288250
df.loc[df['Institute'] == 'IIT Hyderabad', 'Average Package'] = 2007000
df.loc[df['Institute'] == 'IIT Hyderabad', 'Fee Structure'] = 241888
df.loc[df['Institute'] == 'NIT Trichy', 'Average Package'] = 1500000
df.loc[df['Institute'] == 'NIT Trichy', 'Fee Structure'] = 180000
df.loc[df['Institute'] == 'NIT Karnataka, Surathkal', 'Average Package'] = 2456000
df.loc[df['Institute'] == 'NIT Karnataka, Surathkal', 'Fee Structure'] = 163700
df.loc[df['Institute'] == 'IIT Dharbad', 'Average Package'] = 1701000
df.loc[df['Institute'] == 'IIT Dharbad', 'Fee Structure'] = 245250
df.loc[df['Institute'] == 'IIT Mandi', 'Average Package'] = 2523000
df.loc[df['Institute'] == 'IIT Mandi', 'Fee Structure'] = 283000
df.loc[df['Institute'] == 'IIT Patna', 'Average Package'] =2390000
df.loc[df['Institute'] == 'IIT Patna', 'Fee Structure'] =  289000
df.loc[df['Institute'] == 'IIT Gandhinagar', 'Average Package'] = 2120000
df.loc[df['Institute'] == 'IIT Gandhinagar', 'Fee Structure'] = 229000
df.loc[df['Institute'] == 'IIT Jodhpur', 'Average Package'] = 2310000
df.loc[df['Institute'] == 'IIT Jodhpur', 'Fee Structure'] = 254800
df.loc[df['Institute'] == 'NIT Calicut', 'Average Package'] = 2203000
df.loc[df['Institute'] == 'NIT Calicut', 'Fee Structure'] = 318700
df.loc[df['Institute'] == 'NIT, Rourkela', 'Average Package'] = 1343000
df.loc[df['Institute'] == 'NIT, Rourkela', 'Fee Structure'] = 248000
df.loc[df['Institute'] == 'NIT, Delhi', 'Average Package'] = 1559000
df.loc[df['Institute'] == 'NIT, Delhi', 'Fee Structure'] = 161600
df.loc[df['Institute'] == 'Visvesvaraya NIT, Nagpur', 'Average Package'] =1094000
df.loc[df['Institute'] == 'Visvesvaraya NIT, Nagpur', 'Fee Structure'] =  150950
df.loc[df['Institute'] == 'IIIT Lucknow', 'Average Package'] = 2985000 
df.loc[df['Institute'] == 'IIIT Lucknow', 'Fee Structure'] = 269000 
df.loc[df['Institute'] == 'IIT Indore', 'Average Package'] = 2545000
df.loc[df['Institute'] == 'IIT Indore', 'Fee Structure'] = 299400
df.loc[df['Institute'] == 'IIT (BHU) Varanasi', 'Average Package'] = 3100000
df.loc[df['Institute'] == 'IIT (BHU) Varanasi', 'Fee Structure'] = 288200
df.loc[df['Institute'] == 'IIT Ropar', 'Average Package'] = 1685000
df.loc[df['Institute'] == 'IIT Ropar', 'Fee Structure'] = 243000
df.loc[df['Institute'] == 'IIT Bhilai', 'Average Package'] = 1300000
df.loc[df['Institute'] == 'IIT Bhilai', 'Fee Structure'] = 236250
df.loc[df['Institute'] == 'Bihari Vajpayee IIIT & Management Gwalior', 'Average Package'] = 20560000
df.loc[df['Institute'] == 'Bihari Vajpayee IIIT & Management Gwalior', 'Fee Structure'] = 203250
df.loc[df['Institute'] == 'IIT (ISM) Dhanbad', 'Average Package'] = 1263000
df.loc[df['Institute'] == 'IIT (ISM) Dhanbad', 'Fee Structure'] = 239000
df.loc[df['Institute'] == 'Malaviya NIT Jaipur', 'Average Package'] = 1706000
df.loc[df['Institute'] == 'Malaviya NIT Jaipur', 'Fee Structure'] = 179000
df.loc[df['Institute'] == 'Sardar Vallabhbhai NIT, Surat', 'Average Package'] = 1024000
df.loc[df['Institute'] == 'Sardar Vallabhbhai NIT, Surat', 'Fee Structure'] = 169000
df.loc[df['Institute'] == 'IIT Goa', 'Average Package'] = 1500000
df.loc[df['Institute'] == 'IIT Goa', 'Fee Structure'] = 241000
df.loc[df['Institute'] == 'NIT, Jamshedpur', 'Average Package'] = 1263000
df.loc[df['Institute'] == 'NIT, Jamshedpur', 'Fee Structure'] = 163000
df.loc[df['Institute'] == 'NIT Durgapur', 'Average Package'] = 735000
df.loc[df['Institute'] == 'NIT Durgapur', 'Fee Structure'] = 173000
df.loc[df['Institute'] == 'IIT Jammu', 'Average Package'] = 1550000
df.loc[df['Institute'] == 'IIT Jammu', 'Fee Structure'] = 219000
df.loc[df['Institute'] == 'IIT Palakkad', 'Average Package'] = 1558000
df.loc[df['Institute'] == 'IIT Palakkad', 'Fee Structure'] = 266000
df.loc[df['Institute'] == 'Maulana Azad NIT Bhopal', 'Average Package'] = 1560000
df.loc[df['Institute'] == 'Maulana Azad NIT Bhopal', 'Fee Structure'] = 155000
df.loc[df['Institute'] == 'Birla Institute of Technology, Mesra, Ranchi', 'Average Package'] = 1157000
df.loc[df['Institute'] == 'Birla Institute of Technology, Mesra, Ranchi', 'Fee Structure'] = 413000
df.loc[df['Institute'] == 'NIT Patna', 'Average Package'] = 1200000
df.loc[df['Institute'] == 'NIT Patna', 'Fee Structure'] = 260000
df.loc[df['Institute'] == 'Dr. B R Ambedkar NIT, Jalandhar', 'Average Package'] = 948000
df.loc[df['Institute'] == 'Dr. B R Ambedkar NIT, Jalandhar', 'Fee Structure'] = 147000
df.loc[df['Institute'] == 'NIT, Kurukshetra', 'Average Package'] = 1268000
df.loc[df['Institute'] == 'NIT, Kurukshetra', 'Fee Structure'] = 184000
df.loc[df['Institute'] == 'Punjab Engineering College, Chandigarh', 'Average Package'] = 1597000
df.loc[df['Institute'] == 'Punjab Engineering College, Chandigarh', 'Fee Structure'] = 188000
df.loc[df['Institute'] == 'NIT, Silchar', 'Average Package'] = 1358000
df.loc[df['Institute'] == 'NIT, Silchar', 'Fee Structure'] = 135000
df.loc[df['Institute'] == 'Pt. Dwarka Prasad Mishra IIIT, Design & Manufacture Jabalpur', 'Average Package'] = 1927000
df.loc[df['Institute'] == 'Pt. Dwarka Prasad Mishra IIIT, Design & Manufacture Jabalpur', 'Fee Structure'] = 174000
df.loc[df['Institute'] == 'NIT, Srinagar', 'Average Package'] = 1100000
df.loc[df['Institute'] == 'NIT, Srinagar', 'Fee Structure'] = 160000
df.loc[df['Institute'] == 'NIT Hamirpur', 'Average Package'] = 1500000
df.loc[df['Institute'] == 'NIT Hamirpur', 'Fee Structure'] = 180200
df.loc[df['Institute'] == 'NIT Raipur', 'Average Package'] = 1375000
df.loc[df['Institute'] == 'NIT Raipur', 'Fee Structure'] = 142000
df.loc[df['Institute'] == 'NIT Goa', 'Average Package'] = 924000
df.loc[df['Institute'] == 'NIT Goa', 'Fee Structure'] = 146000
df.loc[df['Institute'] == 'NIT Puducherry', 'Average Package'] = 790000
df.loc[df['Institute'] == 'NIT Puducherry', 'Fee Structure'] = 140000
df.loc[df['Institute'] == 'NIT, Tiruchirappalli', 'Average Package'] = 2000000
df.loc[df['Institute'] == 'NIT, Tiruchirappalli', 'Fee Structure'] = 277000
df.loc[df['Institute'] == 'IIIT Bhagalpur', 'Average Package'] = 1252000
df.loc[df['Institute'] == 'IIIT Bhagalpur', 'Fee Structure'] = 281000
df.loc[df['Institute'] == 'Indian Institute of Engineering Science and Technology, Shibpur', 'Average Package'] = 1000000
df.loc[df['Institute'] == 'Indian Institute of Engineering Science and Technology, Shibpur', 'Fee Structure'] = 142000
df.loc[df['Institute'] == 'NIT Agartala', 'Average Package'] = 1471000
df.loc[df['Institute'] == 'NIT Agartala', 'Fee Structure'] = 156000
df.loc[df['Institute'] == 'IIIT Bhopal', 'Average Package'] = 2051000
df.loc[df['Institute'] == 'IIIT Bhopal', 'Fee Structure'] = 269000
df.loc[df['Institute'] == 'IIIT (IIIT), Sri City, Chittoor', 'Average Package'] = 1450000
df.loc[df['Institute'] == 'IIIT (IIIT), Sri City, Chittoor', 'Fee Structure'] = 371000
df.loc[df['Institute'] == 'IIIT (IIIT) Ranchi', 'Average Package'] = 1670000
df.loc[df['Institute'] == 'IIIT (IIIT) Ranchi', 'Fee Structure'] = 263000
df.loc[df['Institute'] == 'IIIT(IIIT) Kottayam', 'Average Package'] = 1270000
df.loc[df['Institute'] == 'IIIT(IIIT) Kottayam', 'Fee Structure'] = 278000
df.loc[df['Institute'] == 'IIIT(IIIT) Kalyani, West Bengal', 'Average Package'] = 1072000
df.loc[df['Institute'] == 'IIIT(IIIT) Kalyani, West Bengal', 'Fee Structure'] = 236000
df.loc[df['Institute'] == 'IIIT, Naya Raipur', 'Average Package'] = 1625000
df.loc[df['Institute'] == 'IIIT, Naya Raipur', 'Fee Structure'] = 171000
df.loc[df['Institute'] == 'IIIT (IIIT) Nagpur', 'Average Package'] = 1325000
df.loc[df['Institute'] == 'IIIT (IIIT) Nagpur', 'Fee Structure'] = 147000
df.loc[df['Institute'] == 'IIIT(IIIT) Una, Himachal Pradesh', 'Average Package'] = 1500000
df.loc[df['Institute'] == 'IIIT, Bhubaneswar', 'Average Package'] = 881000
df.loc[df['Institute'] == 'IIIT, Bhubaneswar', 'Fee Structure'] = 231000
df.loc[df['Institute'] == 'IIIT, Agartala', 'Average Package'] = 2200000
df.loc[df['Institute'] == 'IIIT, Agartala', 'Fee Structure'] = 221000
df.loc[df['Institute'] == 'IIIT(IIIT) Kilohrad, Sonepat, Haryana', 'Average Package'] = 1651000
df.loc[df['Institute'] == 'IIIT(IIIT) Kilohrad, Sonepat, Haryana', 'Fee Structure'] = 219000
df.loc[df['Institute'] == 'IIIT Design & Manufacturing Kurnool, Andhra Pradesh', 'Average Package'] = 820000
df.loc[df['Institute'] == 'IIIT Design & Manufacturing Kurnool, Andhra Pradesh', 'Fee Structure'] = 192000
df.loc[df['Institute'] == 'NIT Sikkim', 'Average Package'] = 720000
df.loc[df['Institute'] == 'NIT Sikkim', 'Fee Structure'] = 152000
df.loc[df['Institute'] == 'NIT Nagaland', 'Average Package'] = 422000
df.loc[df['Institute'] == 'NIT Nagaland', 'Fee Structure'] = 146000
df.loc[df['Institute'] == 'IIIT Guwahati', 'Average Package'] = 1488000
df.loc[df['Institute'] == 'IIIT Guwahati', 'Fee Structure'] = 280000
df.loc[df['Institute'] == 'IIIT (IIIT)Kota, Rajasthan', 'Average Package'] = 1309000
df.loc[df['Institute'] == 'IIIT (IIIT)Kota, Rajasthan', 'Fee Structure'] = 246000
df.loc[df['Institute'] == 'NIT, Manipur', 'Average Package'] = 870000
df.loc[df['Institute'] == 'NIT, Manipur', 'Fee Structure'] = 291000
df.loc[df['Institute'] == 'NIT Arunachal Pradesh', 'Average Package'] = 1350000
df.loc[df['Institute'] == 'NIT Arunachal Pradesh', 'Fee Structure'] = 129000
df.loc[df['Institute'] == 'IIT Bombay', 'Average Package'] = 3000000
df.loc[df['Institute'] == 'IIT Bombay', 'Fee Structure'] = 230000
df.loc[df['Institute'] == 'IIT Delhi', 'Average Package'] = 2582000
df.loc[df['Institute'] == 'IIT Delhi', 'Fee Structure'] = 228000
df.loc[df['Institute'] == 'IIT Tiruchirappalli', 'Fee Structure'] = 277000
df.loc[df['Institute'] == 'IIT Delhi', 'Average Package'] = 2582000
df.loc[df['Institute'] == 'IIT Delhi', 'Fee Structure'] = 228000
df.loc[df['Institute'] == 'IIIT(IIIT) Dharwad', 'Average Package'] = 970000
df.loc[df['Institute'] == 'IIIT(IIIT) Dharwad', 'Fee Structure'] = 227000
df.loc[df['Institute'] == 'IIIT (IIIT) Pune', 'Average Package'] = 1320000
df.loc[df['Institute'] == 'IIIT (IIIT) Pune', 'Fee Structure'] = 230000
df.loc[df['Institute'] == 'IIIT Surat', 'Average Package'] = 1292000
df.loc[df['Institute'] == 'IIIT Surat', 'Fee Structure'] = 150000
df.loc[df['Institute'] == 'IIIT Surat', 'Average Package'] = 1292000
df.loc[df['Institute'] == 'IIIT Surat', 'Fee Structure'] = 150000
df.loc[df['Institute'] == 'Gurukula Kangri Vishwavidyalaya, Haridwar', 'Average Package'] = 892000
df.loc[df['Institute'] == 'Gurukula Kangri Vishwavidyalaya, Haridwar','Fee Structure'] = 120000
df.loc[df['Institute'] == 'Indian Institute of Carpet Technology, Bhadohi', 'Average Package'] = 692000
df.loc[df['Institute'] == 'Indian Institute of Carpet Technology, Bhadohi','Fee Structure'] = 110000
df.loc[df['Institute'] == 'Indian Institute of Carpet Technology, Bhadohi', 'Average Package'] = 692000
df.loc[df['Institute'] == 'Indian Institute of Carpet Technology, Bhadohi','Fee Structure'] = 110000
df.loc[df['Institute'] == 'Institute of Infrastructure, Technology, Research and Management-Ahmedabad', 'Average Package'] = 502000
df.loc[df['Institute'] == 'Institute of Infrastructure, Technology, Research and Management-Ahmedabad','Fee Structure'] = 80000
df.loc[df['Institute'] == 'Institute of Technology, Guru Ghasidas Vishwavidyalaya (A Central University), Bilaspur, (C.G.)', 'Average Package'] = 482000
df.loc[df['Institute'] == 'Institute of Technology, Guru Ghasidas Vishwavidyalaya (A Central University), Bilaspur, (C.G.)','Fee Structure'] = 110000
df.loc[df['Institute'] == 'J.K. Institute of Applied Physics & Technology, Department of Electronics & Communication, University of Allahabad- Allahabad', 'Average Package'] = 510000
df.loc[df['Institute'] == 'J.K. Institute of Applied Physics & Technology, Department of Electronics & Communication, University of Allahabad- Allahabad','Fee Structure'] = 60000
df.loc[df['Institute'] == 'National Institute of Advanced Manufacturing Technology, Ranchi', 'Average Package'] = 740000
df.loc[df['Institute'] == 'National Institute of Advanced Manufacturing Technology, Ranchi','Fee Structure'] = 80000
df.loc[df['Institute'] == 'Motilal Nehru National Institute of Technology Allahabad', 'Average Package'] = 2840000
df.loc[df['Institute'] == 'Motilal Nehru National Institute of Technology Allahabad','Fee Structure'] = 170000
df.loc[df['Institute'] == 'IIT Tirupati', 'Average Package'] = 1400000
df.loc[df['Institute'] == 'IIT Tirupati','Fee Structure'] = 160000
df.loc[df['Institute'] == 'IIT Madras', 'Average Package'] = 2000000
df.loc[df['Institute'] == 'IIT Madras','Fee Structure'] = 180000
df.loc[df['Institute'] == 'IIT Kanpur', 'Average Package'] = 1900000
df.loc[df['Institute'] == 'IIT Kanpur','Fee Structure'] = 170000
df.loc[df['Institute'] == 'NIT Meghalaya', 'Average Package'] = 800000
df.loc[df['Institute'] == 'NIT Meghalaya','Fee Structure'] = 120000
df.loc[df['Institute'] == 'NIT Delhi', 'Average Package'] = 1100000
df.loc[df['Institute'] == 'NIT Delhi','Fee Structure'] = 140000




# Save the updated CSV
df.to_csv("final_most.csv", index=False, encoding="utf-8", sep=";")


print("File updated successfully. Download 'updated_file.csv'.")