import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

kejelasan_informasi = ctrl.Antecedent(np.arange(0, 101), "kejelasan_informasi")
kejelasan_informasi["Tidak Memuaskan"] = fuzz.trapmf(
    kejelasan_informasi.universe, [0, 0, 60, 75]
)
kejelasan_informasi["Cukup Memuaskan"] = fuzz.trimf(
    kejelasan_informasi.universe, [60, 75, 90]
)
kejelasan_informasi["Memuaskan"] = fuzz.trapmf(
    kejelasan_informasi.universe, [75, 90, 100, 100]
)

kejelasan_persyaratan = ctrl.Antecedent(np.arange(0, 101), "kejelasan_persyaratan")
kejelasan_persyaratan["Tidak Memuaskan"] = fuzz.trapmf(
    kejelasan_persyaratan.universe, [0, 0, 60, 75]
)
kejelasan_persyaratan["Cukup Memuaskan"] = fuzz.trimf(
    kejelasan_persyaratan.universe, [60, 75, 90]
)
kejelasan_persyaratan["Memuaskan"] = fuzz.trapmf(
    kejelasan_persyaratan.universe, [75, 90, 100, 100]
)

kemampuan_petugas = ctrl.Antecedent(np.arange(0, 101), "kemampuan_petugas")
kemampuan_petugas["Tidak Memuaskan"] = fuzz.trapmf(
    kemampuan_petugas.universe, [0, 0, 60, 75]
)
kemampuan_petugas["Cukup Memuaskan"] = fuzz.trimf(
    kemampuan_petugas.universe, [60, 75, 90]
)
kemampuan_petugas["Memuaskan"] = fuzz.trapmf(
    kemampuan_petugas.universe, [75, 90, 100, 100]
)

ketersediaan_sarpras = ctrl.Antecedent(np.arange(0, 101), "ketersediaan_sarpras")
ketersediaan_sarpras["Tidak Memuaskan"] = fuzz.trapmf(
    ketersediaan_sarpras.universe, [0, 0, 60, 75]
)
ketersediaan_sarpras["Cukup Memuaskan"] = fuzz.trimf(
    ketersediaan_sarpras.universe, [60, 75, 90]
)
ketersediaan_sarpras["Memuaskan"] = fuzz.trapmf(
    ketersediaan_sarpras.universe, [75, 90, 100, 100]
)

kepuasan_pelayanan = ctrl.Consequent(np.arange(0, 401), "kepuasan_pelayanan")
kepuasan_pelayanan["Tidak Memuaskan"] = fuzz.trapmf(
    kepuasan_pelayanan.universe, [0, 0, 50, 75]
)
kepuasan_pelayanan["Kurang Memuaskan"] = fuzz.trapmf(
    kepuasan_pelayanan.universe, [50, 75, 100, 150]
)
kepuasan_pelayanan["Cukup Memuaskan"] = fuzz.trapmf(
    kepuasan_pelayanan.universe, [100, 150, 250, 275]
)
kepuasan_pelayanan["Memuaskan"] = fuzz.trapmf(
    kepuasan_pelayanan.universe, [250, 275, 325, 350]
)
kepuasan_pelayanan["Sangat Memuaskan"] = fuzz.trapmf(
    kepuasan_pelayanan.universe, [325, 350, 400, 400]
)

rule1 = ctrl.Rule(
    kejelasan_informasi["Tidak Memuaskan"]
    & kejelasan_persyaratan["Tidak Memuaskan"]
    & kemampuan_petugas["Tidak Memuaskan"]
    & ketersediaan_sarpras["Tidak Memuaskan"],
    kepuasan_pelayanan["Tidak Memuaskan"],
)

rule2 = ctrl.Rule(
    kejelasan_informasi["Tidak Memuaskan"]
    & kejelasan_persyaratan["Tidak Memuaskan"]
    & kemampuan_petugas["Tidak Memuaskan"]
    & ketersediaan_sarpras["Cukup Memuaskan"],
    kepuasan_pelayanan["Tidak Memuaskan"],
)

rule3 = ctrl.Rule(
    kejelasan_informasi["Tidak Memuaskan"]
    & kejelasan_persyaratan["Tidak Memuaskan"]
    & kemampuan_petugas["Tidak Memuaskan"]
    & ketersediaan_sarpras["Memuaskan"],
    kepuasan_pelayanan["Tidak Memuaskan"],
)

rule4 = ctrl.Rule(
    kejelasan_informasi["Tidak Memuaskan"]
    & kejelasan_persyaratan["Tidak Memuaskan"]
    & kemampuan_petugas["Cukup Memuaskan"]
    & ketersediaan_sarpras["Tidak Memuaskan"],
    kepuasan_pelayanan["Tidak Memuaskan"],
)

rule5 = ctrl.Rule(
    kejelasan_informasi["Tidak Memuaskan"]
    & kejelasan_persyaratan["Tidak Memuaskan"]
    & kemampuan_petugas["Cukup Memuaskan"]
    & ketersediaan_sarpras["Cukup Memuaskan"],
    kepuasan_pelayanan["Tidak Memuaskan"],
)

rule6 = ctrl.Rule(
    kejelasan_informasi["Tidak Memuaskan"]
    & kejelasan_persyaratan["Tidak Memuaskan"]
    & kemampuan_petugas["Cukup Memuaskan"]
    & ketersediaan_sarpras["Memuaskan"],
    kepuasan_pelayanan["Cukup Memuaskan"],
)

rule7 = ctrl.Rule(
    kejelasan_informasi["Tidak Memuaskan"]
    & kejelasan_persyaratan["Tidak Memuaskan"]
    & kemampuan_petugas["Memuaskan"]
    & ketersediaan_sarpras["Tidak Memuaskan"],
    kepuasan_pelayanan["Tidak Memuaskan"],
)

rule8 = ctrl.Rule(
    kejelasan_informasi["Tidak Memuaskan"]
    & kejelasan_persyaratan["Tidak Memuaskan"]
    & kemampuan_petugas["Memuaskan"]
    & ketersediaan_sarpras["Cukup Memuaskan"],
    kepuasan_pelayanan["Cukup Memuaskan"],
)

rule9 = ctrl.Rule(
    kejelasan_informasi["Tidak Memuaskan"]
    & kejelasan_persyaratan["Tidak Memuaskan"]
    & kemampuan_petugas["Memuaskan"]
    & ketersediaan_sarpras["Memuaskan"],
    kepuasan_pelayanan["Cukup Memuaskan"],
)

rule10 = ctrl.Rule(
    kejelasan_informasi["Cukup Memuaskan"]
    & kejelasan_persyaratan["Cukup Memuaskan"]
    & kemampuan_petugas["Cukup Memuaskan"]
    & ketersediaan_sarpras["Memuaskan"],
    kepuasan_pelayanan["Memuaskan"],
)

rule11 = ctrl.Rule(
    kejelasan_informasi["Cukup Memuaskan"]
    & kejelasan_persyaratan["Cukup Memuaskan"]
    & kemampuan_petugas["Memuaskan"]
    & ketersediaan_sarpras["Memuaskan"],
    kepuasan_pelayanan["Memuaskan"],
)

rule12 = ctrl.Rule(
    kejelasan_informasi["Cukup Memuaskan"]
    & kejelasan_persyaratan["Memuaskan"]
    & kemampuan_petugas["Memuaskan"]
    & ketersediaan_sarpras["Memuaskan"],
    kepuasan_pelayanan["Sangat Memuaskan"],
)

rule13 = ctrl.Rule(
    kejelasan_informasi["Memuaskan"]
    & kejelasan_persyaratan["Memuaskan"]
    & kemampuan_petugas["Memuaskan"]
    & ketersediaan_sarpras["Memuaskan"],
    kepuasan_pelayanan["Sangat Memuaskan"],
)

engine = ctrl.ControlSystem(
    [
        rule1,
        rule2,
        rule3,
        rule4,
        rule5,
        rule6,
        rule7,
        rule8,
        rule9,
        rule10,
        rule11,
        rule12,
        rule13,
    ]
)
system = ctrl.ControlSystemSimulation(engine)
system.input["kejelasan_informasi"] = 80
system.input["kejelasan_persyaratan"] = 60
system.input["kemampuan_petugas"] = 50
system.input["ketersediaan_sarpras"] = 90
system.compute()
# print(system.output["kepuasan_pelayanan"])

kejelasan_informasi.view()
kejelasan_persyaratan.view()
kemampuan_petugas.view()
ketersediaan_sarpras.view()
kepuasan_pelayanan.view()
kepuasan_pelayanan.view(sim=system)
