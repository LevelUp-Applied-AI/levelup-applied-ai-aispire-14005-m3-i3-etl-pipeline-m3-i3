[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/Nvxy3054)
# ETL Pipeline — Amman Digital Market

## Overview

<!-- What does this pipeline do? -->

## Setup

1. Start PostgreSQL container:
   ```bash
   docker run -d --name postgres-m3-int \
     -e POSTGRES_USER=postgres -e POSTGRES_PASSWORD=postgres \
     -e POSTGRES_DB=amman_market \
     -p 5432:5432 -v pgdata_m3_int:/var/lib/postgresql/data \
     postgres:15-alpine
   ```
2. Load schema and data:
   ```bash
   psql -h localhost -U postgres -d amman_market -f schema.sql
   psql -h localhost -U postgres -d amman_market -f seed_data.sql
   ```
3. Install dependencies: `pip install -r requirements.txt`

## How to Run

```bash
python etl_pipeline.py
```

## Output

<!-- What does customer_analytics.csv contain? -->
customer_id,customer_name,city,total_orders,total_revenue,avg_order_value,top_category
1.0,Ahmad Al-Masri,Amman,9,1003.5,111.5,Electronics
2.0,Fatima Al-Husseini,Irbid,8,827.0,103.375,Sports
3.0,Omar Khalifeh,Zarqa,6,751.5,125.25,Electronics
4.0,Layla Abdallah,Amman,6,730.0,121.66666666666667,Books
6.0,Rania Al-Khatib,Aqaba,6,666.5,111.08333333333333,Books
7.0,Yousef Haddad,Salt,6,721.5,120.25,Electronics
8.0,Noor Al-Jabari,Madaba,6,801.0,133.5,Books
9.0,Tariq Obeidat,Amman,7,806.5,115.21428571428571,Home & Garden
10.0,Hana Suleiman,Irbid,6,750.0,125.0,Books
11.0,Sami Al-Rawashdeh,Zarqa,6,523.0,87.16666666666667,Clothing
13.0,Mazen Tawalbeh,Amman,3,499.0,166.33333333333334,Clothing
14.0,Rana Abu-Ghazaleh,Aqaba,3,371.0,123.66666666666667,Electronics
15.0,Fadi Al-Zoubi,Amman,2,228.0,114.0,Food & Beverage
16.0,Mona Batayneh,Irbid,5,526.5,105.3,Clothing
17.0,Waleed Shraideh,Salt,5,403.0,80.6,Clothing
19.0,Ibrahim Jaradat,Madaba,6,803.0,133.83333333333334,Electronics
20.0,Samar Ababneh,Amman,7,1100.0,157.14285714285714,Electronics
21.0,Hassan Smadi,Zarqa,4,530.5,132.625,Electronics
22.0,Yasmin Al-Sharif,Amman,7,974.5,139.21428571428572,Clothing
23.0,Basil Malkawi,Irbid,7,685.5,97.92857142857143,Electronics
25.0,Nidal Fraihat,Aqaba,6,544.0,90.66666666666667,Books
26.0,Asma Qudah,Amman,5,751.0,150.2,Electronics
27.0,Zaid Al-Momani,Salt,7,932.0,133.14285714285714,Books
28.0,Jumana Tarawneh,Madaba,6,719.5,119.91666666666667,Home & Garden
29.0,Rashid Al-Ajlouni,Amman,6,569.0,94.83333333333333,Books
30.0,Nisreen Bakri,Zarqa,6,511.0,85.16666666666667,Electronics
32.0,Ghada Nsour,Irbid,6,910.0,151.66666666666666,Electronics
33.0,Mahmoud Al-Azza,Amman,8,908.0,113.5,Home & Garden
34.0,Suha Masarweh,Aqaba,7,569.5,81.35714285714286,Clothing
35.0,Raed Habashneh,Salt,5,436.0,87.2,Books
36.0,Abeer Al-Tamimi,Amman,4,423.0,105.75,Clothing
38.0,Sawsan Majali,Madaba,4,579.5,144.875,Books
39.0,Tamer Zu'bi,Amman,8,873.0,109.125,Electronics
40.0,Huda Al-Karaki,Irbid,6,676.0,112.66666666666667,Books
41.0,Osama Louzi,Zarqa,7,642.5,91.78571428571429,Books
42.0,Rula Shobaki,Amman,7,715.0,102.14285714285714,Clothing
44.0,Maysoon Al-Qadi,Aqaba,7,603.0,86.14285714285714,Clothing
45.0,Wael Bani-Hani,Salt,7,750.5,107.21428571428571,Clothing
46.0,Shireen Khasawneh,Amman,6,671.0,111.83333333333333,Clothing
47.0,Adnan Rousan,Irbid,6,514.0,85.66666666666667,Electronics
48.0,Lubna Al-Hawari,Madaba,6,630.5,105.08333333333333,Home & Garden
50.0,Eman Shdeifat,Amman,7,789.5,112.78571428571429,Books
51.0,Suhail Qtaishat,Zarqa,7,609.0,87.0,Home & Garden
52.0,Dalal Abu-Rumman,Amman,4,629.0,157.25,Electronics
53.0,Hazem Maayta,Irbid,6,713.0,118.83333333333333,Books
54.0,Najwa Al-Bdour,Aqaba,6,713.0,118.83333333333333,Clothing
55.0,Amjad Halasa,Amman,5,490.0,98.0,Clothing
57.0,Rafiq Ghawanmeh,Salt,5,499.5,99.9,Clothing
58.0,Iman Al-Masalmeh,Madaba,4,525.5,131.375,Books
59.0,Kamal Sarhan,Amman,4,372.0,93.0,Home & Garden
60.0,Tahani Toubasi,Zarqa,6,600.5,100.08333333333333,Books
61.0,Nasr Rabadi,Irbid,6,662.5,110.41666666666667,Home & Garden
62.0,Wafa Al-Harahsheh,Amman,5,524.0,104.8,Clothing
64.0,Kholoud Bani-Ata,Aqaba,3,202.0,67.33333333333333,Clothing
65.0,Nayef Zu'mot,Amman,5,501.0,100.2,Clothing
66.0,Ahlam Bataineh,Salt,3,314.0,104.66666666666667,Food & Beverage
67.0,Ragheb Al-Dabbas,Madaba,3,308.0,102.66666666666667,Books
68.0,Fidaa Obaidat,Amman,3,408.0,136.0,Books
70.0,Haneen Khreisat,Irbid,2,169.0,84.5,Clothing
71.0,Saleem Tahat,Zarqa,1,73.0,73.0,Books
72.0,Rawia Al-Fugaha,Amman,2,258.0,129.0,Books
73.0,Imad Dmaiseh,Aqaba,2,140.5,70.25,Clothing
74.0,Zeinab Shnikat,Amman,2,131.5,65.75,Books
76.0,Buthayna Quraan,Salt,1,107.0,107.0,Books
77.0,Hamzeh Al-Btoush,Irbid,2,192.0,96.0,Clothing
78.0,Mayada Tal,Amman,2,226.0,113.0,Home & Garden
79.0,Shaker Hijazeen,Madaba,2,159.0,79.5,Home & Garden
80.0,Lamis Rababah,Zarqa,2,316.0,158.0,Home & Garden
81.0,Bashar Al-Adwan,Amman,3,295.5,98.5,Clothing
83.0,Ismail Hmoud,Aqaba,2,198.0,99.0,Electronics
84.0,Sabah Nsairat,Amman,1,64.0,64.0,Clothing
85.0,Qais Al-Fayez,Irbid,2,130.0,65.0,Home & Garden
86.0,Mais Qawasmeh,Salt,2,122.5,61.25,Sports
87.0,Baraa Otoum,Amman,1,51.0,51.0,Electronics
89.0,Haitham Krishan,Zarqa,2,204.0,102.0,Clothing
90.0,Nawal Fayyad,Amman,2,260.0,130.0,Electronics
91.0,Mutaz Al-Shawabkeh,Madaba,1,165.0,165.0,Electronics
92.0,Rim Bani-Khaled,Irbid,2,264.0,132.0,Books
93.0,Saif Majeed,Amman,2,140.5,70.25,Clothing
94.0,Arwa Hajjaj,Aqaba,2,160.0,80.0,Home & Garden
95.0,Nasser Al-Dhoon,Amman,2,132.5,66.25,Electronics
97.0,Samer Jaber,Salt,2,191.0,95.5,Clothing
98.0,Laith Al-Khalidi,Amman,2,195.0,97.5,Home & Garden
99.0,Farah Hamaydeh,Irbid,2,231.0,115.5,Clothing
100.0,Yazan Bani-Mustafa,Zarqa,1,81.0,81.0,Home & Garden


## Quality Checks

<!-- What validations are performed and why? -->

- **No null values in `customer_id` or `customer_name`**
  - Ensures that every record can be uniquely identified and used for analysis.

- **Total revenue must be greater than 0**
  - Prevents invalid or meaningless financial records.

- **No duplicate `customer_id` values**
  - Ensures each customer appears only once in the final summary.

- **Total orders must be greater than 0**
  - Guarantees that each customer has valid transaction activity.

- **Dataset must not be empty**
  - Prevents silent failures after filtering (e.g., all data removed due to cancelled orders or invalid quantities).




---

## License

This repository is provided for educational use only. See [LICENSE](LICENSE) for terms.

You may clone and modify this repository for personal learning and practice, and reference code you wrote here in your professional portfolio. Redistribution outside this course is not permitted.
