

# informasjon angående bilhold
km_pr_aar = 17500
forsikring_elbil = 5000
forsikring_bensinbil = 7500
trafikkforsikringsavgift_per_dag = 8.38
strompris_per_kwh = 2.00
drivstoffbruk_elbil_kwh_pr_km = 0.2
drivstoffpris_bensinbil_pr_km = 1-0
bomavgift_elbil_pr_km = 0.1
bomavgift_bensinbil_pr_km = 0.3
# årlig trafikkforsikringsavgift (begge biltyper)
trafikkforsikringsavgift_per_aar = trafikkforsikringsavgift_per_dag * 365
# Elbil: strøm, bom, forsikringer
elbil_driftkost = km_pr_aar * drivstoffbruk_elbil_kwh_pr_km * strompris_per_kwh
elbil_bomkost = km_pr_aar * bomavgift_elbil_pr_km
elbil_totalkost = forsikring_elbil + trafikkforsikringsavgift_per_aar + elbil_driftkost + elbil_bomkost
# Bensinbil: drivstoff, bom, forsikringer
bensinbil_driftskost = km_pr_aar * drivstoffpris_bensinbil_pr_km
bensinbil_bomkost = km_pr_aar * bomavgift_bensinbil_pr_km
bensinbil_totalkost = forsikring_bensinbil + trafikkforsikringsavgift_per_aar + bensinbil_driftskost + bensinbil_bomkost
# Differanse kostnader totalt
kostnadsdifferanse = bensinbil_totalkost - elbil_totalkost
# Konsollutskrift
print("\nÅrlig totalkostnad:")
print("Elbil:     {:,.2f} kr".format(elbil_totalkost))
print("Bensinbil: {:,.2f} kr".format(bensinbil_totalkost))
print("Årlig kostnadsdifferanse: {:,.2f} kr i favør elbil".format(kostnadsdifferanse))
