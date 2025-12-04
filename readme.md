# Justification:
Urban Environmental Monitoring System
# Problem:
Traffic congestion in metropolitan areas is directly correlated with peaks in air pollution (NO2 and PM2.5), affecting the respiratory health of millions of people.
 
# Beneficiaries:
Urban planners (to optimize traffic lights), public health authorities (to issue environmental alerts), and citizens (to avoid toxic zones).

Why ELT? IoT sensors generate millions of raw data records per hour (high speed). Attempting to clean this data before saving it (ETL) could cause bottlenecks and data loss. With ELT, we load all the raw data to ensure nothing is lost, and then asynchronously transform the stored data using powerful SQL.